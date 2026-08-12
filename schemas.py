from pydantic import BaseModel

class BookCreate(BaseModel):
    code : str
    title : str
    price : int
    pages : int