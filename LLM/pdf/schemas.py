from pydantic import BaseModel

class PDFResponse(BaseModel):
    id : int
    filename : str
    summary : str

    model_config = {
        "from_attributes" : True
    }