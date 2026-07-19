from fastapi import APIRouter, Depends
from .schemas import UserCreate
from .models import UserModel
from databases import get_db #always base directory is the location where main.py is so we can easily import it
                              
from sqlalchemy.orm import Session

# now everytime we can use router instead of app which adds /users in the url after home route(/) in every url of users
router = APIRouter(
    prefix="/users",
    tags = ["users"],  # tags labels all the route related to users with bold letter users in the documentation
    responses={404:{"description" : "Not found"}}
)

@router.get("/dashboard")
async def read_user_dashboard():
    return {"username": "user", "access": "full" }


@router.get("/profile")
async def read_user_profile(db: Session = Depends(get_db)):
    users = db.query(UserModel).all()

    return {"username": "user", "all_users": users }

@router.post("/create")
async def create_user(users: UserCreate, db : Session = Depends(get_db)):
    new_user = UserModel(
        email = users.email, 
        password = users.password,
        full_name = users.full_name
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
