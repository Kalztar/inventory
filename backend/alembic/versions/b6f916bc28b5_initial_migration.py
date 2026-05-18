"""Initial migration

Revision ID: b6f916bc28b5
Revises: d4c3fbdcc43e
Create Date: 2026-01-06 15:20:18.104709

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b6f916bc28b5'
down_revision: Union[str, None] = 'd4c3fbdcc43e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
