import sys
import os

# Add the parent directory to sys.path so we can run this file directly for testing
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import pika
from app.core.config import settings

def start_consuming(queue_name: str):
    credentials = pika.PlainCredentials(settings.RABBITMQ_USER, settings.RABBITMQ_PASS)
    parameters = pika.ConnectionParameters(
        host=settings.RABBITMQ_HOST,
        port=settings.RABBITMQ_PORT,
        virtual_host='/',
        credentials=credentials
    )
    
    connection = pika.BlockingConnection(parameters)
    channel = connection.channel()
    
    # Ensure queue exists (durable=True required in RabbitMQ 4.x)
    channel.queue_declare(queue=queue_name, durable=True)
    
    def callback(ch, method, properties, body):
        print(f" [x] Received message: {body.decode()}")

    channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)
    
    print(f" [*] Waiting for messages in queue '{queue_name}'. To exit press CTRL+C")
    channel.start_consuming()

if __name__ == "__main__":
    start_consuming("test_queue")
