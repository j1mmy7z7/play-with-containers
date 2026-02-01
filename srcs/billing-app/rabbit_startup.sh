#!/usr/bin/env bash
set -e

echo "Starting RabbitMQ..."
exec rabbitmq-server &

echo "Waiting for RabbitMQ to start..."
sleep 5
count=0
until rabbitmq-diagnostics check_running >/dev/null 2>&1 || (( count++ >= 60 )); do
    sleep 1
done

if ! rabbitmq-diagnostics check_running >/dev/null 2>&1; then
    echo "Error: RabbitMQ did not start in time."
    exit 1
fi

echo "RabbitMQ is up! Configuring users..."

if ! rabbitmqctl list_users | grep -q "^$RABBITMQ_USER\s"; then
    echo "Creating app user..."
    rabbitmqctl add_user "$RABBITMQ_USER" "$RABBITMQ_PASS"
    rabbitmqctl set_permissions  -p / "$RABBITMQ_USER" ".*" ".*" ".*"
else
    echo "App user already exists, skipping."
fi

echo "RabbitMQ setup completed!"

wait -n
