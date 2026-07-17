# Import create_engine, which is used to create a connection to the database.
from sqlalchemy import create_engine

# Import sessionmaker, which creates Session objects.
# Import declarative_base, which is used as the parent class for all database models.
from sqlalchemy.orm import sessionmaker, declarative_base,Session


# -------------------------------------------------------------------
# DATABASE URL
# -------------------------------------------------------------------

# This tells SQLAlchemy which database to use.
#
# "sqlite"      -> Database type
# ":///"        -> SQLite connection format
# "./test1.db"  -> Create or use a file named test1.db
#                  in the current project directory.
SQLALCHEMY_DATABASE_URL = "sqlite:///./test1.db"


# -------------------------------------------------------------------
# DATABASE ENGINE
# -------------------------------------------------------------------

# Create the database engine.
#
# Think of the engine as the "bridge" between
# your FastAPI application and the SQLite database.
#
# Every database operation goes through this engine.
engine = create_engine(

    # Database location
    SQLALCHEMY_DATABASE_URL,

    # SQLite normally allows only one thread to use a connection.
    # FastAPI may use multiple threads, so we disable that restriction.
    connect_args={"check_same_thread": False}
)


# -------------------------------------------------------------------
# SESSION FACTORY
# -------------------------------------------------------------------

# sessionmaker() creates a "factory".
#
# The factory DOES NOT create a database session immediately.
#
# Instead, whenever we call:
#
#     SessionLocal()
#
# it creates a new Session object.
SessionLocal = sessionmaker(

    # Changes are NOT saved automatically.
    # We must call db.commit() ourselves.
    autocommit=False,

    # SQLAlchemy will not automatically send pending changes
    # before every query.
    autoflush=False,

    # Tell the session which engine (database connection)
    # it should use.
    bind=engine
)


# -------------------------------------------------------------------
# BASE CLASS
# -------------------------------------------------------------------

# Base is the parent class for every database model.
#
# Example:
#
# class ProductModel(Base):
#     ...
#
# SQLAlchemy uses Base to keep track of all tables.
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

