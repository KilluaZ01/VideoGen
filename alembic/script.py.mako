<% if op == 'upgrade' %>
"""Add new migration

Revision ID: ${up_revision}
Revises: ${down_revision}
Create Date: ${create_date}

"""
<% else %>
"""Initial migration

Revision ID: ${up_revision}
Revises: ${down_revision}
Create Date: ${create_date}

"""
<% endif %>

from alembic import op
import sqlalchemy as sa


def upgrade():
    # Add your upgrade logic here
    pass


def downgrade():
    # Add your downgrade logic here
    pass