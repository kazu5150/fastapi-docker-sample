# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

### Docker Development
- **Start the application**: `docker-compose up --build`
- **Run in detached mode**: `docker-compose up -d --build`
- **Stop the application**: `docker-compose down`
- **View logs**: `docker-compose logs -f api`

### Direct Python Development
- **Install dependencies**: `pip install -r requirements.txt`
- **Run the FastAPI server**: `uvicorn app.main:app --reload --host 0.0.0.0 --port 8080`

## Architecture

This is a simple FastAPI application with the following structure:

- **`app/main.py`**: Main FastAPI application entry point containing the API endpoints
- **`requirements.txt`**: Python dependencies (FastAPI and Uvicorn)
- **`Dockerfile`**: Container configuration for the FastAPI app
- **`docker-compose.yml`**: Orchestration for local development with volume mounting

### Key Components

- **FastAPI App**: Located in `app/main.py`, defines two basic endpoints:
  - `GET /`: Returns a "Hello World" message
  - `GET /items/{item_id}`: Returns item information with optional query parameter
- **Docker Setup**: The app runs on port 8080 with volume mounting for live code reloading during development
- **Development Environment**: Uses `--reload` flag for automatic reloading when code changes

### API Endpoints

The application exposes:
- Root endpoint (`/`) returning `{"Hello": "World"}`
- Items endpoint (`/items/{item_id}`) with optional query parameter support

## Development Notes

- The Docker setup includes volume mounting (`./app: /app`) for live code reloading
- The server runs with `--reload` flag enabled for development
- Application is accessible at `http://localhost:8080` when running via Docker Compose