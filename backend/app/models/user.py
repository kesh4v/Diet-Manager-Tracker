import uuid
from app.database.base import Base
from datetime import datetime
from sqlalchemy import String, DateTime, Text, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column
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




class UserProfile(TimestampMixin, Base):
    __tablename__ = "user_profiles"

    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
    profile_picture_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    unit_system: Mapped[str] = mapped_column(UNIT_SYSTEM, nullable=False, default="metric", server_default="metric")
    timezone: Mapped[str] = mapped_column(String(64), nullable=False, default="UTC")
