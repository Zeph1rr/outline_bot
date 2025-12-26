from enum import Enum


class VpnProvider(str, Enum):
    OUTLINE = "outline"


class VpnKeyStatus(str, Enum):
    ACTIVE = "active"
    EXPIRED = "expired"
    REVOKED = "revoked"
