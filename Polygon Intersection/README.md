# POLYGON INTERSECTION SERVICE

A FastAPI-based web service to compute intersections of geometric polygons asynchronously using **Celery**, **Redis**, and **Shapely**

## Overview

This service provides a RESTful API to compute the intersection of multiple polygons asynchronously. It leverages Celery for background task processing and Redis for task queue management and result storage, making it suitable for handling computationally intensive geometric operations without blocking the main application.

## Features

- **Asynchronous Processing**: Non-blocking polygon intersection computations using Celery
- **RESTful API**: Clean and simple FastAPI-based REST endpoints
- **Task Tracking**: Monitor task status and retrieve results using task IDs
- **Redis Integration**: Fast task queue management and result caching
- **Geometric Computing**: Powered by Shapely for accurate polygon operations
- **Health Check**: Built-in health check endpoint for monitoring

## 🛠️ Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **Celery** - Distributed task queue for async processing
- **Redis** - In-memory data store for task queue and results
- **Shapely** - Geometric operations and polygon manipulation
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - ASGI server for FastAPI

## Prerequisites

- Python 3.10+
- Redis server running locally or via Docker
- pip (Python package manager)

## Installation & Setup

### Option 1: Using Setup Script (Recommended)

```bash
# Make the setup script executable
chmod +x setup.sh

# Run the setup script
./setup.sh
```

### Option 2: Manual Setup

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

## Running the Application

### 1. Start Redis Server

Make sure Redis is running on your system:

```bash
# macOS (using Homebrew)
brew services start redis

# Linux
sudo service redis-server start

# Or run Redis in Docker
docker run -d -p 6379:6379 redis:latest
```

### 2. Start Celery Worker

In a separate terminal, activate the virtual environment and start the Celery worker:

```bash
source venv/bin/activate
celery -A core.celery_worker.celery_app worker --loglevel=info
```

### 3. Start FastAPI Server

In another terminal, activate the virtual environment and start the FastAPI server:

```bash
source venv/bin/activate
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Endpoints

#### Health Check
```
GET /health
```

Returns the health status of the service.

**Response:**
```json
{
  "status": "ok"
}
```

#### Create Intersection Task
```
POST /intersections/
```

Creates an asynchronous task to compute the intersection of multiple polygons.

**Request Body:**
```json
{
  "polygons": [
    [[0, 0], [4, 0], [4, 4], [0, 4]],
    [[2, 2], [6, 2], [6, 6], [2, 6]]
  ]
}
```

**Response:**
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "PENDING",
  "intersection": null,
  "error": null
}
```

#### Get Task Result
```
GET /intersections/{task_id}
```

Retrieves the status and result of an intersection task.

**Response (Success):**
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "SUCCESS",
  "intersection": [
    [[2, 2], [4, 2], [4, 4], [2, 4]]
  ],
  "error": null
}
```

**Response (Failure):**
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "FAILURE",
  "intersection": null,
  "error": "Error message here"
}
```

**Response (While Processing)
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "PENDING",
  "intersection": null,
  "error": null
}
```

**Response (If Invalid)
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "FAILURE",
  "intersection": null,
  "error": "At least two polygons are required"
}
```

## Usage Example

Using `curl`:

```bash
# Create an intersection task
curl -X POST "http://localhost:8000/intersections/" \
  -H "Content-Type: application/json" \
  -d '{
    "polygons": [
      [[0, 0], [4, 0], [4, 4], [0, 4]],
      [[2, 2], [6, 2], [6, 6], [2, 6]]
    ]
  }'

# Get the task result (replace TASK_ID with actual task ID)
curl "http://localhost:8000/intersections/TASK_ID"
```

## Project Structure

```
Polygon Intersection/
├── apis/
│   └── intersections.py      # API endpoints for intersection operations
├── core/
│   ├── celery_worker.py      # Celery worker and tasks
│   ├── intersection_service.py # Core intersection logic
│   └── redis_client.py       # Redis client utilities
├── docker/                   # Yet to implement 
├── tests/
│   ├── test_api.py          # API endpoint tests
│   └── test_intersection.py # Intersection logic tests
├── config.py                # Application configuration
├── main.py                  # FastAPI application entry point
├── requirements.txt         # Python dependencies
├── setup.sh                 # Setup script
└── README.md               # This file
```

## Design notes

FastAPI quickly enqueues tasks in Redis using intersection_task.delay(polygons)
Celery worker executes heavy intersection logic asynchronously
Redis stores both Celery metadata and custom task registry
Each worker sleeps for a few seconds (time.sleep(10)) to simulate heavy processing


## Running Tests

```bash
# Activate virtual environment
source venv/bin/activate

# Run all tests
pytest -v
```

## Future Enhancements

1. **Batch Processing / Streaming** - Handle large datasets efficiently by processing polygons in chunks instead of all at once
2. **GeoJSON Support** - Industry-standard format for geospatial data
3. **Docker Compose** - Complete containerization with multi-service orchestration for easy deployment
4. **Persistent Result Storage** - Store results in PostgreSQL/MongoDB for long-term access, audit trails, and analytics beyond Redis TTL
5. **Rate Limiting & Authentication** - Add API keys, OAuth2/JWT authentication, and rate limiting for production security


