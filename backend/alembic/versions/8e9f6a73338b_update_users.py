"""update users

Revision ID: 8e9f6a73338b
Revises: 64d8b9052ff5
Create Date: 2026-01-07 10:32:40.284012

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8e9f6a73338b'
down_revision: Union[str, None] = '64d8b9052ff5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
