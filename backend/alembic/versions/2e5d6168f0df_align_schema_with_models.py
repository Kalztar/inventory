"""align schema with models

Revision ID: 2e5d6168f0df
Revises: 302c112d5cc7
Create Date: 2026-01-07 11:32:30.185627

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2e5d6168f0df'
down_revision: Union[str, None] = '302c112d5cc7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
