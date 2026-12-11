"""add nickname

Revision ID: 002
Revises: 001
Create Date: 2026-12-11

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '002'
down_revision: Union[str, None] = '001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Add nickname column as nullable first
    op.add_column('users', sa.Column('nickname', sa.String(length=50), nullable=True))

    # Update existing rows with nickname derived from name
    op.execute("UPDATE users SET nickname = lower(name)")

    # Make nickname non-nullable
    op.alter_column('users', 'nickname', existing_type=sa.String(length=50), nullable=False)


def downgrade() -> None:
    op.drop_column('users', 'nickname')
