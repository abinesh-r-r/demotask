from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Define the database URL. Here we use SQLite.
# The `connect_args` are necessary for SQLite in a multi-thread environment like FastAPI.
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:@localhost/demodb"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL)

# Create a SessionLocal class to get a database session for each request.
# The sessionmaker creates new session instances.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Declare a Base class that your database models will inherit from.
Base = declarative_base()

# Dependency to get the database session (to be used in `main.py` or routers)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
