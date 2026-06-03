# YouthConnex GIS - Database Initialization Script

This directory contains database initialization and migration scripts.

## Setup

Run migrations and seed data:

```bash
# Using Alembic (when migrations are added)
alembic upgrade head

# Seed synthetic data
python scripts/seed.py
```
