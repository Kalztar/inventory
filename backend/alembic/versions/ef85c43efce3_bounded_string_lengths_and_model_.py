"""Bounded String lengths and model refactor

Revision ID: ef85c43efce3
Revises: 815a7cfc791f
Create Date: 2026-01-06 15:48:16.733994

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ef85c43efce3'
down_revision: Union[str, None] = '815a7cfc791f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
