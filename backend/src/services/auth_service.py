from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException

from src.models.role import Role
from src.models.user import User
from src.core.security import hash_password
from src.core.security import verify_password
from src.core.security import create_access_token

class AuthService:

    @staticmethod
    def register_user(
        db: Session,
        first_name: str,
        last_name: str,
        middle_name: str | None,
        email: str,
        password: str,
    ):
        
        existing_user = db.execute(
            select(User).where(
                User.email == email
            )
        ).scalar_one_or_none()
    

        if existing_user: 
            raise HTTPException(
                status_code=400,
                detail='Пользователь уже существует'
            )


        student_role = db.execute(
                    select(Role).where(
                        Role.name == 'student'
                    )
                ).scalar_one_or_none()

        if student_role is None:
            raise HTTPException(
                status_code=500,
                detail='Роль student не найдена'
            )

        user = User(
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            email=email,
            password_hash=hash_password(password),
            role_id=student_role.id,
        ) 
        

        db.add(user)

        db.commit()

        db.refresh(user)

        return user
    
    @staticmethod
    def login(
        db:Session,
        email: str,
        password: str,
    ):
        user = db.execute(
            select(User).where(
                User.email == email
            )
        ).scalar_one_or_none()

        if user is None:
            raise HTTPException(
                status_code=401,
                detail='Неверный email или пароль'
            )
        
        if not verify_password(
            plain_password=password,
            hashed_password = user.password_hash,
        ):
            raise HTTPException(
                status_code=401,
                detail='Неверный email или пароль'
            )

        token = create_access_token(
            user_id=user.id
        )

        

        return {
            'access_token': token,
            'token_type': 'bearer'
        }

        

    


        

