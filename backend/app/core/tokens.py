import uuid
import jwt
from datetime import datetime, timedelta, timezone
from app.core.config import settings
from jwt.exceptions import InvalidTokenError


# Create the access token for authentication(Called when the user creates account or refresh token expires):
def create_access_token(user_id: uuid.UUID) -> str:
    now = datetime.now(timezone.utc)
    expires_at = now + timedelta(minutes=settings.access_token_expire_minutes)

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": expires_at,
        "token_type": "access"
    }

    token = jwt.encode(
        payload,
        settings.jwt_secret_key.get_secret_value(),
        algorithm=settings.jwt_algorithm   
    )

    return token


# Verify the access token(Called when the user tries to log in)
def verify_access_token(token: str) -> uuid.UUID:
    payload = jwt.decode(
        token,
        settings.jwt_secret_key.get_secret_value(),
        algorithms=[settings.jwt_algorithm],
        options={
            "require": ["sub", "iat", "exp", "token_type"]
        }
    )
    if payload.get("token_type") != "access":
        raise InvalidTokenError("Invalid token type")

    try:
        # user_id = uuid.UUID(payload["sub"])
        user_id = uuid.UUID(payload.get("sub"))
    except (ValueError, TypeError, AttributeError) as exc:
        raise InvalidTokenError("Invalid User ID") from exc

    return user_id


