import pika
from app.core.config import settings

def get_connection():
    credentials = pika.PlainCredentials(settings.RABBITMQ_USER, settings.RABBITMQ_PASS)
    parameters = pika.ConnectionParameters(
        host=settings.RABBITMQ_HOST,
        port=settings.RABBITMQ_PORT,
        virtual_host='/',
        credentials=credentials
    )
    return pika.BlockingConnection(parameters)

def publish_message(queue_name: str, message: str):
    connection = get_connection()
    channel = connection.channel()
    
    # Ensure queue exists before publishing (durable=True required in RabbitMQ 4.x)
    channel.queue_declare(queue=queue_name, durable=True)
    
    # Publish to the default exchange
    channel.basic_publish(exchange='', routing_key=queue_name, body=message)
    
    connection.close()
