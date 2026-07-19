from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from databases import get_db 
from .services import save_pdf, extract_text, generate_summary, save_pdf_data
from .models import PDFModel
from .schemas import PDFResponse

router = APIRouter(
    prefix="/pdf",
    tags=["PDF"]
)

@router.post("/upload",response_model = PDFResponse)
async def upload_pdf(
    file: UploadFile = File(),
    db: Session = Depends(get_db)
):
    file_path = save_pdf(file)
    text = extract_text(file_path)
    summary = generate_summary(text)
    pdf = save_pdf_data(
        db = db,
        filename = file.filename,
        extracted_text=text,
        summary=summary
    )
    return pdf

@router.get("/{pdf_id}",response_model=PDFResponse)
def get_pdf(pdf_id : int, db:Session = Depends(get_db)):
    pdf = db.query(PDFModel).filter(PDFModel.id == pdf_id).first()
    if pdf is None:
        return {"message" : "PDF not found"}
    return pdf


# @router.get("/all", response_model=list[PDFResponse])
# def get_all_pdfs(db: Session = Depends(get_db)):
#     return db.query(PDFModel).all()

