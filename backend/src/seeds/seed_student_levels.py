from sqlalchemy import select

from src.database.database import SessionLocal
from src.models.student_level import StudentLevel


LEVELS = [
    "beginner",
    "assistant",
    "researcher",
    "leader",
]


def seed_student_levels():

    db = SessionLocal()

    try:

        for level_name in LEVELS:

            existing_level = db.execute(
                select(StudentLevel).where(
                    StudentLevel.name == level_name
                )
            ).scalar_one_or_none()

            if not existing_level:

                db.add(
                    StudentLevel(
                        name=level_name
                    )
                )

        db.commit()

        print("Уровни успешно добавлены")

    finally:
        db.close()


if __name__ == "__main__":
    seed_student_levels()