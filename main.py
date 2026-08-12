from fastapi import FastAPI, Depends
from schemas import BookCreate
from database import get_db
from sqlalchemy.orm import Session
from models import BookModel

app = FastAPI()

@app.post('/books')
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    new_book = BookModel(**book.model_dump())

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return {
        'message' : 'success',
        'data' : new_book
    }

@app.get('/books')
def get_all_books(db: Session = Depends(get_db)):
    books = db.query(BookModel).all()
    return {
        'message' : 'success',
        'data' : books
    }
