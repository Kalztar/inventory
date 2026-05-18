"""Add Category model and category_id to InventoryItem

Revision ID: ebe54d266e9b
Revises: d76e3339d6b6
Create Date: 2026-01-06 16:29:58.633584

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ebe54d266e9b'
down_revision: Union[str, None] = 'd76e3339d6b6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
