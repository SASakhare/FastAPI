from .database import Base
from sqlalchemy import Column,Integer,String,Boolean,TIMESTAMP,ForeignKey
from sqlalchemy.sql.expression import text
from sqlalchemy.orm import relationship


class Posts(Base):
    
    __tablename__='Posts'

    id = Column(Integer,primary_key=True,nullable=False)
    title=Column(String,nullable=False)
    content=Column(String,nullable=False)
    published=Column(Boolean,nullable=True,server_default="TRUE")
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text("now()"))

    owner_id=Column(Integer,ForeignKey('users.id',ondelete='CASCADE'),nullable=False)
    owner=relationship("User") #* is fetch the user base on the owner id .
    

class User(Base):

    __tablename__='users'

    id=Column(Integer,primary_key=True,nullable=False)
    email = Column(String,nullable=False,unique=True)
    password=Column(String,nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text("now()"))



class Vote(Base):

    __tablename__='votes'

    user_id=Column(Integer,ForeignKey('users.id',ondelete='CASCADE'),nullable=False,primary_key=True)
    post_id=Column(Integer,ForeignKey('Posts.id',ondelete='CASCADE'),nullable=False,primary_key=True)


















































