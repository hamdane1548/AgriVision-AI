from backend.Settings import Settings
from sqlalchemy.ext.declarative import declarative_base

from sqlalchemy import create_engine , inspect
from loguru import logger as log
from backend.schemas.User import Base , User
from datetime import date
from sqlalchemy.orm import sessionmaker
from uuid import uuid4
class Postgres:
    _postgres = None
    _session_factory = None
    # etablish the connection to the postgres ( refactor the code )
    def log_function(func):
       def wrapper(*args,**kwargs):
          log.info(f"the public backend has been invoked {date}")
          return func(*args,**kwargs)
       return wrapper
    @classmethod
    def initialize(cls):

        if cls._session_factory is not None:
            return

        settings = Settings.load_env()

        log.info("Initializing PostgreSQL connection")

        cls._postgres = create_engine(
            settings.DATABASE_URL,
            pool_pre_ping=True
        )

        cls._session_factory = sessionmaker(
            bind=cls._postgres,
            expire_on_commit=False
        )

        # Verify connection
        with cls._postgres.connect() as connection:
            connection.exec_driver_sql("SELECT 1")

        log.info("PostgreSQL connected successfully")
    def __init__(self):
        self.initialize()
        self._session = self.__class__._session_factory()

    # verify table if exist 
    @classmethod
    def check_table(cls,table_name: str)->bool:
        try:
            cls.initialize()
            insp = inspect(cls._postgres)
            return insp.has_table(table_name)
        except Exception as expection:
            log.error(f"error when try to make the connection to postgre")
    #create table if not exist
    @classmethod
    def create_table(cls):
        try:
            cls.initialize()
            Base.metadata.create_all(cls._postgres)
        except Exception as exception:
            log.error(f"error when to try to create the table  because {exception}")
    def __enter__(self):
            return self._session
    def __exit__(self, exc_type, exc, tb):
            try:
             if exc_type is not None:
                self._session.rollback()
            finally:
             self._session.close()
            return False
    #insert the data into the data 
    @classmethod
    def insert_data(cls,path:str,user_name:str,email:str,phone:str):
        try:
          with cls() as session:
              new_usesr = User(id=uuid4(),first_last_name=user_name,email=email,phone=phone,path_s3=path)
              session.add(new_usesr)
              session.commit()
              return True
        except Exception as expection:
            log.error(f"error when we try to insert same data into the data base {expection}")
            raise

if __name__ == "__main__":

    Postgres.initialize()

    Postgres.create_table()

    test = Postgres.check_table("users")

    log.info(f"Table exists: {test}")

    Postgres.insert_data(
        path="postgre//oussa.sa",
        user_name="oussama",
        email="oussama@example.com",
        phone="0633869178"
    )
