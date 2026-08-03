from sqlalchemy import create_engine, String, select
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column


#1. setup engine
engine = create_engine(
    "sqlite:///developer.db",
    echo=True
)
# 2. setup base
class Base(DeclarativeBase):
    pass

# 3. define model (clean class login without execution logic)
class Developer(Base):
    __tablename__ = "developers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String)
    language: Mapped[str] = mapped_column(String)

# 4. CREATE TABLE FIRST, The database table should exist before we enter the data
Base.metadata.create_all(engine)

# 5. create session factor and Instance
Session = sessionmaker(bind=engine)
session = Session()

# 6. initial object and Add , commit
developer = Developer(
    name="archit",
    language="python"
)

session.add(developer)
session.commit()

# print the table

stmt = select(Developer)
developers = session.scalars(stmt).all()

print("\n -- current data in developer table")
for dev in developers:
    print(f"ID: {dev.id} | Name: {dev.name} | language: {dev.language}")


# 6. session close

session.close()
