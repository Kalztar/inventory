"""Make role required, remove default staff

Revision ID: 9fe48c31922a
Revises: 755942ba7728
Create Date: 2026-01-14 15:34:56.568478

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9fe48c31922a'
down_revision: Union[str, None] = '755942ba7728'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
