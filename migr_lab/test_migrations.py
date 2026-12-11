#!/usr/bin/env python3
"""Test script for schema changes migrations"""

from alembic.config import Config
from alembic import command
from sqlalchemy.orm import Session
from db import engine
from models import User, Task, Comment


def run_migrations(target='head'):
    """Run Alembic migrations"""
    cfg = Config("alembic.ini")
    cfg.set_main_option("sqlalchemy.url", "postgresql://postgres:postgres@localhost:5432/migr_lab")
    command.upgrade(cfg, target)
    print(f"✓ Upgraded to {target}")


def show_migration_history():
    """Show all migrations"""
    cfg = Config("alembic.ini")
    cfg.set_main_option("sqlalchemy.url", "postgresql://postgres:postgres@localhost:5432/migr_lab")
    print("\n=== Alembic History ===")
    command.history(cfg)


def test_nicknames():
    """Test nickname field"""
    print("\n=== Testing Nicknames ===")
    with Session(engine) as session:
        users = session.query(User).all()
        for user in users:
            print(f"{user.name} → @{user.nickname}")


def test_comments():
    """Test comments and relationships"""
    print("\n=== Testing Comments ===")
    with Session(engine) as session:
        # Add a comment to first task
        task = session.query(Task).first()
        if task:
            comment = Comment(text="Great task to work on!", task_id=task.id)
            session.add(comment)
            session.commit()
            print(f"✓ Added comment to task: {task.title}")

            # Print task with comments
            task = session.query(Task).filter_by(id=task.id).first()
            print(f"Task: {task.title}")
            for c in task.comments:
                print(f"  └ {c.text}")


def downgrade_migrations(steps=1):
    """Downgrade migrations"""
    cfg = Config("alembic.ini")
    cfg.set_main_option("sqlalchemy.url", "postgresql://postgres:postgres@localhost:5432/migr_lab")
    for _ in range(steps):
        command.downgrade(cfg, "-1")
    print(f"✓ Downgraded {steps} step(s)")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "upgrade":
            run_migrations("head")
            show_migration_history()
            test_nicknames()
            test_comments()
        elif cmd == "downgrade":
            steps = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            downgrade_migrations(steps)
            show_migration_history()
        elif cmd == "history":
            show_migration_history()
        else:
            print(f"Unknown command: {cmd}")
    else:
        print("Usage: python test_migrations.py [upgrade|downgrade|history]")
