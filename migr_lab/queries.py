"""Query functions for User and Task models using migrated schema"""

from sqlalchemy import select
from sqlalchemy.orm import Session
from db import engine
from models import User, Task


def find_user_by_email(session: Session, email: str):
    """Find user by email using migrations schema"""
    stmt = select(User).where(User.email == email)
    return session.scalars(stmt).first()


def undone_tasks(session: Session):
    """Get all incomplete tasks sorted by priority"""
    stmt = select(Task).where(Task.done == False).order_by(Task.priority)
    tasks = session.scalars(stmt).all()
    for task in tasks:
        print(f"{task.title} — {task.user.name}")


def print_user_tasks(session: Session, user_id: int):
    """Print user's tasks with status marks"""
    user = session.get(User, user_id)
    if user:
        for task in user.tasks:
            status = "[x]" if task.done else "[ ]"
            print(f"{status} {task.title}")
    else:
        print(f"User with id {user_id} not found")


def seed_data(session: Session):
    """Seed test data - only if tables are empty"""
    if session.query(User).count() == 0:
        user1 = User(name="Alice", email="alice@example.com")
        user2 = User(name="Bob", email="bob@example.com")

        user1.tasks.append(Task(title="Buy groceries", done=True, priority=1))
        user1.tasks.append(Task(title="Finish project", done=False, priority=2))
        user1.tasks.append(Task(title="Call mom", done=True, priority=3))

        user2.tasks.append(Task(title="Fix bug", done=False, priority=1))
        user2.tasks.append(Task(title="Write tests", done=False, priority=2))
        user2.tasks.append(Task(title="Review PR", done=True, priority=1))

        session.add(user1)
        session.add(user2)
        session.commit()
        print("✓ Database seeded with test data")
    else:
        print("✓ Database already has data")


if __name__ == "__main__":
    with Session(engine) as session:
        print("=== Seeding database ===")
        seed_data(session)

        print("\n=== Finding user by email ===")
        user = find_user_by_email(session, "alice@example.com")
        print(f"Found: {user}")

        not_found = find_user_by_email(session, "nonexistent@example.com")
        print(f"Not found: {not_found}")

        print("\n=== Undone tasks (sorted by priority) ===")
        undone_tasks(session)

        print("\n=== User 1 tasks ===")
        print_user_tasks(session, 1)

        print("\n=== User 2 tasks ===")
        print_user_tasks(session, 2)
