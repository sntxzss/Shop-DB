from sqlalchemy import String, Integer, Boolean, ForeignKey, select
from sqlalchemy.orm import Mapped, mapped_column, relationship, Session
from db import Base, engine


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True)
    tasks: Mapped[list["Task"]] = relationship(back_populates="user")

    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}', email='{self.email}')>"


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    done: Mapped[bool] = mapped_column(default=False)
    priority: Mapped[int] = mapped_column(default=3)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped[User] = relationship(back_populates="tasks")

    def __repr__(self):
        return f"<Task(id={self.id}, title='{self.title}', done={self.done}, priority={self.priority})>"


def init_db():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)


def seed(session: Session):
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


def find_user_by_email(session: Session, email: str):
    stmt = select(User).where(User.email == email)
    return session.scalars(stmt).first()


def undone_tasks(session: Session):
    stmt = select(Task).where(Task.done == False).order_by(Task.priority)
    tasks = session.scalars(stmt).all()
    for task in tasks:
        print(f"{task.title} — {task.user.name}")


def print_user_tasks(session: Session, user_id: int):
    user = session.get(User, user_id)
    if user:
        for task in user.tasks:
            status = "[x]" if task.done else "[ ]"
            print(f"{status} {task.title}")
    else:
        print(f"User with id {user_id} not found")


if __name__ == "__main__":
    init_db()

    with Session(engine) as session:
        print("=== Seeding database ===")
        seed(session)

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
