"""add foreign-key to posts table

Revision ID: d8f68028cac2
Revises: c03a668e88d4
Create Date: 2026-03-01 11:34:25.589648

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd8f68028cac2'
down_revision: Union[str, Sequence[str], None] = 'c03a668e88d4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.add_column('Posts',sa.Column('owner_id',sa.Interval(),nullable=False))
    op.create_foreign_key('post_user_fk',source_table='Posts')

def downgrade() -> None:
    """Downgrade schema."""
    pass
