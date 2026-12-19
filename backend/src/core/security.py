import bcrypt
from datetime import datetime
from datetime import UTC
from datetime import timedelta
from jose import jwt

from src.core.config import settings

SECRET_KEY = settings.SECRET_KEY.get_secret_value()
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def hash_password(password: str) -> str:
    password_bytes = password.encode('utf-8')

    salt = bcrypt.gensalt()

    hashed = bcrypt.hashpw(
        password_bytes,
        salt
    )
    return hashed.decode('utf-8')

def verify_password(
        plain_password: str,
        hashed_password: str
) -> bool:
    
    return bcrypt.checkpw(
        plain_password.encode('utf-8'),
        hashed_password.encode('utf-8')
    )

def create_access_token(
        user_id: int
) -> str:
    
    expire = (
        datetime.now(UTC) 
        + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    payload = {
        'sub': str(user_id),
        'exp': expire,
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm= ALGORITHM,
    )
    return token
        
    