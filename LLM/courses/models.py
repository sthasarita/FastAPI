from sqlalchemy import Column, Integer, String, Float
from databases import Base

class CourseModel(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name  = Column(String, nullable=False)
    time = Column(Integer, index=True, nullable=False)
    chapters = Column(Integer, nullable= False)
    


