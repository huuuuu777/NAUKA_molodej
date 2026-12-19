from sqlalchemy import select

from src.database.database import SessionLocal
from src. models.university import University


UNIVERSITIES = [
    'ГомГМУ',
    'БГУ',
    'БНТУ',
    'ГГТУ',
]

def seed_universities():
    db = SessionLocal()

    try:
        for uni_name in UNIVERSITIES:
            existing_uni = db.execute(
                select(University).where(
                    University.name == uni_name
                )
            ).scalar_one_or_none()

            if not existing_uni:
                db.add(
                    University(
                        name=uni_name
                    )
                )


        db.commit()
        print('Вузы успешно добавлены')

    finally:
        db.close()

if __name__ == '__main__':
    seed_universities()


