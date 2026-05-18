"""Add Category model and category_id to InventoryItem

Revision ID: ffd3af578ac0
Revises: 38ef528a5ab0
Create Date: 2026-01-06 16:23:20.449669

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ffd3af578ac0'
down_revision: Union[str, None] = '38ef528a5ab0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
