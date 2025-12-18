from shared.messaging.publisher import publish_event


def process_user_created(user):
    publish_event("user.processed", {"user_id": user["id"]})
