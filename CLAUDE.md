# Claude Code Bootstrap Rules

## Project Variables

Before Docker Hub push, define:

```text
PROJECT_NAME=<project-name>

DOCKER_USER=<dockerhub-user>

GIT_PROVIDER=<github|gitlab|bitbucket>

REPOSITORY_NAME=<repository-name> (default: PROJECT_NAME)
```

Example:

```text
PROJECT_NAME=trial-rag-setup
DOCKER_USER=sreedockerhubgenai2025
GIT_PROVIDER=github
REPOSITORY_NAME=setup-manually
```

# Project Type Detection
Before creating files, determine project type.

Supported project types:

- Python
- FastAPI
- RAG
- SAP
- Neo4j
- n8n
- Security Tool
- OpenClaw
- Hybrid
- SAP-RAG-WebApp

If RAG:

```text
create vector_db
create ingestion/
create retrieval/
create embeddings/
create api/
```

If SAP:

```text
create abap/
create cds/
create odata/
```

If Neo4j:

```text
create graph/
create cypher/
```

If n8n:

```text
create workflows/
create credentials/
```

If SAP-RAG-WebApp:

```text
create frontend/
create backend/
create rag_ingestion/
create vector_db/
create shared/
create config/
create logs/
create tests/
create docs/
create processed/

create sap_sources/
create sap_sources/abap/
create sap_sources/cds/
create sap_sources/odata/
create sap_sources/api_hub/
```
Technology Defaults

```text
Frontend = React
Backend = FastAPI
Vector Store = ChromaDB
Ingestion = Python
Automation = n8n optional
```

## SAP RAG Web App Rules

For SAP-RAG-WebApp projects:

```text
Frontend = React
Backend = FastAPI
Vector Store = ChromaDB
Ingestion = Python
Automation = n8n optional
```

Requirements:

- React frontend for search UI
- FastAPI backend for APIs
- ChromaDB for vector storage
- Python ingestion services
- Prevent duplicate ingestion using processed_links.json
- Support SAP Notes, ABAP, CDS, OData, and SAP API documentation


## Bootstrap Rule 1 – Project Initialization


1. Create the project root folder.
2. Change into the project folder.
3. Create the standard project structure.

Required folders:

```text
src/
tests/
docs/
config/
data/
models/
vector_db/
logs/
scripts/
n8n/
```

Required files:

```text
README.md
CLAUDE.md
.gitignore
.env.example
```

Do not skip folder creation.

Verify structure before proceeding.
## Bootstrap Rule 2 – Repository Foundation

Create a .gitignore file.

Minimum exclusions:

```text
.env
.env.*
!.env.example

__pycache__/
*.pyc

.venv/
venv/

logs/
data/
models/
vector_db/
```

Create .gitkeep files in all empty folders.

Initialize Git:

```bash
git init
```

Verify repository creation before proceeding.
## Bootstrap Rule 3 – Git Baseline and Branch Strategy

After the project structure and .gitignore are ready, create the first baseline commit.

Required commands:

```bash
git add .
git commit -m "Initial project structure"
git checkout -b dev
```

Branch rules:

```text
master = stable baseline
dev = active development
feature/* = isolated feature work
hotfix/* = emergency fixes
```

Do not develop directly on master.

Verify branch state:

```bash
git branch
git log --oneline --decorate
```
### Git Remote

If GitHub repository exists:

```bash
git remote add origin <repo-url>
git push -u origin dev
```

Verify:

```bash
git remote -v
```

Proceed only after dev branch exists.


## Bootstrap Rule 4 – Docker Foundation

Create the following files:

```text
Dockerfile
docker-compose.yml
.dockerignore

```

Create Docker configuration before application development begins.

Verify that .env is ignored by Git.

Required verification:

```bash
git status
```

The following files must never be committed:

```text
.env
.venv/
logs/
data/
models/
vector_db/
```

Proceed only after Docker files exist and secrets are protected.
## Bootstrap Rule 5 – Python Dependency Setup

Create a requirements.txt file for Python projects.

For a FastAPI RAG project, include:

```text
fastapi
uvicorn[standard]
chromadb
sentence-transformers
python-dotenv
pydantic
```

Do not install dependencies globally.

Use a virtual environment before installing packages.

Proceed only after requirements.txt exists.

## Python Version Standard

Use:

```text
Python 3.13
```

Verify:

```bash
python --version
```

## Bootstrap Rule 6 – Application Skeleton

For FastAPI projects:

Create:

```text
src/main.py
```

Generate a minimal FastAPI application.

