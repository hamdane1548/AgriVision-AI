from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import  Column, Integer, String , Uuid
from sqlalchemy.orm import DeclarativeBase

from uuid import uuid4
class Base(DeclarativeBase):
    pass
class User(Base):
    __tablename__ = 'Users'
    id = Column(Uuid,primary_key=True)
    first_last_name = Column(String(250),nullable=False)
    email = Column(String(250),nullable=False)
    phone = Column(String(250),nullable=False)
    path_s3 = Column(String(250),nullable=False)

    def __repr__(self):
        return f"<Book(title='{self.title}', author='{self.author}', genre='{self.genre}')>"

    

