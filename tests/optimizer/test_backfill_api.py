from fastapi.testclient import TestClient
from unittest.mock import MagicMock

from apps.orquix_api.main import app
from apps.orquix_api.routers.optimizer import get_coinbase_client

client = TestClient(app)


def test_create_backfill_job():
    response = client.post("/optimizer/jobs?symbol=BTC-USD")
    assert response.status_code == 202
    data = response.json()
    assert "job_id" in data
    assert data["status"] == "in_progress"

def test_get_job_status_completed():
    # Create a mock Coinbase client
    mock_coinbase_client = MagicMock()
    mock_coinbase_client.get_product_candles.return_value = [{"start": "1672531200", "low": "16524.5", "high": "16630.0", "open": "16547.5", "close": "16625.2", "volume": "12345.6"}]

    # Override the dependency with the mock client
    app.dependency_overrides[get_coinbase_client] = lambda: mock_coinbase_client

    response = client.post("/optimizer/jobs?symbol=BTC-USD")
    job_id = response.json()["job_id"]

    # The background task will run here

    response = client.get(f"/optimizer/status/{job_id}")
    assert response.status_code == 200
    data = response.json()
    # The job should be completed because the mock API call was successful
    assert data["status"] == "completed"

    # Clear the dependency override
    app.dependency_overrides = {}

def test_get_job_status_error():
    # Create a mock Coinbase client that raises an exception
    mock_coinbase_client = MagicMock()
    mock_coinbase_client.get_product_candles.side_effect = Exception("API Error")

    # Override the dependency with the mock client
    app.dependency_overrides[get_coinbase_client] = lambda: mock_coinbase_client

    response = client.post("/optimizer/jobs?symbol=BTC-USD")
    job_id = response.json()["job_id"]

    # The background task will run here

    response = client.get(f"/optimizer/status/{job_id}")
    assert response.status_code == 200
    data = response.json()
    # The job should be in error state because the mock API call failed
    assert data["status"] == "error"

    # Clear the dependency override
    app.dependency_overrides = {}
    