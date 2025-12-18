import pika
import json
import os

RABBITMQ_URL = os.getenv("RABBITMQ_URL", "amqp://guest:guest@rabbitmq:5672/")

def publish_event(event: str, payload: dict, queue: str = "user_created_queue"):
    params = pika.URLParameters(RABBITMQ_URL)
    connection = pika.BlockingConnection(params)
    channel = connection.channel()
    channel.queue_declare(queue=queue)

    message = json.dumps({
        "event": event,
        "payload": payload
    })

    channel.basic_publish(exchange="", routing_key=queue, body=message)
    connection.close()
