"""merge research project migration heads

Revision ID: 51ee84a6da44
Revises: 0d99e55b6584, 5a3abf6ded07
Create Date: 2026-12-20 01:20:19.101676

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '51ee84a6da44'
down_revision: Union[str, Sequence[str], None] = ('0d99e55b6584', '5a3abf6ded07')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
