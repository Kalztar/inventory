"""fix maintenance record types

Revision ID: 7714ba38e31f
Revises: 33642d8091b3
Create Date: 2026-01-22 09:58:34.215606

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7714ba38e31f'
down_revision: Union[str, None] = '33642d8091b3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
