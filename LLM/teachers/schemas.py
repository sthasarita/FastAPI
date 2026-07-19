from pydantic import BaseModel

class TeacherCreate(BaseModel):
    courses : str
    email : str
    password : str
    full_name : str
   
class TeacherDetails(BaseModel):
    name : str
    description : str