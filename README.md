# Event-Driven FastAPI Background Workers

This repository demonstrates a decoupled, event-driven microservice architecture using FastAPI, Celery, and RabbitMQ. It is designed to handle asynchronous background tasks across specific routed queues (e.g., email verification) without blocking the main API thread.

## Architecture Overview

*   **FastAPI (API):** Serves the HTTP endpoints and publishes tasks to the message broker.
*   **Celery Worker:** Listens to a dedicated `auth_queue` to process background tasks. It is explicitly configured without gossip or heartbeat features to prevent transient queue creation errors in modern RabbitMQ versions.
*   **Custom Consumer:** A standalone Python service that consumes specific AMQP messages directly.
*   **RabbitMQ:** The centralized message broker running as a standalone container.

## Prerequisites

*   Docker
*   Docker Compose

## Local Development Setup

### 1. Start the RabbitMQ Broker

RabbitMQ is hosted in a standalone Docker container, completely separate from the application's Compose network. 

Run the following command to start RabbitMQ with the management plugin enabled:

```bash
docker run -d -p 5672:5672 -p 15672:15672 rabbitmq:management
