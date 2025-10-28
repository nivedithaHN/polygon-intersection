from celery import Celery
from config import CELERY_BROKER_URL, CELERY_RESULT_BACKEND, CELERY_NAME, TASK_STATUS_SUCCESS, TASK_STATUS_FAILURE, TASK_RESULT_KEY_INTERSECTION, TASK_RESULT_KEY_ERROR, TASK_RESULT_KEY_STATUS
from core.intersection_service import compute_intersection

celery_app = Celery(
    CELERY_NAME,
    broker=CELERY_BROKER_URL,
    backend=CELERY_RESULT_BACKEND,
)

# Register intersection function as a Celery task
@celery_app.task(bind=True)
def intersection_task(self, polygons: list[list[list[float]]]) -> dict:
    """
    Task to compute the intersection of a list of polygons
    """
    try:
        intersection = compute_intersection(polygons)
        return {"status": TASK_STATUS_SUCCESS, "intersection": intersection}
    except Exception as e:
        return {"status": TASK_STATUS_FAILURE, "error": str(e)}


