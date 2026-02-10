# NEXUS Backend

FastAPI-based backend for NEXUS DSP platform with PostgreSQL and Redis.

## Quick Start

```bash
# Configure environment
cp .env.example .env

# Start infrastructure (PostgreSQL + Redis)
docker-compose up -d

# Install dependencies
pip install -r requirements.txt

# Run migrations
alembic upgrade head

# Start API server
python -m app.main
```

API will be available at http://localhost:8000

## API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Architecture

```
app/
├── api/v1/          REST API endpoints (versioned)
├── core/            Config, database, security
├── models/          SQLAlchemy models
├── services/        Business logic layer
└── repositories/    Data access layer
```

## Multi-Tenancy

Row-Level Security (RLS) is enabled on all tenant-scoped tables. Each request automatically filters data by `seat_id` from JWT token.

## Database Migrations

```bash
# Create migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

## Development

```bash
# Run with auto-reload
python -m app.main

# Access database
docker exec -it nexus-postgres psql -U nexus

# Access Redis
docker exec -it nexus-redis redis-cli
```

## Testing

```bash
pytest
```

## Production Deployment

1. Set proper `SECRET_KEY` in environment
2. Configure `DATABASE_URL` for production database
3. Set `ENVIRONMENT=production`
4. Use proper CORS origins
5. Enable HTTPS
6. Set up database connection pooling
7. Configure Redis for session management
