# Setup Instructions

## Backend

1. Create a virtual environment and activate it.
2. Install dependencies:
   ```
   pip install -r backend/requirements.txt
   ```
3. Run the FastAPI server:
   ```
   uvicorn backend.main:app --reload
   ```

## Frontend

Open `frontend/index.html` in your browser. For local API calls, ensure the backend is running.
