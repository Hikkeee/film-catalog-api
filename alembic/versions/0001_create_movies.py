"""Create the movies table."""
from alembic import op
import sqlalchemy as sa

revision = "0001_create_movies"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "movies",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("genre", sa.String(length=80), nullable=False),
        sa.Column("release_year", sa.Integer(), nullable=False),
        sa.Column("rating", sa.Integer(), nullable=False, server_default="0"),
        sa.CheckConstraint("length(trim(title)) > 0", name="ck_movies_title_not_blank"),
        sa.CheckConstraint("release_year BETWEEN 1888 AND 2100", name="ck_movies_year_range"),
        sa.CheckConstraint("rating BETWEEN 0 AND 10", name="ck_movies_rating_range"),
        sa.UniqueConstraint("title", "release_year", name="uq_movies_title_year"),
    )
    op.create_index("ix_movies_title", "movies", ["title"])
    op.create_index("ix_movies_genre", "movies", ["genre"])
    op.create_index("ix_movies_release_year", "movies", ["release_year"])


def downgrade():
    op.drop_index("ix_movies_release_year", table_name="movies")
    op.drop_index("ix_movies_genre", table_name="movies")
    op.drop_index("ix_movies_title", table_name="movies")
    op.drop_table("movies")

