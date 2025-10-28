from redis import Redis
from config import REDIS_HOST, REDIS_PORT, REDIS_DB
import json

redis_client = Redis(
                host=REDIS_HOST, 
                port=REDIS_PORT, 
                db=REDIS_DB,  # Redis database number represents DB logical keyspace
                decode_responses=True  # Bytes to strings
            ) 

def get_redis_client():
    return redis_client

def set_redis_task(task_id: str, result: dict, ttl: int = 86400):
    redis_client.set(task_id, json.dumps(result), ex=ttl)

def get_redis_task(task_id: str) -> dict:
    result = redis_client.get(task_id)
    if result:
        return json.loads(result)
    return None