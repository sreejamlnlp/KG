# Setup Manually - FastAPI RAG Template

This project is a manually created FastAPI + Docker foundation for a future RAG application.

## Current Features

* FastAPI application
* Dockerfile
* Docker Compose setup
* Health check endpoint
* Git branch strategy with master and dev
* Persistent folders for data, models, logs, and vector database

## Run Locally

```bash
source .venv/Scripts/activate
uvicorn src.main:app --reload --host 127.0.0.1 --port 8000
```

## Run with Docker

```bash 
docker compose up
```

## Test

* http://localhost:8000/health
* http://localhost:8000/docs

## Branch Strategy

* master: stable baseline
* dev: active development
* feature/*: new features
