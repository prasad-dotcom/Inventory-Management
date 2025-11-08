INVENTORY MANAGEMENT SYSTEM 

# Inventory Management System

A simple inventory management web application built with FastAPI, SQLAlchemy, and PostgreSQL/SQLite. It provides RESTful APIs for managing products (CRUD operations).

## Features

- Add, retrieve, update, and delete products
- Product attributes: ID, name, description, price, quantity
- CORS enabled for frontend integration (e.g., localhost:3000)
- Database initialization with sample data
- Supports both PostgreSQL and SQLite (configurable)
- SQLAlchemy is used as the ORM for the database models

## Usage

- **API Documentation:** Visit `http://localhost:8000/docs` for interactive Swagger UI.
- **Endpoints:**
  - `GET /`: Welcome message
  - `GET /products`: List all products
  - `GET /product/{id}`: Get product by ID
  - `POST /product`: Add a new product (JSON body)
  - `PUT /product/{id}`: Update product by ID
  - `DELETE /product/{id}`: Delete product by ID
  - Additional: `GET /learn/{first_name}/{last_name}` and `GET /learning/{name}/{age}` (examples)

## Project Structure

- `main.py`: FastAPI app and routes
- `models.py`: Pydantic models
- `database.py`: Database configuration
- `database_models.py`: SQLAlchemy models
- `.gitignore`: Ignored files (see below)
- `requirements.txt`: Dependencies


