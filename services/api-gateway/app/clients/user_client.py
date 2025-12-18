import httpx
from app.config import USER_SERVICE_URL

def get_user_health():
    response = httpx.get(f"{USER_SERVICE_URL}/health")
    return response.json()


def create_user():
    response = httpx.post(f"{USER_SERVICE_URL}/users/")
    return response.json()

