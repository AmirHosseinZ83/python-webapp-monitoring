# Python WebApp Monitoring Dashboard

A lightweight Python Web Application built with Flask,
Docker and Docker Compose.

This project provides a simple monitoring dashboard
to display application resource usage and runtime information.

## Features

- Dynamic background colors
- Jalali date and time
- CPU usage monitoring
- RAM usage monitoring
- CPU and RAM progress bars
- Application uptime monitoring
- Health check endpoint
- Docker containerization
- Docker Compose deployment
- Configurable resource limits

## Tech Stack

- Python 3.12
- Flask
- psutil
- jdatetime
- Docker
- Docker Compose
- HTML / CSS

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

Requirements
- Docker
- Docker Compose

Installation and Execution
Clone the repository:
git clone <YOUR_REPOSITORY_URL>
cd webapp


Make the deployment script executable:
chmod +x run.sh


Deploy the application:
./run.sh


Open the application:

http://localhost:8080
API Endpoints
Endpoint	Description
/	Monitoring Dashboard
/health	Application Health Check


Docker Commands
View running containers:
docker compose ps


View application logs:
docker compose logs -f


Monitor resource usage:
docker stats python-webapp


Stop the application:
docker compose down


Configuration
Background colors can be configured through:
config/colors.json


The configuration file is mounted into the container
using Docker volumes, allowing changes without rebuilding
the Docker image.



Author
Amir Hossein Zarei