Minimum requirements:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status":"ok"}
```

A health endpoint is mandatory.

Application must start successfully before proceeding.
## Bootstrap Rule 7 – Local Development Environment

Create a Python virtual environment.

Required command:

```bash
python -m venv .venv
```

Activate the environment before installing dependencies.

Git Bash:

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Verify interpreter:

```bash
which python
which pip
```

Run the application locally:

```bash
uvicorn src.main:app --reload --host 127.0.0.1 --port 8000
```

Proceed only after the application starts successfully.
## Bootstrap Rule 8 – Docker Runtime Configuration

Test the local application before Docker.

Required endpoints:

```text
http://127.0.0.1:8000/health
http://127.0.0.1:8000/docs
```

Create Dockerfile:

```dockerfile
FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn","src.main:app","--host","0.0.0.0","--port","8000"]
```

Create .dockerignore:

```text
.git
.venv
.env
__pycache__
*.pyc
logs
vector_db
models
data
```

Create docker-compose.yml with:

```yaml
services:
  app:
    build: .
    image: ${DOCKER_USER}/${PROJECT_NAME}:latest

    ports:
      - "8000:8000"

    env_file:
      - .env

    volumes:
      - ./data:/app/data
      - ./vector_db:/app/vector_db
      - ./models:/app/models
      - ./logs:/app/logs

    restart: unless-stopped
```

Proceed only after Docker runtime files are complete.

## Bootstrap Rule 9 – Docker Build Validation

Build the image:

```bash
docker compose build
```

Verify image creation:

```bash
docker images
```

Start the container:

```bash
docker compose up
```

Verify application:

```text
http://localhost:8000/health
```

Expected response:

```json
{"status":"ok"}
```

The application must run successfully inside Docker before continuing.

Create a checkpoint commit:

```bash
git add .
git commit -m "Add FastAPI Docker setup"
```

Proceed only after Docker validation succeeds.

## Bootstrap Rule 10 – Documentation

Create a README.md file.

README must contain:

```text
Project Purpose
Architecture Overview
Local Setup
Docker Setup
Run Commands
Test Endpoints
Branch Strategy
```

Minimum test endpoints:

```text
/health
/docs
```

README must be generated before project completion.

Create documentation checkpoint:

```bash
git add README.md
git commit -m "Update README with run instructions"
```

Proceed only after README exists and is committed.

## Bootstrap Rule 11 – Docker Hub and Deployment Validation

Verify Docker authentication:

```bash
docker login
docker info
```
Verify:

```text
Username: <dockerhub-user>
```
Tag the image:

```bash
docker tag ${PROJECT_NAME}:latest ${DOCKER_USER}/${PROJECT_NAME}:latest
```

Verify tags:

```bash
docker images
```

Push image:

```bash
docker push ${DOCKER_USER}/${PROJECT_NAME}:latest
```

Verify repository availability in Docker Hub.

Deployment validation:

```bash
docker pull ${DOCKER_USER}/${PROJECT_NAME}:latest

docker run -p 8000:8000 ${DOCKER_USER}/${PROJECT_NAME}:latest
```

Verify:

```text
http://localhost:8000/health
```

Expected response:

```json
{"status":"ok"}
```

Proceed only after image push and pull validation succeeds.
## Completion Checklist

Before marking a project as complete, verify:

- [ ] Folder structure created
- [ ] .gitignore created
- [ ] Git initialized
- [ ] Initial commit completed
- [ ] dev branch created
- [ ] requirements.txt created
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] FastAPI application starts
- [ ] /health endpoint works
- [ ] Dockerfile created
- [ ] docker-compose.yml created
- [ ] Docker image builds
- [ ] Docker container runs
- [ ] README generated
- [ ] Documentation committed
- [ ] Docker Hub push succeeds
- [ ] Deployment validation succeeds
- [ ] GitHub remote configured

# Important Validation

Before using CLAUDE.md with agents, verify code fences:

```bash
grep -n '```' CLAUDE.md
```

Verify Git Remote section:

```bash
grep -n "Git Remote" -A15 CLAUDE.md
```

## Production Security Rules

- Never commit secrets.
- Run containers as non-root users where possible.
- Use `.env.example` only for templates.
- Validate all environment variables at startup.
- Do not expose unnecessary ports.
- Use least-privilege access for APIs, databases, SAP, GitHub, and Docker Hub.

## Production Docker Healthcheck Rule

For Docker Compose, add:

```yaml
healthcheck:
  test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"]
  interval: 30s
  timeout: 5s
  retries: 3
```

## CI/CD Rules

Create:

```text
.github/workflows/ci.yml
```

Pipeline must:

- install dependencies
- run tests
- build Docker image
- optionally push image after successful validation

## Testing Rules

Create tests before production release.

Required:

- unit tests
- API health test
- Docker startup test
- dependency install test

## Production Docker User Rule

Containers should not run as root when possible.

Add to Dockerfile:

```dockerfile
RUN useradd -m appuser
USER appuser
```



## Production RAG Architecture Rules

For production RAG projects, do not place all components in one large container.

Use separate services:

```text
fastapi-api = API layer
embedding-worker = embedding/model processing
chromadb = vector database
n8n = optional automation workflow
```

Recommended docker-compose services:

```text
api
embedding-worker
chromadb
n8n
```

Reason:

- Smaller API image
- Faster rebuilds
- Easier debugging
- Better scaling
- Cleaner separation of responsibilities