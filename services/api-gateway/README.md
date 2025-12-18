# DS3 API Gateway

API Gateway for DS3 microservices architecture.

## Responsibilities
- Route external requests to internal microservices
- Central entry point
- No business logic

## Routes
- GET /health
- GET /users/health
- POST /users

## Environment Variables
USER_SERVICE_URL=http://user-service:8000

## Run locally
cd services/api-gateway
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Important: allow shared imports
export PYTHONPATH=../..  # Windows: $env:PYTHONPATH="../.."

uvicorn app.main:app --reload --port 8000


docker build -t api-gateway -f services/api-gateway/Dockerfile .
docker build -t user-service -f services/user-service/Dockerfile .
docker run -p 8000:8000 api-gateway
docker ps -aq
docker images -aq

docker ps -a      # contenedores
docker images     # imágenes
docker volume ls  # volúmenes
docker network ls # redes

docker stop $(docker ps -aq)
docker rm $(docker ps -aq)
docker rmi -f $(docker images -aq)

docker compose up

docker compose up -d --build
