from fastapi import FastAPI, status
from fastapi.exceptions import HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Think Python",
        "author": "Allen B. Downey",
        "publish_date": "2015-12-02",
        "page_count": 256,
        "language": "English",
    },
    {
        "id": 2,
        "title": "Automate the Boring Stuff with Python",
        "author": "Al Sweigart",
        "publish_date": "2015-04-14",
        "page_count": 504,
        "language": "English",
    },
    {
        "id": 3,
        "title": "Fluent Python",
        "author": "Luciano Ramalho",
        "publish_date": "2015-08-20",
        "page_count": 792,
        "language": "English", 
    },
    {
        "id": 4,
        "title": "Python Crash Course",
        "author": "Eric Matthes",
        "publish_date": "2015-11-01",
        "page_count": 560,
        "language": "English",
    },
    {
        "id": 5,
        "title": "Learning Python",
        "author": "Mark Lutz",
        "publish_date": "2013-06-12",
        "page_count": 1648,
        "language": "English",
    },
    {
        "id": 6,
        "title": "Python for Data Analysis",
        "author": "Wes McKinney",
        "publish_date": "2012-10-29",
        "page_count": 466,
        "language": "English",
    },
    {
        "id": 7,
        "title": "Effective Python",
        "author": "Brett Slatkin",
        "publish_date": "2015-03-01",
        "page_count": 256,
        "language": "English",
    },
]


class Book(BaseModel):
    id: int
    title: str
    author: str
    publish_date: str
    page_count: int
    language: str

class BookUpdateModel(BaseModel):
    title: str
    author: str
    page_count: int
    language: str


@app.get("/books", response_model=List[Book])
async def get_all_books():
    return books


@app.post("/books", status_code=status.HTTP_201_CREATED)
async def create_a_book(book_data: Book) -> dict:
    new_book = book_data.model_dump()
    ## model_dump() is used to convert the Pydantic model instance into a dictionary.
    ##This allows us to easily manipulate the data and add it to our list of books.
    books.append(new_book)
    return new_book


@app.get("/books/{book_id}")
async def get_a_book(book_id: int) -> dict:
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException( 
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found ",
        )


@app.patch("/books/{book_id}")
async def update_book(book_id: int, book_update_data: BookUpdateModel) -> dict:

    for book in books:
        if book["id"] == book_id:
            book["title"] = book_update_data.title
            book["author"] = book_update_data.author
            book["page_count"] = book_update_data.page_count
            book["language"] = book_update_data.language
            return book 
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found ")


@app.delete("/books/{book_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail="Book not found "
    )
