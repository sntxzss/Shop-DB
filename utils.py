from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from config import DATABASE_URL

engine = create_engine(DATABASE_URL, echo=False)

def get_session() -> Session:
    return Session(engine)

def execute_query(query: str):
    with get_session() as session:
        result = session.execute(query)
        return result.fetchall()
