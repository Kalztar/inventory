"""Refactor string lengths and add maintenance schema

Revision ID: 38ef528a5ab0
Revises: ef85c43efce3
Create Date: 2026-01-06 16:00:56.960455

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '38ef528a5ab0'
down_revision: Union[str, None] = 'ef85c43efce3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
