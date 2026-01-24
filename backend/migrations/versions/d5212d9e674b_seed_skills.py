"""seed skills

Revision ID: d5212d9e674b
Revises: 8bb88c9b108d
Create Date: 2026-01-24 07:27:53.047413

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd5212d9e674b'
down_revision: Union[str, Sequence[str], None] = '8bb88c9b108d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

from app.core.constants.skills import SKILLS


def upgrade() -> None:
    """Upgrade schema."""
    skills_table = sa.table(
        "skills",
        sa.column("code", sa.String),
        sa.column("name", sa.String),
        sa.column("max_level", sa.Integer),
    )

    op.bulk_insert(
        skills_table,
        SKILLS
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DELETE FROM skills")
