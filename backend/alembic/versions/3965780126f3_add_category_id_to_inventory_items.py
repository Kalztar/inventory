"""Add category_id to inventory_items

Revision ID: 3965780126f3
Revises: ffd3af578ac0
Create Date: 2026-01-06 16:25:42.702394

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3965780126f3'
down_revision: Union[str, None] = 'ffd3af578ac0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
