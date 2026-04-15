# Book Management API Exercise

Build a simple book management API using one of the three frameworks below. Implement the 3 endpoints from scratch.

## Choose Your Framework

This exercise can be completed using any of the following Python web frameworks:

1. **FastAPI** - Modern, fast web framework with automatic API documentation
2. **Django** - Full-featured web framework with ORM and admin interface
3. **Flask** - Lightweight web framework for simple applications

Each option implements the same API requirements but demonstrates different approaches to web development in Python.

## Your Challenge

You need to implement **3 endpoints** for a book management system:


### 1. POST `/books` - Create a new book
**Request:** POST http://localhost:8000/books
```json
{
  "title": "Brave New World",
  "author": "Aldous Huxley",
  "published_year": 1932,
  "available": true
}
```

### 2. GET `/books` - List all books
**Request:** GET http://localhost:8000/books

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "title": "1984",
    "author": "George Orwell",
    "published_year": 1949,
    "available": true
  }
]
```

**Response (201 Created):**
```json
{
  "id": 2,
  "title": "Brave New World",
  "author": "Aldous Huxley",
  "published_year": 1932,
  "available": true
}
```

### 3. GET `/books/{book_id}` - Get a specific book
**Request:** GET http://localhost:8000/books/1

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "1984",
  "author": "George Orwell",
  "published_year": 1949,
  "available": true
}
```

**Error Response (404 Not Found):**
```json
{
  "detail": "Book with id 1 not found"
}
```

## Framework Options

**Important:** Select only ONE framework option below. Follow the setup and implementation steps for that single framework. Do not mix implementations from different frameworks.

---

### Option 1: FastAPI

**Best for:** Modern API development with automatic documentation and validation.

#### Setup
```bash
python -m venv venv
# Windows
.\venv\Scripts\Activate.ps1
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

#### Implementation Requirements
1. Create Pydantic models for `Book` and `BookCreate`
2. Create a mock database (Python dictionary) to store books
3. Implement the 3 endpoints with proper HTTP status codes and error handling
4. Use FastAPI's dependency injection and response models

#### Running
```bash
python main.py
```
Visit http://localhost:8000/docs for interactive API documentation.

---

### Option 2: Django

**Best for:** Full-featured web applications with database ORM and admin interface.

#### Setup
```bash
python -m venv venv
# Windows
.\venv\Scripts\Activate.ps1
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt

django-admin startproject bookapi .
python manage.py startapp books
```

#### Implementation Requirements
1. Create a `Book` model in `books/models.py`
2. Create serializers in `books/serializers.py`
3. Implement API views in `books/views.py`
4. Configure URLs in `books/urls.py` and `bookapi/urls.py`
5. Run migrations: `python manage.py makemigrations && python manage.py migrate`

#### Running
```bash
python manage.py runserver
```
Visit http://localhost:8000/books/ for the API.

---

### Option 3: Flask

**Best for:** Simple web applications with minimal setup.

#### Setup
```bash
python -m venv venv
# Windows
.\venv\Scripts\Activate.ps1
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

#### Implementation Requirements
1. Create Pydantic models for `Book` and `BookCreate`
2. Create a mock database (Python dictionary) to store books
3. Implement the 3 endpoints using Flask routes
4. Handle JSON requests/responses manually
5. Use proper HTTP status codes and error handling

#### Running
```bash
python flask_main.py
```
No built-in API documentation - test with tools like Postman or curl.

## Getting Started

1. Choose one of the three framework options above
2. Follow the setup instructions for your chosen framework
3. Implement the required endpoints according to the specifications
4. Test your API using the provided endpoints

## Testing Your API

Use tools like:
- **FastAPI**: Built-in Swagger UI at `/docs`
- **Django**: DRF browsable API or tools like Postman
- **Flask**: Postman, curl, or HTTPie

Test the 3 endpoints:
1. GET /books (should return empty list initially)
2. POST /books with book data
3. GET /books/{id} to retrieve the created book
4. GET /books/{nonexistent_id} (should return 404)

## Common Requirements (All Frameworks)

- Use proper HTTP status codes (200, 201, 404)
- Return meaningful error messages
- Store data in a Python dictionary (mock database) - except Django which uses models
- Auto-increment book IDs when creating new books
- Handle JSON request/response formats

## Expected Time

This exercise should take 30-45 minutes depending on your experience with the chosen framework.

Good luck! 🚀

## Testing Your API

Use the interactive documentation at http://localhost:8000/docs to:
1. Test GET /books (should return empty list initially)
2. Create a book with POST /books
3. Retrieve the book with GET /books/{id}
4. Try getting a non-existent book (should return 404)

## Tips

- Start by defining the Pydantic model
- Then create mock database variables
- Implement endpoints one at a time
- Use the Swagger UI (/docs) to test as you build

## Expected Time

This exercise should take 30-45 minutes depending on your experience.

Good luck! 🚀
