# Migrations Lab (migr_lab)

A SQLAlchemy ORM project with Alembic migrations demonstrating database versioning and schema management.

## Project Structure

```
migr_lab/
├── alembic.ini              # Alembic configuration
├── db.py                    # Database engine and Base setup
├── models.py                # User and Task ORM models
├── queries.py               # Query functions using migrations schema
├── run_migrations.py        # Migration runner script
├── migrations/              # Alembic migrations directory
│   ├── __init__.py
│   ├── env.py               # Alembic environment configuration
│   ├── script.py.mako       # Migration template
│   └── versions/
│       ├── __init__.py
│       └── 001_create_users_and_tasks.py    # Initial migration
└── README.md
```

## Setup

### 1. Create Database

```bash
# Using psql
psql -U postgres -c "CREATE DATABASE migr_lab"

# Or use the Python models module
python models.py
```

### 2. Models

The project defines two related models:

**User**
- `id` (Integer, Primary Key)
- `name` (String)
- `email` (String, Unique)
- `tasks` (Relationship to Task)

**Task**
- `id` (Integer, Primary Key)
- `title` (String)
- `done` (Boolean, default=False)
- `priority` (Integer, default=3)
- `user_id` (ForeignKey to users.id)
- `user` (Relationship to User)

### 3. Migrations

The project uses Alembic for database schema versioning.

**Current Migration: `001_create_users_and_tasks.py`**

This migration creates:
- `users` table with unique constraint on email
- `tasks` table with foreign key reference to users

#### Running Migrations

```bash
# Upgrade to latest (head)
python run_migrations.py upgrade

# Downgrade by one revision
python run_migrations.py downgrade

# Check current revision
python run_migrations.py current
```

## Usage

### Query Functions

```python
from sqlalchemy.orm import Session
from db import engine
from queries import *

with Session(engine) as session:
    # Find user by email
    user = find_user_by_email(session, "alice@example.com")
    
    # Get all incomplete tasks
    undone_tasks(session)
    
    # Print user's tasks
    print_user_tasks(session, 1)
    
    # Seed test data
    seed_data(session)
```

## Migration Details

### Upgrade (001)
Creates users and tasks tables with:
- UniqueConstraint: `uq_users_email` on users.email
- ForeignKeyConstraint: `fk_tasks_user_id` on tasks.user_id

### Downgrade
Drops tasks table, then users table (reverse order due to FK dependency)

## Key Concepts

1. **Migrations Track Schema Changes**: Each migration file documents what changed
2. **Order Matters**: Users table created before tasks (FK dependency)
3. **Reversible**: Can upgrade/downgrade schema to any point in history
4. **SQLAlchemy Integration**: Models and migrations stay in sync
5. **No Direct create_all()**: Schema managed entirely through migrations

## Configuration

Database connection string in `db.py`:
```python
DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/migr_lab"
```

Alembic configuration in `migrations/env.py`:
- Imports models for autogenerate support
- Sets target_metadata from Base.metadata
- Configures SQLAlchemy URL

## Testing Migrations

```bash
# 1. Upgrade to latest
python run_migrations.py upgrade

# 2. Verify tables exist
# psql -d migr_lab -c "\d tasks"

# 3. Seed data
python queries.py

# 4. Query data
# psql -d migr_lab -c "SELECT * FROM users"
```
