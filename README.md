# Play With Containers

A microservices-based movie inventory and billing system built with Docker containers. This project demonstrates containerized application architecture using Python Flask, PostgreSQL, and RabbitMQ.

## Prerequisites

- Docker and Docker Compose installed
- Vagrant and VirtualBox (optional, for VM-based setup)
- At least 4GB RAM available

## Architecture

The application consists of 6 microservices:

| Service | Port Mapping | Technology | Description |
|---------|--------------|------------|-------------|
| api-gateway | 3000:8080 | Python/APIFlask | Central API gateway that routes requests to other services |
| inventory-app | - | Python/Flask | Movie inventory CRUD API (internal port 8080) |
| billing-app | - | Python/Flask | Consumes messages from RabbitMQ queue and stores in billing DB |
| inventory-db | - | PostgreSQL | Inventory database (internal port 5432) |
| billing-db | - | PostgreSQL | Billing database (internal port 5432) |
| rabbitmq-app | - | RabbitMQ | Message queue for billing events (internal ports 5672/15672) |

## API Endpoints

### Movies API (`/api/movies`)
- `GET /api/movies` - Get all movies
- `GET /api/movies?title=<name>` - Get movie by title
- `GET /api/movies/<id>` - Get movie by ID
- `POST /api/movies` - Create new movie
- `PUT /api/movies/<id>` - Update movie by ID
- `DELETE /api/movies/<id>` - Delete movie by ID
- `DELETE /api/movies` - Delete all movies

### Billing API (`/api/billing`)
- `POST /api/billing` - Send billing request to RabbitMQ queue (consumed by billing-app internally)

## Configuration

### Environment Variables

Copy the `.env` files from each service directory and configure:

**api-gateway/.env**
```
PORT=8080
MOVIE_API=http://inventory-app:8080/api
RABBIT_HOST=rabbitmq-app
RABBIT_PORT=5672
RABBIT_USER=<YOUR_RABBIT_USER>
RABBIT_USER_PASS=<YOUR_RABBIT_PASSWORD>
ROUTING_KEY=<YOUR_ROUTING_KEY>
```

**inventory-app/.env**
```
PORT=8080
DB_HOST=inventory-db
DB_PORT=5432
DB_NAME=inventory_db
DB_USER=<YOUR_DB_USER>
DB_PASS=<YOUR_DB_PASSWORD>
```

**billing-app/.env**
```
DB_HOST=billing-db
DB_PORT=5432
DB_NAME=billing_db
DB_USER=<YOUR_DB_USER>
DB_PASS=<YOUR_DB_PASSWORD>
RABBIT_HOST=rabbitmq-app
RABBIT_PORT=5672
RABBIT_USER=<YOUR_RABBIT_USER>
RABBIT_USER_PASS=<YOUR_RABBIT_PASSWORD>
ROUTING_KEY=<YOUR_ROUTING_KEY>
```

## Setup

### Option 1: Using Docker Compose Directly

1. Clone the repository:
```bash
git clone <repository-url>
cd play-with-containers/srcs
```

2. Create and configure `.env` files in each service directory

3. Start all services:
```bash
docker compose up -d
```

4. Check service status:
```bash
docker compose ps
```

5. View logs:
```bash
docker compose logs -f
```

### Option 2: Using Vagrant

1. Install Vagrant and VirtualBox

2. Start the VM and provision:
```bash
vagrant up
```

3. Start services:
```bash
vagrant provision --provision-with start
```

4. Stop services:
```bash
vagrant provision --provision-with stop
```

## Usage

### Access the API

The API Gateway is accessible at `http://localhost:3000`

### Example Requests

**Create a movie:**
```bash
curl -X POST http://localhost:3000/api/movies \
  -H "Content-Type: application/json" \
  -d '{"title": "Inception", "description": "A dream within a dream"}'
```

**Get all movies:**
```bash
curl http://localhost:3000/api/movies
```

**Get movie by title:**
```bash
curl http://localhost:3000/api/movies?title=Inception
```

**Send billing request:**
```bash
curl -X POST http://localhost:3000/api/billing \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "number_of_items": 2, "total_amount": 25}'
```

## Docker Volumes

- `api-gateway-volume` - API Gateway logs (`/var/logs/api-gateway`)
- `billing-database-volume` - Billing database data (`/var/lib/postgresql/data/18`)
- `inventory-database-volume` - Inventory database data (`/var/lib/postgresql/data/18`)

## Docker Network

All services communicate through the `crud-net` Docker network. Only the API Gateway is exposed externally on port 3000 (mapped to internal port 8080). All other services are internal and not accessible from outside the Docker network.

## Security Notes

- All credentials are stored in `.env` files
- `.env` files are excluded from version control via `.gitignore`
- Containers run as non-root users (UID 1000)
- Only the API Gateway is exposed to the outside world

## Management Commands

**Stop all services:**
```bash
docker compose down
```

**Stop and remove volumes:**
```bash
docker compose down -v
```

**Rebuild a specific service:**
```bash
docker compose build <service-name>
```

**Restart a service:**
```bash
docker compose restart <service-name>
```

## Troubleshooting

**Check container logs:**
```bash
docker compose logs <service-name>
```

**Enter a container shell:**
```bash
docker compose exec <service-name> sh
```

**Verify database connections:**
```bash
docker compose exec inventory-db psql -U <YOUR_DB_USER> -d <YOUR_DB_NAME>
```
