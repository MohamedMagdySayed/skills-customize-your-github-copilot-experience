# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn how to design and implement a REST API using FastAPI, including route creation, request validation, and basic in-memory data management.

## 📝 Tasks

### 🛠️ Create Your FastAPI App and Data Model

#### Description
Set up a FastAPI application and define a Pydantic model for a `Book` resource.

#### Requirements
Completed program should:

- Create a FastAPI app in `starter-code.py`.
- Define a `Book` model with fields: `id`, `title`, `author`, and `published_year`.
- Include a root route (`/`) that returns a welcome message in JSON.

### 🛠️ Build Core REST Endpoints

#### Description
Implement endpoints to create, read, update, and delete books.

#### Requirements
Completed program should:

- Implement `GET /books` to return all books.
- Implement `GET /books/{book_id}` to return one book by id.
- Implement `POST /books` to add a new book.
- Implement `PUT /books/{book_id}` to update an existing book.
- Implement `DELETE /books/{book_id}` to remove a book.

### 🛠️ Add Validation and Error Handling

#### Description
Improve API reliability by validating input and returning helpful errors when resources are missing.

#### Requirements
Completed program should:

- Validate that `published_year` is a realistic year (for example, greater than 0).
- Return `404` when a requested book does not exist.
- Return clear JSON error messages for invalid requests.
