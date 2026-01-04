# Studies Tracking Backend API

FastAPI backend for the Studies Tracking application.

## Features

- RESTful API for managing study items
- CORS enabled for frontend integration
- Docker and Docker Compose support
- Health check endpoint
- Auto-generated API documentation

## API Endpoints

- `GET /` - API information
- `GET /health` - Health check
- `GET /api/studies` - Get all study items
- `GET /api/studies/{id}` - Get a specific study item
- `POST /api/studies` - Create a new study item
- `PUT /api/studies/{id}` - Update a study item
- `DELETE /api/studies/{id}` - Delete a study item

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Running with Docker Compose

```bash
# Build and start the service
docker-compose up --build

# Run in detached mode
docker-compose up -d

# Stop the service
docker-compose down

# View logs
docker-compose logs -f
```

## Running Locally (without Docker)

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the server:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Development

The API uses in-memory storage by default. For production, you should:
- Add a database (PostgreSQL, MongoDB, etc.)
- Implement authentication and authorization
- Add proper error handling and logging
- Configure CORS origins properly
- Add environment variables for configuration

## Example API Usage

### Create a study item
```bash
curl -X POST "http://localhost:8000/api/studies" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Learn React Native",
    "description": "Complete React Native tutorial",
    "status": "in_progress"
  }'
```

### Get all studies
```bash
curl "http://localhost:8000/api/studies"
```

### Update a study
```bash
curl -X PUT "http://localhost:8000/api/studies/1" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "completed"
  }'
```

### Delete a study
```bash
curl -X DELETE "http://localhost:8000/api/studies/1"
```

