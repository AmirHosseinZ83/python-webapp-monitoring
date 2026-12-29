# Python WebApp Monitoring Dashboard

A lightweight Flask-based web application that displays real-time application resource usage and runtime information.

The application is containerized using Docker and deployed with Docker Compose.

## Features

- **Dynamic Background Colors:** Changes the page background on every refresh.
- **External Configuration:** Background colors can be modified without rebuilding the Docker image or changing application source code.
- **Jalali Date and Time:** Displays the current date and time in the Persian calendar.
- **CPU Monitoring:** Measures CPU usage of the application process.
- **Memory Monitoring:** Displays the application's memory consumption.
- **Progress Bars:** Visual representation of CPU and RAM usage.
- **Application Uptime:** Shows how long the application has been running.
- **Health Check Endpoint:** Provides an endpoint for application health monitoring.
- **Docker Containerization:** Packages the application and its dependencies into a Docker image.
- **Docker Compose:** Simplifies application deployment and lifecycle management.
- **Resource Limits:** Configures CPU and memory constraints for the container.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Flask | Web framework |
| psutil | Process resource monitoring |
| jdatetime | Jalali date and time |
| HTML / CSS | Dashboard interface |
| Docker | Containerization |
| Docker Compose | Container orchestration |

## Project Structure

```text
webapp/
├── app/
│   ├── app.py
│   └── templates/
│       └── index.html
├── config/
│   └── colors.json
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .dockerignore
├── .gitignore
├── README.md
└── run.sh
```

## Prerequisites

Make sure the following tools are installed:

- Docker Engine
- Docker Compose V2
- Git

## Installation and Deployment

### 1. Clone the Repository

```bash
git clone https://github.com/AmirHosseinZ83/python-webapp-monitoring.git
cd python-webapp-monitoring
```

### 2. Make the Deployment Script Executable

```bash
chmod +x run.sh
```

### 3. Build and Run the Application

```bash
./run.sh
```

The script builds the Docker image and starts the application using Docker Compose.

### 4. Access the Dashboard

Open the following URL in your browser:

```text
http://localhost:8080
```

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Web application monitoring dashboard |
| `/health` | Application health check |

Example health check:

```bash
curl http://localhost:8080/health
```

## Docker Management

### View Running Containers

```bash
docker compose ps
```

### View Application Logs

```bash
docker compose logs -f
```

### Monitor Container Resources

```bash
docker stats python-webapp
```

### Stop the Application

```bash
docker compose down
```

### Rebuild and Restart

```bash
docker compose up -d --build
```

## Configuration

Background colors are stored in:

```text
config/colors.json
```

This file is mounted into the container using a read-only Docker volume.

To change the available background colors, edit the JSON configuration file on the host machine.

The application reads the configuration at runtime, so changes can be applied without rebuilding the Docker image or modifying the application source code.

## Resource Management

Docker Compose applies resource constraints to the application container:

- CPU limit: 1 CPU
- Memory limit: 256 MB

The dashboard displays CPU and memory usage measured for the application process.

## Deployment Automation

The `run.sh` script automates the deployment process by:

1. Checking Docker availability.
2. Checking Docker Compose availability.
3. Building the application image.
4. Starting the application container.
5. Displaying deployment status and the application URL.



## Author

**Amir Hossein Zarei**
GitHub: [AmirHosseinZ83](https://github.com/AmirHosseinZ83)

