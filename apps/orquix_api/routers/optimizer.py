from fastapi import APIRouter, BackgroundTasks, Depends
from uuid import uuid4
import os
from coinbase.rest import RESTClient

router = APIRouter()

jobs = {}

# It is recommended to use environment variables for API keys
api_key = os.getenv("COINBASE_API_KEY", "YOUR_API_KEY")
api_secret = os.getenv("COINBASE_API_SECRET", "YOUR_API_SECRET")

def get_coinbase_client():
    return RESTClient(api_key=api_key, api_secret=api_secret)

def run_backfill_job(job_id: str, product_id: str, client: RESTClient):
    try:
        # Fetch product candles
        candles = client.get_product_candles(product_id=product_id, granularity='ONE_DAY')
        jobs[job_id]["status"] = "completed"
        jobs[job_id]["data"] = candles
    except Exception as e:
        print(f"Error fetching data from Coinbase: {e}")
        jobs[job_id]["status"] = "error"

@router.post("/optimizer/jobs", status_code=202)
def create_job(background_tasks: BackgroundTasks, symbol: str = "BTC-USD", client: RESTClient = Depends(get_coinbase_client)):
    job_id = str(uuid4())
    jobs[job_id] = {"status": "in_progress", "data": None}
    background_tasks.add_task(run_backfill_job, job_id, symbol, client)
    return {"job_id": job_id, "status": "in_progress"}

@router.get("/optimizer/status/{job_id}")
def get_job_status(job_id: str):
    job = jobs.get(job_id, {})
    return {"status": job.get("status", "error"), "data": job.get("data")}