"""update

Revision ID: 302c112d5cc7
Revises: e61361b085fa
Create Date: 2026-01-07 10:41:03.248058

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '302c112d5cc7'
down_revision: Union[str, None] = 'e61361b085fa'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
