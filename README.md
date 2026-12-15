# CORA

Domain-agnostic, multi-tenant AI support platform.

## Backend

```bash
cd backend
cp .env.example .env
uv sync
uv run uvicorn app.main:app --reload
```

- API running check: http://localhost:8000/health
- MongoDB check: http://localhost:8000/health/db
- Docs: http://localhost:8000/docs

Tests: `uv run pytest`
