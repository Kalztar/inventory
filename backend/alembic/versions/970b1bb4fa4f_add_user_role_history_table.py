"""Add user_role_history table

Revision ID: 970b1bb4fa4f
Revises: 9fe48c31922a
Create Date: 2026-01-15 10:53:36.083932

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '970b1bb4fa4f'
down_revision: Union[str, None] = '9fe48c31922a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
