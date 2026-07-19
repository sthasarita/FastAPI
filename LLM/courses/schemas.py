from pydantic import BaseModel

class CourseCreate(BaseModel):
    name : str
    time : int
    chapters : int
    model_config = {"from_attributes": True}


