"""add description, province, island to locations

Revision ID: 755942ba7728
Revises: 9e8645e8cacd
Create Date: 2026-01-09 12:12:04.423491

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '755942ba7728'
down_revision: Union[str, None] = '9e8645e8cacd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
