from sqlalchemy import Column, Integer, String, Float
from databases import Base

class TeacherModel(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable= False)
    full_name  = Column(String, nullable=False)
    courses = Column(String, nullable=False)


class TeacherDetailsModel(Base):
    __tablename__ = "teachers_details"
    id = Column(Integer, primary_key = True, index = True)
    name = Column(String, nullable=False)
    description = Column(String, nullable = False)