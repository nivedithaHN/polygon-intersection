"""
Polygon Intersection Service

This service intersects list of polygons asynchronously.
"""

from fastapi import FastAPI
import uvicorn

import apis.intersections as intersections
from config import HOST, HOST_PORT

app = FastAPI(
    title="Polygon Intersection Service",
    description="Service to intersect list of polygons",
    version="1.0.0",
) 

app.include_router(intersections.router, prefix="/intersections", tags=["intersections"])

@app.get("/health")
def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=HOST_PORT)


