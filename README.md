# Customers API

A simple REST API built with **FastAPI, SQLAlchemy, and MySQL** for managing and retrieving customer records. The API supports retrieving all customers and fetching individual customer records by their ID.

## Project Overview

This project demonstrates how to build a REST API using FastAPI and connect it to a MySQL database through SQLAlchemy. It uses Pydantic schemas to validate and serialize response data and provides appropriate HTTP status codes when requested customer records are not found.

## Technologies Used

- **Python** – Programming language
- **FastAPI** – Web framework for building the REST API
- **SQLAlchemy** – ORM for database operations
- **MySQL** – Relational database
- **PyMySQL** – MySQL database driver
- **Pydantic** – Data validation and serialization
- **Uvicorn** – ASGI server
- **python-dotenv** – Environment variable management

## Project Structure

```text
customers-api/
│
├── .gitignore
├── create_tables.py
├── database.py
├── main.py
├── models.py
├── requirements.txt
└── schemas.py
└── screenshots
```

## Features

- Retrieve all customer records.
- Retrieve an individual customer using their ID.
- Store customer information in a MySQL database.
- Use SQLAlchemy to interact with the database.
- Validate and serialize API responses using Pydantic.
- Return HTTP 404 when a customer does not exist.
- Interactive API documentation through Swagger UI.

## Database Configuration

Create a MySQL database:

```sql
CREATE DATABASE customers_db;
```

Create a `.env` file in the project root directory and configure your database connection:

```env
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=customers_db
```

Update the credentials to match your local MySQL configuration.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/biyiemmy/customers-api.git
cd customers-api
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

**macOS/Linux:**
```bash
source .venv/bin/activate
```

**Windows:**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the database tables

Run:

```bash
python create_tables.py
```

### 5. Start the API server

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/customers` | Retrieve all customers |
| GET | `/customers/{customer_id}` | Retrieve a customer by ID |

### 1. Get All Customers

**Request:**

```http
GET /customers
```

**Successful Response — 200 OK**

```json
[
  {
    "id": 1,
    "name": "John Smith",
    "email": "john.smith@example.com",
    "phone": "08012345678",
    "city": "Lagos"
  },
  {
    "id": 2,
    "name": "Sarah Johnson",
    "email": "sarah.j@example.com",
    "phone": "08023456789",
    "city": "Abuja"
  },
  {
    "id": 3,
    "name": "Michael Brown",
    "email": "michael.b@example.com",
    "phone": "08034567890",
    "city": "Ibadan"
  },
  {
    "id": 4,
    "name": "Grace Williams",
    "email": "grace.w@example.com",
    "phone": "08045678901",
    "city": "Port Harcourt"
  },
  {
    "id": 5,
    "name": "Pamilerin Wilson",
    "email": "david.w@example.com",
    "phone": "08056789012",
    "city": "Kano"
  }
]
```

### 2. Get Customer by ID

**Request:**

```http
GET /customers/1
```

**Successful Response — 200 OK**

```json
{
  "id": 1,
  "name": "John Smith",
  "email": "john.smith@example.com",
  "phone": "08012345678",
  "city": "Lagos"
}
```

**Error Response — 404 Not Found**

When the requested customer ID does not exist:

```json
{
  "detail": "Customer not found"
}
```

## API Documentation

FastAPI automatically generates interactive API documentation.

After starting the server, visit:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

You can use Swagger UI to execute and test the API endpoints directly from your browser.

## Testing

The API was tested using the interactive Swagger UI documentation.

The following test cases were verified:

| Test Case | Expected Result | Status |
|---|---|---|
| Retrieve all customers | 200 OK | Passed |
| Retrieve customer with ID `1` | 200 OK | Passed |
| Retrieve non-existent customer with ID `99` | 404 Not Found | Passed |

## Author

**Emmanuel Oluwatosin Adebiyi**