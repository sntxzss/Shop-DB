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
