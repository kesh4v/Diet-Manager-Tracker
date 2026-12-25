import uuid
from app.database.base import Base
from datetime import datetime
from sqlalchemy import String, DateTime, Text, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import INET
from ipaddress import IPv4Address
from app.database.mixins import TimestampMixin
from app.database.enums import UserStatus, UnitSystem
from app.database.enums import USER_STATUS, UNIT_SYSTEM



class User(TimestampMixin, Base):
    __tablename__ = "users"

    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
    username: Mapped[str | None] = mapped_column(String(25), nullable=True, unique=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[str] = mapped_column(USER_STATUS, default="active", nullable=False, server_default="active")
    email_verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    last_login_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    # relationship with user_profile:
    profile: Mapped["UserProfile | None"] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
        passive_deletes=True
    )
    # relationship with auth_session:
    auth_session: Mapped[list[AuthSession]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
        passive_deletes=True
    )





class UserProfile(TimestampMixin, Base):
    __tablename__ = "user_profiles"

    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
    profile_picture_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    unit_system: Mapped[str] = mapped_column(UNIT_SYSTEM, nullable=False, default="metric", server_default="metric")
    timezone: Mapped[str] = mapped_column(String(64), nullable=False, default="UTC")

    # relationship with user:
    user: Mapped["User | None"] = relationship(
        back_populates="profile"
    )



class AuthSession(TimestampMixin, Base):
    __tablename__ = "auth_sessions"

    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    refresh_token_hash: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    revoked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=True)
    last_used_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=True)
    user_agent: Mapped[str | None] = mapped_column(Text, nullable=True)
    ip_address: Mapped[IPv4Address] = mapped_column(INET, nullable=True)

    # relationship with user:
    user: Mapped["User | None"] = relationship(
        back_populates="auth_sessions"
    )