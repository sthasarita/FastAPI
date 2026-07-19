from fastapi import APIRouter, Depends
from .schemas import TeacherCreate, TeacherDetails
from .models import TeacherModel,TeacherDetailsModel
from databases import get_db #always base directory is the location where main.py is so we can easily import it
                              
from sqlalchemy.orm import Session

# now everytime we can use router instead of app which adds /users in the url after home route(/) in every url of users
router = APIRouter(
    prefix="/teachers",
    tags = ["teachers"],  # tags labels all the route related to users with bold letter users in the documentation
    responses={404:{"description" : "Not found"}}
)

@router.get("/dashboard")
async def read_user_dashboard():
    return {"username": "user", "access": "full" }


@router.get("/profile")
async def read_user_profile(db: Session = Depends(get_db)):
    teachers = db.query(TeacherModel).all()

    return {"username": "user", "all_users": teachers }

@router.post("/create")
async def create_user(users: TeacherCreate, db : Session = Depends(get_db)):
    new_user = TeacherModel(
        email = users.email, 
        password = users.password,
        full_name = users.full_name,
        courses = users.courses
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.get("/details")
def read_teacher_details(db: Session = Depends(get_db)):
    descriptions = db.query(TeacherDetailsModel).all()
    print(type(descriptions))
    result = []
    
    for teacher in descriptions:
        result.append({
            "proper_name" : teacher.name.title(),
            "swapcase_name" : teacher.name.swapcase(),
            "swapcase_desc" : teacher.description.swapcase(),
            "name_uppercase" : teacher.name.upper(),
            "description_uppercase" : teacher.description.upper(),
            "name_lowercase" : teacher.name.lower(),
            "description_lowercase" : teacher.description.lower()
        })
        
    return result   




@router.post("/create_teachersDescriptions")
def read_teacher_details(desc: TeacherDetails, db: Session = Depends(get_db)):
    new_desc = TeacherDetailsModel(
        name = desc.name,
        description = desc.description
    )
    db.add(new_desc)
    db.commit()
    db.refresh(new_desc)
    return new_desc