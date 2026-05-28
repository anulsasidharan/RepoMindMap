# Environment Variables

Copy `.env.example` to `.env` and fill in values before running `docker-compose up`.

## Backend (`backend/.env`)

```env
# PostgreSQL — repo metadata, user sessions, cached snapshots
DATABASE_URL=postgresql://user:pass@localhost:5432/repomindmap

# Redis — parsed graph cache + Celery broker
REDIS_URL=redis://localhost:6379/0
CELERY_BROKER_URL=redis://localhost:6379/1

# Neo4j — Phase 4+ persistent graph storage
NEO4J_URL=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=

# OpenSearch — Phase 4+ symbol indexing
OPENSEARCH_URL=http://localhost:9200

# GitHub — required for private repos; raises rate limit for public repos
GITHUB_TOKEN=

# S3-compatible storage — for PNG/SVG/HTML/JSON exports
AWS_S3_BUCKET=repomindmap-exports
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=us-east-1

# LLM keys — Phase 5 AI features
ANTHROPIC_API_KEY=
OPENAI_API_KEY=
```

## Frontend (`frontend/.env.local`)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Services Started Per Phase

| Phase | Required Services                            |
|-------|----------------------------------------------|
| 1     | FastAPI, PostgreSQL                          |
| 2     | FastAPI, PostgreSQL                          |
| 3     | FastAPI, PostgreSQL, Redis, Celery worker    |
| 4     | All above + Neo4j, OpenSearch                |
| 5     | All above (+ LLM API keys configured)        |

## Docker Compose

Run all services:
```bash
docker-compose up -d
```

Backend only (for development):
```bash
docker-compose up -d db redis
cd backend && uvicorn app.main:app --reload
```

Frontend only:
```bash
cd frontend && npm run dev
```
