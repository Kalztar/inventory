"""align assignments and inventory schema

Revision ID: 64d8b9052ff5
Revises: ebe54d266e9b
Create Date: 2026-01-07 09:45:44.362955

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '64d8b9052ff5'
down_revision: Union[str, None] = 'ebe54d266e9b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
