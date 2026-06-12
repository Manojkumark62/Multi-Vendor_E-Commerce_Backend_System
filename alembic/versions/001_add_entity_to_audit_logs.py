"""Add entity column to audit_logs table

Revision ID: 001
Revises: 
Create Date: 2026-06-11 23:57:17.896192

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    """Add entity column to audit_logs if it doesn't exist."""
    op.add_column('audit_logs', sa.Column('entity', sa.String(50), nullable=True))


def downgrade():
    """Remove entity column from audit_logs."""
    op.drop_column('audit_logs', 'entity')
