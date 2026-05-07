import os


class Config:
    # General settings
    PROJECT_NAME = "Air Quality Monitor"
    DESCRIPTION = "Real-time air quality monitoring and alert system."

    # Kafka settings
    KAFKA_BROKER_URL = os.getenv("KAFKA_BROKER_URL", "localhost:9092")
    KAFKA_TOPIC = os.getenv("KAFKA_TOPIC", "air_quality_data")

    # Flink settings
    FLINK_HOST = os.getenv("FLINK_HOST", "localhost")
    FLINK_PORT = int(os.getenv("FLINK_PORT", 8081))

    # InfluxDB settings
    INFLUXDB_URL = os.getenv("INFLUXDB_URL", "http://localhost:8086")
    INFLUXDB_TOKEN = os.getenv("INFLUXDB_TOKEN", "your-influxdb-token")
    INFLUXDB_ORG = os.getenv("INFLUXDB_ORG", "your-org")
    INFLUXDB_BUCKET = os.getenv("INFLUXDB_BUCKET", "air_quality")

    # Grafana settings
    GRAFANA_URL = os.getenv("GRAFANA_URL", "http://localhost:3000")
    GRAFANA_API_KEY = os.getenv("GRAFANA_API_KEY", "your-grafana-api-key")

    # FastAPI settings
    FASTAPI_HOST = os.getenv("FASTAPI_HOST", "0.0.0.0")
    FASTAPI_PORT = int(os.getenv("FASTAPI_PORT", 8000))
    DEBUG_MODE = os.getenv("DEBUG_MODE", "False").lower() in ["true", "1", "yes"]

    # Anomaly detection settings
    POLLUTION_THRESHOLD = float(os.getenv("POLLUTION_THRESHOLD", 150.0))

    @classmethod
    def as_dict(cls):
        """Return the configuration as a dictionary."""
        return {
            k: v
            for k, v in cls.__dict__.items()
            if not k.startswith("__") and not callable(v)
        }
