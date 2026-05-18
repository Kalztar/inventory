"""update all models

Revision ID: e61361b085fa
Revises: 0ea14df9037c
Create Date: 2026-01-07 10:39:11.124993

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e61361b085fa'
down_revision: Union[str, None] = '0ea14df9037c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
