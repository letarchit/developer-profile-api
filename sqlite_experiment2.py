from sqlalchemy import create_engine, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


# 1. setup connection
# here first we create connection pool then will define the database type t.e sqlite
# then developers db
# echo to printout what we doing

engine = create_engine(
    "sqlite:///developer.db",
    echo=True
)

# 2. setup the base class
# In sql alchemy all the model class must inherit from the common base class
# DeclarativeBase act as a catlog or registry. it keep track of all the table and column in
# the defined code

class Base(DeclarativeBase):
    pass

# 3. define the model (table schema)
# provide the table name and Mapped - python type hint that tells what type of these attribute are

class Developer(Base):
    __tablename__ = "developers"
    id: Mapped[int] = mapped_column(primary_key = True)
    name: Mapped[str] = mapped_column(String)
    language: Mapped[str] = mapped_column(String)

# 4. create a table inside in database
# Base.metadata hold the structural information for all the models interiting Base class
# if the developer table doesn't exist the it create developers table automatically
 
Base.metadata.create_all(engine)

# 5. create a session factor and Instance
# sessionmaker(bind=engine) create a custom factory class and bind to your database engine
# Session() - Spawn an active database workspace/transation

Session = sessionmaker(bind=engine)
session = Session()

# 6. create, Add and commit an object

developer = Developer(
    name="Raksha K",
    language = "Python"
)


# 7. session.commit() -  write changes to disk

session.add(developer)
session.commit()

stmt = select(Developer)
developers = session.scalars(stmt).all()
print("\n -- current data in developer table")

for dev in developers:
    print(f"ID: {dev.id} | Name: {dev.name} | Language: {dev.language}")


session.close()



