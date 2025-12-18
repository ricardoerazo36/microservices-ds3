from fastapi import FastAPI
import pika

from app.api.v1.health import router as health_router
from app.api.v1.user import router as user_router
from shared.observability.metrics import setup_metrics
from shared.observability.logging import setup_logging

app = FastAPI(
    title="User Service",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(user_router)
setup_metrics(app)
logger = setup_logging("user-service")

logger.info("User service starting")



