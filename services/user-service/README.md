## Run locally (without Docker)

```bash
cd services/user-service
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Important: allow shared imports
export PYTHONPATH=../..  # Windows: $env:PYTHONPATH="../.."

uvicorn app.main:app --reload --port 8001

--Execute test

pytest


cd /mnt/c/Users/PC/Desktop/microservices-ds3
docker build -t user-service -f services/user-service/Dockerfile .
docker images
docker run -p 8001:8001 user-service
http://localhost:8001/health
