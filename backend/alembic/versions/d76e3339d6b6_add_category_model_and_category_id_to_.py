"""Add Category model and category_id to InventoryItem

Revision ID: d76e3339d6b6
Revises: 3965780126f3
Create Date: 2026-01-06 16:27:47.653776

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd76e3339d6b6'
down_revision: Union[str, None] = '3965780126f3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
