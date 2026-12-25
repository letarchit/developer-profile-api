from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = (
    "postgresql+psycopg://architverma@localhost/developer_profile_api"
)

engine = create_engine(
    DATABASE_URL,
    echo = True
)

class Base(DeclarativeBase):
    pass

SessionLocal = sessionmaker(bind=engine)
