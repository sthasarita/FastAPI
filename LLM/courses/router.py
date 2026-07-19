from fastapi import APIRouter, Depends
from .schemas import CourseCreate
from .models import CourseModel
from databases import get_db #always base directory is the location where main.py is so we can easily import it
                              
from sqlalchemy.orm import Session

# now everytime we can use router instead of app which adds /users in the url after home route(/) in every url of users
router = APIRouter(
    prefix="/courses",
    tags = ["courses"],  # tags labels all the route related to users with bold letter users in the documentation
    responses={404:{"description" : "Not found"}}
)

@router.get("/dashboard")
async def read_course_dashboard():
    return {"username": "course"}


@router.get("/profile")
async def read_course_profile(db: Session = Depends(get_db)):
    courses = db.query(CourseModel).all()

    return {"username": "course", "all_courses": courses }

@router.post("/create")
async def create_courses(courses: CourseCreate, db : Session = Depends(get_db)):
    try:
        new_course = CourseModel(
            name = courses.name, 
            time = courses.time,
            chapters = courses.chapters
        )
        db.add(new_course)
        db.commit()
        db.refresh(new_course)
        return new_course
    except Exception as e:
        print(e)
        raise e