import os
import typer
import logging
from rich.console import Console
from rich.logging import RichHandler
from dotenv import load_dotenv
from typing import Optional
from fastapi import FastAPI
import pandas as pd
from influxdb_client import InfluxDBClient
from kafka import KafkaConsumer

# Load environment variables
load_dotenv()

# Initialize Typer CLI app and FastAPI app
cli = typer.Typer()
app = FastAPI()

# Set up logging with Rich
console = Console()
logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    datefmt="[%X]",
    handlers=[RichHandler(console=console)],
)
logger = logging.getLogger("air_quality_monitor")

# Configuration from environment variables
KAFKA_BROKER = os.getenv("KAFKA_BROKER", "localhost:9092")
INFLUXDB_URL = os.getenv("INFLUXDB_URL", "http://localhost:8086")
INFLUXDB_TOKEN = os.getenv("INFLUXDB_TOKEN", "my-token")
INFLUXDB_ORG = os.getenv("INFLUXDB_ORG", "my-org")
INFLUXDB_BUCKET = os.getenv("INFLUXDB_BUCKET", "air_quality")


def connect_influxdb() -> InfluxDBClient:
    """Establish connection to InfluxDB."""
    try:
        client = InfluxDBClient(
            url=INFLUXDB_URL, token=INFLUXDB_TOKEN, org=INFLUXDB_ORG
        )
        logger.info("Connected to InfluxDB.")
        return client
    except Exception as e:
        logger.error(f"Failed to connect to InfluxDB: {e}")
        raise


def consume_kafka(topic: str) -> KafkaConsumer:
    """Consume messages from a Kafka topic."""
    try:
        consumer = KafkaConsumer(
            topic,
            bootstrap_servers=KAFKA_BROKER,
            value_deserializer=lambda m: m.decode("utf-8"),
        )
        logger.info(f"Subscribed to Kafka topic: {topic}")
        return consumer
    except Exception as e:
        logger.error(f"Failed to connect to Kafka: {e}")
        raise


def store_data_influxdb(client: InfluxDBClient, data: dict):
    """Store data into InfluxDB."""
    try:
        write_api = client.write_api()
        write_api.write(INFLUXDB_BUCKET, INFLUXDB_ORG, data)
        logger.info("Data written to InfluxDB.")
    except Exception as e:
        logger.error(f"Failed to write data to InfluxDB: {e}")
        raise


@app.get("/data/{sensor_id}")
async def get_historical_data(
    sensor_id: str, start: Optional[str] = None, end: Optional[str] = None
):
    """Retrieve historical data for a given sensor."""
    query = f'from(bucket:"{INFLUXDB_BUCKET}") |> range(start: -1h) |> filter(fn: (r) => r["sensor_id"] == "{sensor_id}")'
    if start and end:
        query = f'from(bucket:"{INFLUXDB_BUCKET}") |> range(start: {start}, stop: {end}) |> filter(fn: (r) => r["sensor_id"] == "{sensor_id}")'

    try:
        client = connect_influxdb()
        query_api = client.query_api()
        result = query_api.query(org=INFLUXDB_ORG, query=query)
        return result
    except Exception as e:
        logger.error(f"Error retrieving historical data: {e}")
        raise


@cli.command()
def run(sensor_topic: str):
    """Run the air quality monitoring system."""
    consumer = consume_kafka(sensor_topic)
    client = connect_influxdb()

    try:
        for message in consumer:
            data = message.value
            logger.info(f"Received data: {data}")
            # Assuming data is in JSON format, convert to DataFrame for processing
            df = pd.read_json(data)
            # Simple anomaly detection
            if df["pm2.5"].mean() > 100:  # Example threshold
                logger.warning("High pollution levels detected!")
            store_data_influxdb(client, data)
    except KeyboardInterrupt:
        logger.info("Shutting down...")
    finally:
        consumer.close()
        client.close()


if __name__ == "__main__":
    cli()
