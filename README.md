# Product Inventory API

A RESTful Product Inventory Management API built using **Python, FastAPI, SQLAlchemy, and PostgreSQL**.

## Features

- Create, read, update and delete products.
- Search products by name.
- Filter products by category.
- Pagination and sorting.
- Product stock management.
- Increase and decrease stock quantities.
- Pydantic request and response validation.
- Centralized exception handling.
- Request logging and middleware.
- PostgreSQL database integration.
- Alembic database migrations.
- Automated testing using Pytest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM |
| Pydantic | Data validation |
| Alembic | Database migrations |
| Pytest | Automated testing |
| Uvicorn | ASGI server |

## Project Structure

```text
ProductInventoryAPI/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── logger.py
│   ├── middleware.py
│   ├── exceptions.py
│   ├── exception_handlers.py
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   └── services/
├── tests/
├── migrations/
├── .env
├── .gitignore
├── alembic.ini
├── pytest.ini
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ProductInventoryAPI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment (Windows)

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/product_inventory
```

Replace the username and password with your local PostgreSQL credentials.

### 6. Apply database migrations

```bash
alembic upgrade head
```

### 7. Start the application

```bash
uvicorn app.main:app --reload
```

## API Documentation

Once the application is running, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Running Tests

```bash
python -m pytest -v
```

Current test suite: **20 passing tests**.

## Database Migrations

Generate a migration:

```bash
alembic revision --autogenerate -m "migration description"
```

Apply migrations:

```bash
alembic upgrade head
```

## Author

Python Backend Development Project

## License

For learning and portfolio purposes.
