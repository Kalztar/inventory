"""update user role history relationships

Revision ID: 33642d8091b3
Revises: 970b1bb4fa4f
Create Date: 2026-01-20 09:42:35.556938

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '33642d8091b3'
down_revision: Union[str, None] = '970b1bb4fa4f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
