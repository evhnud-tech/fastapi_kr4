"""add product description

Revision ID: 0002_add_description_to_product
Revises: 0001_create_product_table
Create Date: 2026-05-02 00:05:00.000000
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "0002_add_description_to_product"
down_revision = "0001_create_product_table"
branch_labels = None
depends_on = None


def upgrade() -> None:
    with op.batch_alter_table("product") as batch_op:
        batch_op.add_column(
            sa.Column("description", sa.String(length=500), nullable=False, server_default="")
        )
    with op.batch_alter_table("product") as batch_op:
        batch_op.alter_column("description", server_default=None)


def downgrade() -> None:
    with op.batch_alter_table("product") as batch_op:
        batch_op.drop_column("description")
