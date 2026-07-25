from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Books API")


class Book(BaseModel):
    id: int
    title: str
    author: str
    published_year: int = Field(..., gt=0)


# In-memory storage for this assignment.
books: list[Book] = []


@app.get("/")
def read_root():
    return {"message": "Welcome to the Books API"}


@app.get("/books")
def get_books():
    # TODO: Return all books
    return books


@app.get("/books/{book_id}")
def get_book(book_id: int):
    # TODO: Find and return a book by ID
    raise HTTPException(status_code=404, detail="Book not found")


@app.post("/books", status_code=201)
def create_book(book: Book):
    # TODO: Add a new book and return it
    return book


@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    # TODO: Update the matching book
    raise HTTPException(status_code=404, detail="Book not found")


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    # TODO: Delete the matching book
    raise HTTPException(status_code=404, detail="Book not found")


# Run locally with:
# uvicorn starter-code:app --reload
