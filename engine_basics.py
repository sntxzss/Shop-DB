from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/orm_lab"

engine = create_engine(DATABASE_URL, echo=False)


def check():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT current_database()"))
        db_name = result.scalar()
        print(f"Current database: {db_name}")


def create_table(session: Session):
    session.execute(text("""
        CREATE TABLE IF NOT EXISTS students (
            id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            name text NOT NULL,
            city text NOT NULL,
            score integer NOT NULL
        )
    """))
    session.commit()
    print("Table 'students' created")


def seed(session: Session, students: list):
    session.execute(text("DELETE FROM students"))

    for student in students:
        session.execute(
            text("""
                INSERT INTO students (name, city, score)
                VALUES (:name, :city, :score)
            """),
            {
                "name": student["name"],
                "city": student["city"],
                "score": student["score"]
            }
        )
    session.commit()
    print(f"Inserted {len(students)} students")


def top_students(session: Session, min_score: int):
    result = session.execute(
        text("""
            SELECT id, name, city, score
            FROM students
            WHERE score >= :min_score
            ORDER BY score DESC
        """),
        {"min_score": min_score}
    ).all()
    return result


def count_by_city(session: Session):
    result = session.execute(
        text("""
            SELECT city, count(*) as count
            FROM students
            GROUP BY city
            ORDER BY city
        """)
    ).all()
    return result


if __name__ == "__main__":
    with Session(engine) as session:
        check()

        create_table(session)

        students_data = [
            {"name": "Іван", "city": "Київ", "score": 85},
            {"name": "Марія", "city": "Київ", "score": 92},
            {"name": "Петро", "city": "Львів", "score": 78},
            {"name": "Анна", "city": "Одеса", "score": 88},
            {"name": "Юрій", "city": "Львів", "score": 95},
        ]

        seed(session, students_data)

        print("\n--- Студенти з балом від 80 ---")
        top = top_students(session, 80)
        for student in top:
            print(f"  {student.name} ({student.city}): {student.score}")

        print("\n--- Кількість студентів по містам ---")
        by_city = count_by_city(session)
        for city, count in by_city:
            print(f"  {city}: {count}")

        print(f"\nВсього студентів: {len(students_data)}")
