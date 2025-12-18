from app.domain.models.user import User
from shared.messaging.publisher import publish_event
from shared.messaging.events import USER_CREATED_EVENT
from shared.observability.logging import setup_logging

logger = setup_logging("user-service")

def create_user():
    user = User(
        id="uuid-dummy",
        email="user@demo.com"
    )

    logger.info("Creating user", extra={"user_id": user.id})

    publish_event(
        event=USER_CREATED_EVENT,
        payload=user.model_dump()
    )

    logger.info("User created event published")

    return user.model_dump()

