from celery import Celery
from app.core.config import settings

# Construct the RabbitMQ broker URL using credentials from config
broker_url = f"amqp://{settings.RABBITMQ_USER}:{settings.RABBITMQ_PASS}@{settings.RABBITMQ_HOST}:{settings.RABBITMQ_PORT}//"

celery_app = Celery(
    "worker",
    broker=broker_url,
    include=["app.tasks.email_tasks"]
)

# Route the email tasks to the specific queue
celery_app.conf.task_routes = {
    "app.tasks.email_tasks.send_verification_email": "email_verification_queue"
}
