from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.book_schema import BookCreateSchema, BookUpdateSchema, BookResponseSchema
from services import book_service
from typing import List

router = APIRouter(prefix="/api/v1/books", tags=["Book Controller"])

@router.get("/search", response_model=List[BookResponseSchema])
def search_books(query: str, db: Session = Depends(get_db)):
    return book_service.search_books(db, query)

@router.get("/borrow-warning", response_model=List[BookResponseSchema])
def borrow_warning(threshold: int = 5, db: Session = Depends(get_db)):
    return book_service.get_borrow_warning_books(db, threshold)

@router.get("/top-borrowed", response_model=List[BookResponseSchema])
def top_borrowed(limit: int = 5, db: Session = Depends(get_db)):
    return book_service.get_top_borrowed_books(db, limit)

@router.get("", response_model=List[BookResponseSchema])
def get_books(db: Session = Depends(get_db)):
    return book_service.get_all_books(db)

@router.get("/{book_id}", response_model=BookResponseSchema)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = book_service.get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.post("", response_model=BookResponseSchema, status_code=status.HTTP_201_CREATED)
def create_book(book_data: BookCreateSchema, db: Session = Depends(get_db)):
    return book_service.create_book(db, book_data)

@router.put("/{book_id}", response_model=BookResponseSchema)
def update_book(book_id: int, book_data: BookUpdateSchema, db: Session = Depends(get_db)):
    book = book_service.update_book(db, book_id, book_data)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.delete("/{book_id}", response_model=BookResponseSchema)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = book_service.delete_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book
