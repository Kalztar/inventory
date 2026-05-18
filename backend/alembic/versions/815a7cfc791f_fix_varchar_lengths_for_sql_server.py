"""Fix VARCHAR lengths for SQL Server

Revision ID: 815a7cfc791f
Revises: b6f916bc28b5
Create Date: 2026-01-06 15:30:56.186908

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '815a7cfc791f'
down_revision: Union[str, None] = 'b6f916bc28b5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
