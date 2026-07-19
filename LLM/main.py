# we are making __init__ file in each folder so the main.py file will know that folder has python file
# and it will be easy for it to find python file

from fastapi import FastAPI
from databases import Base, engine 
from users.router import router as router_users# to access the routers defined in the users router.py file
from teachers.router import router as router_teachers
from courses.router import router as router_courses
from pdf.router import router as router_pdf
from pdf.models import PDFModel


app = FastAPI()


Base.metadata.create_all(bind= engine)

#home route
@app.get("/")
async def root():
    return {"message" : "Hello  LLM"}



app.include_router(router_users)#it has the different routes defined in the user router.py file\
app.include_router(router_teachers)
app.include_router(router_courses)
app.include_router(router_pdf)