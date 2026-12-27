
# Love Calculator - Docker Assignment

## Application Description

Love Calculator is a simple Python Flask web application
that calculates a compatibility percentage between two
names and stores previous calculations using SQLite.

## Technologies Used

- Python
- Flask
- Docker
- Docker Compose
- SQLite
- Docker Volumes
- Docker Networking

## Project Structure

```text
docker-assignment/
├── app.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── README.md
└── screenshots/
```

## How to Build the Application

```bash
docker compose build
```

## How to Run the Application

```bash
docker compose up -d
```

Access the application through port 5000.

## How Docker Volumes Work

I created a named Docker volume called love-data.

The volume is mounted at /data inside the container.

The SQLite database is stored at /data/love.db.

This ensures that previous calculations remain available
even when the container is stopped or recreated.

## Docker Networking

I created a bridge network called love-network.

The Love Calculator container is connected to this network,
allowing it to communicate with other containers attached
to the same network.

## Docker Compose Services

I defined one service:

- love-calculator: Builds and runs the Flask application.

I also configured a named volume and a bridge network.

## Docker Hub Repository

https://hub.docker.com/repositories/felixdibah/love-calculator

## GitHub Repository

https://github.com/Atomcyty/docker-assignment

## How to Stop the Application

```bash
docker compose down
```

## Screenshots

All assignment screenshots are available in the screenshots folder.

## What I Learned

I learned how to build a Python application, create a Docker
image, run containers, configure persistent storage, establish
Docker networking, use Docker Compose, and publish an image
to Docker Hub.
https://hub.docker.com/repositories/felixdibah
