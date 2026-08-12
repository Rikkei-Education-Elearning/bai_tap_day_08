from sqlalchemy.orm import DeclarativeBase, mapped_column
from sqlalchemy import String, Integer,Numeric

class Base(DeclarativeBase):
    pass

class BookModel(Base):
    __tablename__ = "books"
    
    id    = mapped_column(Integer, primary_key=True, autoincrement=True)
    code  = mapped_column(String(50), unique=True, nullable=False)
    title = mapped_column(String(255), nullable=False)
    price = mapped_column(Numeric(10,2), nullable=False, default=0)
    pages = mapped_column(Integer, nullable=False, default=0)