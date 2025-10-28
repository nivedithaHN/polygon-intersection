from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import uuid
from celery.result import AsyncResult

from core.redis_client import set_redis_task, get_redis_task

from core.celery_worker import intersection_task, celery_app
from config import TASK_STATUS_SUCCESS, TASK_STATUS_FAILURE, TASK_RESULT_KEY_INTERSECTION, TASK_RESULT_KEY_ERROR, TASK_STATUS_PENDING
from config import HTTP_ERROR_TASK_NOT_FOUND, ERROR_TASK_NOT_FOUND

router = APIRouter()

# Base model for polygon
class PolygonList(BaseModel):
    # Each polygon is a list of [x, y] coordinates
    polygons: list[list[list[float]]]

# Base model for intersection result
class IntersectionResult(BaseModel):
    task_id: str
    status: str
    intersection: list[list[list[float]]] | None = None
    error: str | None = None


# Route to create a new intersection task
@router.post("/", response_model=IntersectionResult)
def create_intersection_task(data: PolygonList) -> IntersectionResult:
    """
    Enqueue celery task to compute the intersection of a list of polygons
    """
    # Enqueue celery task
    task = intersection_task.delay(data.polygons)
    task_id = task.id

    # Store task in redis to track progress
    set_redis_task(task_id, {"status": TASK_STATUS_PENDING})

    # Return task ID and pending status
    return IntersectionResult(
        task_id=task_id,
        status=TASK_STATUS_PENDING,
        intersection=None,
        error=None,
    )



@router.get("/{task_id}", response_model=IntersectionResult)
def get_intersection_task(task_id: str) -> IntersectionResult:
    """
    Fetch celery task status and result for intersection task

    Note: Celery’s SUCCESS may still contain a failed business result
    Hence, API therefore inspects both Celery and user-defined statuses 
    """

    # Check if task exists in redis; celery returns PENDING status if task is not found
    redis_task = get_redis_task(task_id)

    if not redis_task or redis_task.get("status") != TASK_STATUS_PENDING:
        return IntersectionResult(
            task_id=task_id,
            status=TASK_STATUS_FAILURE,
            intersection=None,
            error=ERROR_TASK_NOT_FOUND,
        )

    # Fetch celery task result
    async_intersection_result = AsyncResult(task_id, app=celery_app)

    # Get task details
    celery_status = async_intersection_result.status
    celery_result = async_intersection_result.result if async_intersection_result.ready() else None


    if celery_status == TASK_STATUS_SUCCESS and celery_result:
        intersection_result_status = celery_result.get("status")
        if intersection_result_status == TASK_STATUS_SUCCESS:
            return IntersectionResult(
                task_id=task_id,
                status=TASK_STATUS_SUCCESS,
                intersection=celery_result.get("intersection"),
                error=None,
            )
        else:
            return IntersectionResult(
                task_id=task_id,
                status=TASK_STATUS_FAILURE,
                intersection=None,
                error=celery_result.get("error"),
            )
    elif celery_status == TASK_STATUS_FAILURE and celery_result:
        return IntersectionResult(
            task_id=task_id,
            status=TASK_STATUS_FAILURE,
            intersection=None,
            error=celery_result.get("error"),
        )
    else:
        return IntersectionResult(
            task_id=task_id,
            status=celery_status.upper(),
            intersection=None,
            error=None,
        )
    
