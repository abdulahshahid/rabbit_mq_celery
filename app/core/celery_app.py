from celery import Celery
from app.core.config import settings

broker_url = f"amqp://{settings.RABBITMQ_USER}:{settings.RABBITMQ_PASS}@{settings.RABBITMQ_HOST}:{settings.RABBITMQ_PORT}//"

celery_app = Celery(
    "worker",
    broker=broker_url,
    include=["app.tasks.email_tasks"]
)

# 1. Remove the RPC backend if you have one. Set it to None or omit it entirely.
celery_app.conf.result_backend = None

# 2. Tell Celery to stop creating temporary queues for worker chatter
celery_app.conf.update(
    worker_enable_remote_control=False,  # Disables the transient pidbox queues
    worker_send_task_events=False,       # Disables transient event queues
    broker_connection_retry_on_startup=True # Good practice for newer Celery versions
)

celery_app.conf.task_routes = {
    "app.tasks.email_tasks.send_verification_email": "auth_queue"
}