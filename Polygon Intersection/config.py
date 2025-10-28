import os

# FastAPI server
HOST = os.getenv("HOST", "0.0.0.0")
HOST_PORT = int(os.getenv("HOST_PORT", 8000))

# Redis
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
REDIS_DB = int(os.getenv("REDIS_DB", 0))
REDIS_URL = f"redis://{REDIS_HOST}:{REDIS_PORT}/{REDIS_DB}"

# Celery
CELERY_BROKER_URL = REDIS_URL
CELERY_RESULT_BACKEND = REDIS_URL
CELERY_NAME = "polygon_intersector"


# Task Result Keys
TASK_RESULT_KEY_INTERSECTION = "intersection"
TASK_RESULT_KEY_ERROR = "error"
TASK_RESULT_KEY_STATUS = "status"

TASK_STATUS_PENDING = "PENDING"
TASK_STATUS_SUCCESS = "SUCCESS"
TASK_STATUS_FAILURE = "FAILURE"

# Error codes
HTTP_ERROR_TASK_NOT_FOUND = 404

# Error messages
ERROR_TASK_NOT_FOUND = "Task ID not found"


