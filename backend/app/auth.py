import hashlib
from jose import jwt, JWTError

SECRET_KEY = "portfolio_secret_key"
ALGORITHM = "HS256"


def hash_password(password: str):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()


def verify_password(
    plain_password: str,
    hashed_password: str
):
    return (
        hashlib.sha256(
            plain_password.encode()
        ).hexdigest()
        == hashed_password
    )


def create_access_token(data: dict):
    return jwt.encode(
        data,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


def verify_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except JWTError:
        return None