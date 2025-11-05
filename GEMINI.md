# Project Overview

This project is a web application with a Python backend and a Next.js frontend. The backend is a FastAPI application that manages optimization jobs. The frontend is a Next.js application that provides a user interface for interacting with the backend.

## Architecture

*   **Backend:** Python 3.11, FastAPI
*   **Frontend:** Next.js
*   **Testing:** pytest

## Key Directories

*   `services/orquix-api`: Contains the backend FastAPI application.
*   `apps/orquix-web`: Contains the frontend Next.js application.
*   `opt/palanca/runs/<job_id>`: Stores job-related data.

## API Endpoints

### Start Job

*   **Endpoint:** `POST /optimizer/jobs`
*   **Request Body:**
    ```json
    {
      "type": "backfill" | "optimize",
      "symbol": "BTCUSDT",
      "timeframe": "1h",
      "params": {}
    }
    ```
*   **Response (202 Accepted):**
    ```json
    {
      "job_id": "uuid",
      "status": "in_progress"
    }
    ```

### Get Job Status

*   **Endpoint:** `GET /optimizer/status/{job_id}`
*   **Response (200 OK):**
    ```json
    {
      "status": "...",
      "progress": 0-100,
      "links": {
        "drive": "...",
        "artifacts": [...]
      }
    }
    ```

## Development

To run the backend server, you would typically run a command like `uvicorn main:app --reload` from within the `services/orquix-api` directory, assuming your main application instance is in a file named `main.py`.

To run the frontend development server, you would navigate to the `apps/orquix-web` directory and run `npm run dev`.

Tests can be run using the `pytest` command from the root of the project.
