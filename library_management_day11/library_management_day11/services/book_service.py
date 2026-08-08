from sqlalchemy.orm import Session
from models.book_model import BookModel
from schemas.book_schema import BookCreateSchema, BookUpdateSchema

def get_all_books(db: Session):
    return db.query(BookModel).all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(BookModel).filter(BookModel.id == book_id).first()

def create_book(db: Session, book_data: BookCreateSchema):
    new_book = BookModel(
        title=book_data.title,
        author=book_data.author,
        category=book_data.category,
        price=book_data.price,
        borrow_count=book_data.borrow_count,
        available_quantity=book_data.available_quantity
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def update_book(db: Session, book_id: int, book_data: BookUpdateSchema):
    book = get_book_by_id(db, book_id)
    if not book:
        return None

    update_data = book_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(book, key, value)

    db.commit()
    db.refresh(book)
    return book

def delete_book(db: Session, book_id: int):
    book = get_book_by_id(db, book_id)
    if not book:
        return None

    db.delete(book)
    db.commit()
    return book

def search_books(db: Session, query: str):
    keyword = f"%{query}%"
    return db.query(BookModel).filter(
        (BookModel.title.ilike(keyword)) |
        (BookModel.author.ilike(keyword)) |
        (BookModel.category.ilike(keyword))
    ).all()

def get_borrow_warning_books(db: Session, threshold: int = 5):
    return db.query(BookModel).filter(BookModel.available_quantity <= threshold).all()

def get_top_borrowed_books(db: Session, limit: int = 5):
    return db.query(BookModel).order_by(BookModel.borrow_count.desc()).limit(limit).all()
