from sqlalchemy import Column, Integer, String, Text
from databases import Base

class PDFModel(Base):
    __tablename__ = "pdfs"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    extracted_text = Column(Text, nullable=False)
    summary = Column(Text, nullable= False)


