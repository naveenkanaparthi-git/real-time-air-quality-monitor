import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient
from my_project.main import app

client = TestClient(app)


@pytest.fixture
def mock_get_air_quality_data():
    with patch("my_project.main.get_air_quality_data") as mock:
        yield mock


@pytest.fixture
def mock_anomaly_detector():
    with patch("my_project.main.AnomalyDetector") as mock:
        yield mock


def test_get_air_quality_data_happy_path(mock_get_air_quality_data):
    mock_get_air_quality_data.return_value = [
        {"sensor_id": 1, "pm2.5": 12, "pm10": 20, "timestamp": "2023-10-21T10:00:00Z"},
        {"sensor_id": 2, "pm2.5": 18, "pm10": 25, "timestamp": "2023-10-21T10:05:00Z"},
    ]
    response = client.get("/data")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_air_quality_data_no_data(mock_get_air_quality_data):
    mock_get_air_quality_data.return_value = []
    response = client.get("/data")
    assert response.status_code == 200
    assert response.json() == []


def test_anomaly_detection(mock_anomaly_detector):
    mock_anomaly_detector.return_value.detect.return_value = [
        {
            "sensor_id": 1,
            "pm2.5": 55,
            "pm10": 80,
            "timestamp": "2023-10-21T10:10:00Z",
            "anomaly": True,
        }
    ]
    response = client.get("/anomalies")
    assert response.status_code == 200
    assert response.json()[0]["anomaly"] is True


def test_api_handles_large_data(mock_get_air_quality_data):
    mock_get_air_quality_data.return_value = [
        {
            "sensor_id": i,
            "pm2.5": 15,
            "pm10": 20,
            "timestamp": f"2023-10-21T10:{i:02}:00Z",
        }
        for i in range(1000)
    ]
    response = client.get("/data")
    assert response.status_code == 200
    assert len(response.json()) == 1000


def test_get_air_quality_data_invalid_response(mock_get_air_quality_data):
    mock_get_air_quality_data.side_effect = Exception("Invalid response")
    response = client.get("/data")
    assert response.status_code == 500
    assert response.json() == {"detail": "Internal Server Error"}
