from alembic import op
import sqlalchemy as sa

revision = "create_articulos"
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table(
        "articulos",
        sa.Column("id", sa.Integer(), primary_key=True, index=True),
        sa.Column("nombre", sa.String(length=150), nullable=False, index=True),
        sa.Column("sku", sa.String(length=24), nullable=False, unique=True, index=True),
        sa.Column("categoria", sa.String(length=20), nullable=False),
        sa.Column("precio_unitario", sa.Numeric(10, 2), nullable=False),
        sa.Column("stock", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("descripcion", sa.String(length=500), nullable=True),
        sa.Column("disponible", sa.Boolean(), nullable=False, server_default=sa.text("TRUE")),
        sa.Column("fecha_registro", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("fecha_actualizacion", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint("sku", name="uq_articulo_sku"),
    )
    op.create_check_constraint("ck_articulo_precio_pos", "articulos", "precio_unitario > 0")
    op.create_check_constraint("ck_articulo_stock_nonneg", "articulos", "stock >= 0")

def downgrade() -> None:
    op.drop_table("articulos")
