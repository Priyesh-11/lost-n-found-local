"""add_verification_token_expires

Revision ID: 69ddb8f9113d
Revises: eb9813fd011d
Create Date: 2025-11-30 12:02:29.611420

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = '69ddb8f9113d'
down_revision: Union[str, None] = 'eb9813fd011d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Add verification_token_expires column to users table
    op.add_column('users', sa.Column('verification_token_expires', sa.DateTime(timezone=True), nullable=True))


def downgrade() -> None:
    # Remove verification_token_expires column from users table
    op.drop_column('users', 'verification_token_expires')
