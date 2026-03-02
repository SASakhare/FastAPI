"""add content  column to Posts table

Revision ID: 00af4ce45a2e
Revises: 0d0b973e80ef
Create Date: 2026-02-28 19:32:02.232449

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '00af4ce45a2e'
down_revision: Union[str, Sequence[str], None] = '0d0b973e80ef'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.add_column("Posts",
                sa.Column('content',sa.String(),nullable=False),
                )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('Posts','content')
    pass
