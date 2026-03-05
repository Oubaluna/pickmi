"""initial schema

Revision ID: 001
Revises:
Create Date: 2026-02-14

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects.postgresql import UUID

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Extensions
    op.execute("CREATE EXTENSION IF NOT EXISTS btree_gist")

    # Users
    op.create_table(
        "users",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column("supabase_uid", sa.String(), nullable=False),
        sa.Column("email", sa.String(), nullable=True),
        sa.Column("onboarding_step", sa.Integer(), server_default="0"),
        sa.Column("onboarding_completed", sa.Boolean(), server_default="false"),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),
    )
    op.create_index("ix_users_supabase_uid", "users", ["supabase_uid"], unique=True)

    # Salons
    op.create_table(
        "salons",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "user_id",
            UUID(as_uuid=True),
            sa.ForeignKey("users.id"),
            nullable=False,
            unique=True,
        ),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("address", sa.String(), nullable=True),
        sa.Column("city", sa.String(), nullable=True),
        sa.Column("postal_code", sa.String(5), nullable=True),
        sa.Column("phone", sa.String(), nullable=True),
        sa.Column("ai_phone", sa.String(), nullable=True),
        sa.Column("email", sa.String(), nullable=True),
        sa.Column("retell_agent_id", sa.String(), nullable=True),
        sa.Column("retell_phone_number_id", sa.String(), nullable=True),
        sa.Column("ai_name", sa.String(), server_default="'Sophie'"),
        sa.Column("ai_voice_id", sa.String(), nullable=True),
        sa.Column("greeting_style", sa.String(), server_default="'formal'"),
        sa.Column("cancellation_hours", sa.Integer(), server_default="24"),
        sa.Column("buffer_minutes", sa.Integer(), server_default="5"),
        sa.Column("accept_walkins", sa.Boolean(), server_default="true"),
        sa.Column("handoff_phone", sa.String(), nullable=True),
        sa.Column("handoff_enabled", sa.Boolean(), server_default="true"),
        sa.Column("trial_ends_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "subscription_status", sa.String(), server_default="'trial'"
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),
    )

    # Stylists
    op.create_table(
        "stylists",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "salon_id",
            UUID(as_uuid=True),
            sa.ForeignKey("salons.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("color", sa.String(7), server_default="'#3B82F6'"),
        sa.Column("is_active", sa.Boolean(), server_default="true"),
        sa.Column("sort_order", sa.Integer(), server_default="0"),
        sa.Column("phone", sa.String(), nullable=True),
        sa.Column("specialties", sa.Text(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),
    )

    # Services
    op.create_table(
        "services",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "salon_id",
            UUID(as_uuid=True),
            sa.ForeignKey("salons.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("category", sa.String(), server_default="'coupe'"),
        sa.Column("duration_minutes", sa.Integer(), nullable=False),
        sa.Column("processing_minutes", sa.Integer(), server_default="0"),
        sa.Column("price", sa.Numeric(8, 2), nullable=False),
        sa.Column("price_max", sa.Numeric(8, 2), nullable=True),
        sa.Column("is_active", sa.Boolean(), server_default="true"),
        sa.Column("sort_order", sa.Integer(), server_default="0"),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),
    )

    # Stylist-Service M2M
    op.create_table(
        "stylist_services",
        sa.Column(
            "stylist_id",
            UUID(as_uuid=True),
            sa.ForeignKey("stylists.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        sa.Column(
            "service_id",
            UUID(as_uuid=True),
            sa.ForeignKey("services.id", ondelete="CASCADE"),
            primary_key=True,
        ),
    )

    # Weekly Schedules
    op.create_table(
        "weekly_schedules",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "stylist_id",
            UUID(as_uuid=True),
            sa.ForeignKey("stylists.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("day_of_week", sa.Integer(), nullable=False),
        sa.Column("is_working", sa.Boolean(), server_default="true"),
        sa.Column("start_time", sa.Time(), nullable=True),
        sa.Column("end_time", sa.Time(), nullable=True),
        sa.Column("break_start", sa.Time(), nullable=True),
        sa.Column("break_end", sa.Time(), nullable=True),
        sa.UniqueConstraint("stylist_id", "day_of_week", name="uq_stylist_day"),
    )

    # Schedule Overrides
    op.create_table(
        "schedule_overrides",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "stylist_id",
            UUID(as_uuid=True),
            sa.ForeignKey("stylists.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("override_type", sa.String(), nullable=False),
        sa.Column("start_time", sa.Time(), nullable=True),
        sa.Column("end_time", sa.Time(), nullable=True),
        sa.Column("reason", sa.String(), nullable=True),
        sa.UniqueConstraint("stylist_id", "date", name="uq_stylist_date"),
    )

    # Clients
    op.create_table(
        "clients",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "salon_id",
            UUID(as_uuid=True),
            sa.ForeignKey("salons.id"),
            nullable=False,
        ),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("phone", sa.String(), nullable=False, index=True),
        sa.Column("email", sa.String(), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column(
            "preferred_stylist_id",
            UUID(as_uuid=True),
            sa.ForeignKey("stylists.id"),
            nullable=True,
        ),
        sa.Column("visit_count", sa.Integer(), server_default="0"),
        sa.Column("last_visit_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),
        sa.UniqueConstraint("salon_id", "phone", name="uq_salon_client_phone"),
    )

    # Call Logs
    op.create_table(
        "call_logs",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "salon_id",
            UUID(as_uuid=True),
            sa.ForeignKey("salons.id"),
            nullable=False,
        ),
        sa.Column("retell_call_id", sa.String(), nullable=False, unique=True),
        sa.Column("caller_phone", sa.String(), nullable=False),
        sa.Column("caller_name", sa.String(), nullable=True),
        sa.Column("is_known_client", sa.Boolean(), server_default="false"),
        sa.Column(
            "client_id",
            UUID(as_uuid=True),
            sa.ForeignKey("clients.id"),
            nullable=True,
        ),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("ended_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("duration_seconds", sa.Integer(), server_default="0"),
        sa.Column("outcome", sa.String(), nullable=False),
        sa.Column("transcript", sa.Text(), nullable=True),
        sa.Column("summary", sa.Text(), nullable=True),
        sa.Column("audio_url", sa.String(), nullable=True),
        sa.Column("was_transferred", sa.Boolean(), server_default="false"),
        sa.Column("transfer_reason", sa.String(), nullable=True),
        sa.Column("sentiment", sa.String(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),
    )

    # Appointments
    op.create_table(
        "appointments",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "salon_id",
            UUID(as_uuid=True),
            sa.ForeignKey("salons.id"),
            nullable=False,
        ),
        sa.Column(
            "stylist_id",
            UUID(as_uuid=True),
            sa.ForeignKey("stylists.id"),
            nullable=False,
        ),
        sa.Column(
            "client_id",
            UUID(as_uuid=True),
            sa.ForeignKey("clients.id"),
            nullable=True,
        ),
        sa.Column("client_name", sa.String(), nullable=False),
        sa.Column("client_phone", sa.String(), nullable=False),
        sa.Column(
            "service_id",
            UUID(as_uuid=True),
            sa.ForeignKey("services.id"),
            nullable=False,
        ),
        sa.Column("service_name", sa.String(), nullable=False),
        sa.Column("start_time", sa.DateTime(timezone=True), nullable=False),
        sa.Column("end_time", sa.DateTime(timezone=True), nullable=False),
        sa.Column("status", sa.String(), server_default="'confirmed'", index=True),
        sa.Column("booked_by", sa.String(), server_default="'ai'"),
        sa.Column(
            "call_log_id",
            UUID(as_uuid=True),
            sa.ForeignKey("call_logs.id"),
            nullable=True,
        ),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("price", sa.Numeric(8, 2), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
        ),
    )

    # Add tstzrange generated column and EXCLUDE constraint for anti-double-booking
    op.execute("""
        ALTER TABLE appointments
        ADD COLUMN time_range tstzrange
        GENERATED ALWAYS AS (tstzrange(start_time, end_time, '[)')) STORED
    """)

    op.execute("""
        ALTER TABLE appointments
        ADD CONSTRAINT no_overlapping_appointments
        EXCLUDE USING GIST (
            stylist_id WITH =,
            time_range WITH &&
        )
        WHERE (status NOT IN ('cancelled'))
    """)


def downgrade() -> None:
    op.drop_table("appointments")
    op.drop_table("call_logs")
    op.drop_table("clients")
    op.drop_table("schedule_overrides")
    op.drop_table("weekly_schedules")
    op.drop_table("stylist_services")
    op.drop_table("services")
    op.drop_table("stylists")
    op.drop_table("salons")
    op.drop_table("users")
