import uuid
from datetime import datetime, timezone
from typing import List, Optional

from sqlmodel import Field, Relationship, SQLModel

from .enums import VpnKeyStatus, VpnProvider


class User(SQLModel, table=True):
    __tablename__ = "users"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    telegram_id: int = Field(
        index=True,
        unique=True,
        description="Telegram user chat_id",
    )
    username: Optional[str] = Field(default=None, max_length=64)
    first_name: Optional[str] = Field(default=None, max_length=128)
    last_name: Optional[str] = Field(default=None, max_length=128)

    is_active: bool = Field(default=True, index=True)

    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: Optional[datetime] = Field(default_factory=None)

    vpn_keys: List["VpnKey"] = Relationship(back_populates="user")


class VpnKey(SQLModel, table=True):
    __tablename__ = "vpn_keys"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)

    user_id: uuid.UUID = Field(foreign_key="users.id", index=True)

    provider: VpnProvider = Field(
        default=VpnProvider.OUTLINE,
        index=True,
    )

    access_key: str = Field(
        description="VPN access key / URL",
    )

    status: VpnKeyStatus = Field(
        default=VpnKeyStatus.ACTIVE,
        index=True,
    )

    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    expires_at: datetime = Field(index=True)
    revoked_at: Optional[datetime] = Field(default=None)

    user: Optional[User] = Relationship(back_populates="vpn_keys")


__all__ = [User.__name__, VpnKey.__name__]
