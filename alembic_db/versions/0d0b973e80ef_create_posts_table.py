"""create posts table

Revision ID: 0d0b973e80ef
Revises:
Create Date: 2026-02-28 18:53:01.510580

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "0d0b973e80ef"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "Posts",
        sa.Column("id", sa.Integer(), nullable=False, primary_key=True),
        sa.Column("title", sa.String(), nullable=False),
        
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('Posts')
    pass
