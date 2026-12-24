from enum import Enum
from sqlalchemy import Enum as SQLAlchemyEnum



USER_STATUS = SQLAlchemyEnum(
    "active",
    "inactive",
    name="user_status"
)

UNIT_SYSTEM = SQLAlchemyEnum(
    "metric",
    "imperial",
    name="unit_system"
)



class UserStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"


class UnitSystem(str, Enum):
    METRIC = "metric"
    IMPERIAL = "imperial"