# Air Quality Monitor

![Python](https://img.shields.io/badge/python-3.11-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Problem Statement

Air pollution poses a significant threat to health and the environment. Monitoring air quality in real-time can help in taking timely actions to mitigate these effects. The Air Quality Monitor project aims to provide a comprehensive solution for tracking air pollution levels, detecting anomalies, and alerting users about potential pollution spikes.

## Features

- Stream real-time air quality data from IoT sensors.
- Anomaly detection and alerting for pollution spikes.
- Visualize data with dynamic Grafana dashboards.
- RESTful API for accessing historical data and alerts.

## Installation

Follow these steps to set up the Air Quality Monitor:

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/air-quality-monitor.git
   cd air-quality-monitor
   ```

2. Set up a Python virtual environment:
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate
   ```

3. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up Apache Kafka and Flink, and ensure they are running.

5. Configure InfluxDB and Grafana for data storage and visualization.

## Usage

1. Start the Kafka producer to stream data from IoT sensors:
   ```bash
   python sensor_producer.py
   ```

2. Run the Flink job for real-time data processing:
   ```bash
   ./flink run -c com.example.FlinkJob path/to/your/flinkjob.jar
   ```

3. Launch the FastAPI server for accessing the API:
   ```bash
   uvicorn api:app --reload
   ```

4. Access the Grafana dashboard at `http://localhost:3000` to view real-time visualizations.

## Project Structure

```
air-quality-monitor/
│
├── api/
│   ├── __init__.py
│   └── main.py
│
├── data_processing/
│   ├── __init__.py
│   └── flink_job.py
│
├── sensors/
│   ├── __init__.py
│   └── sensor_producer.py
│
├── dashboards/
│   └── grafana_dashboard.json
│
├── requirements.txt
└── README.md
```

## Tech Stack

- **Apache Kafka**: For high-throughput, fault-tolerant, and real-time data streaming.
- **Flink**: For stream processing and real-time data analytics.
- **Python 3.11**: For implementing core functionalities and API.
- **Pandas v2**: For data manipulation and analysis.
- **InfluxDB**: For time-series data storage.
- **Grafana**: For dynamic and interactive data visualization.
- **FastAPI**: For creating RESTful APIs to access data and alerts.

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository.
2. Create a new branch (`git checkout -b feature/your-feature-name`).
3. Make your changes.
4. Commit your changes (`git commit -am 'Add new feature'`).
5. Push to the branch (`git push origin feature/your-feature-name`).
6. Create a new Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.