#!/usr/bin/env python3
"""Helper script to run migrations programmatically"""

from alembic.config import Config
from alembic import command
import os
import sys

def init_alembic_config():
    """Initialize Alembic configuration"""
    alembic_cfg = Config("alembic.ini")
    alembic_cfg.set_main_option(
        "sqlalchemy.url",
        "postgresql://postgres:postgres@localhost:5432/migr_lab"
    )
    return alembic_cfg

def upgrade_head():
    """Upgrade to the head revision"""
    cfg = init_alembic_config()
    command.upgrade(cfg, "head")
    print("✓ Upgraded to head")

def downgrade_one():
    """Downgrade by one revision"""
    cfg = init_alembic_config()
    command.downgrade(cfg, "-1")
    print("✓ Downgraded by 1 revision")

def current_revision():
    """Show current revision"""
    cfg = init_alembic_config()
    command.current(cfg)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "upgrade":
            upgrade_head()
        elif cmd == "downgrade":
            downgrade_one()
        elif cmd == "current":
            current_revision()
        else:
            print(f"Unknown command: {cmd}")
    else:
        print("Usage: python run_migrations.py [upgrade|downgrade|current]")
