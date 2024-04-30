#!/bin/bash

echo "Waiting for MongoDB and RabbitMQ..."

while ! nc -z mongo ${MONGO_PORT}; do
  sleep 0.1
done
echo "MongoDB started"

while ! nc -z rabbitmq 5672; do
  sleep 0.1
done
echo "RabbitMQ started"

gunicorn -k uvicorn.workers.UvicornWorker main:app --bind 0.0.0.0:8000