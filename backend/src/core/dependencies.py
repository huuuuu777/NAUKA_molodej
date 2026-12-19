from fastapi import Depends
from fastapi import HTTPException
from fastapi.security import OAuth2PasswordBearer

from jose import JWTError
from jose import jwt 

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.core.security import SECRET_KEY
from src.core.security import ALGORITHM

from src.database.database import get_db

from src.models.user import User


oauth2_schema = OAuth2PasswordBearer(
    tokenUrl='/auth/login'
)

async def get_current_user(
        token: str = Depends(oauth2_schema),
        db: Session = Depends(get_db),
):
    credentials_exception = HTTPException(
        status_code=401,
        detail='Не удалось проверить учетные данные',
    )

    


    try: 
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
        )

        user_id = payload.get('sub')

        if user_id is None:
            raise credentials_exception
        
    except JWTError:
        raise credentials_exception
    
    user = db.execute(
        select(User).where(
            User.id == int(user_id)
        )
    ).scalar_one_or_none()

    if user is None:
        raise credentials_exception

    if not user.is_active:
        raise HTTPException(
            status_code=403,
            detail='Пользователь деактивирован'
        )
    
    return user

def require_role(*role_names: str):
        async def role_checker(
                current_user: User = Depends(get_current_user)
        ):
            if current_user.role is None:
                raise HTTPException(
                    status_code=403,
                    detail='У пользователя нет роли'
                )
            if current_user.role.name not in role_names:
                raise HTTPException(
                    status_code=403,
                    detail='Недостаточно прав'
                )

            return current_user
        
        return role_checker
