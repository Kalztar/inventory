"""align schema with integer IDs

Revision ID: 9e8645e8cacd
Revises: 2e5d6168f0df
Create Date: 2026-01-09 12:10:00.952927

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9e8645e8cacd'
down_revision: Union[str, None] = '2e5d6168f0df'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
