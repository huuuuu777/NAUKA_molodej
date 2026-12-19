from sqlalchemy.orm import Session
from sqlalchemy import select

from src.models.role import Role
from src.database.database import SessionLocal


ROLES = [
    'student',
    'teacher',
    'researcher',
    'anonymous',
]

def seed_roles():
    db=SessionLocal()

    try:
        for role_name in ROLES:
            existing_role = db.execute(
                select(Role).where(
                    Role.name == role_name
                )
            ).scalar_one_or_none()

            if not existing_role:
                db.add(
                    Role(
                        name=role_name
                    )
                )
        db.commit()
        print('Роли успешно добавлены')

    finally:
        db.close()


if __name__ == '__main__':
    seed_roles()

