"""add content column to posts table

Revision ID: cb8bb6aefdd3
Revises: d406d2c11c53
Create Date: 2025-10-23 19:52:16.648948

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cb8bb6aefdd3'
down_revision: Union[str, Sequence[str], None] = 'd406d2c11c53'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts', 'content')
    pass
