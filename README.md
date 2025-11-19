# ComfyUI Backend System

This project implements an automated "Prompt → Image" generation pipeline using FastAPI, PostgreSQL, SQLAlchemy, Pydantic, Alembic, and Docker, with ComfyUI as the image backend.

## Features

- **FastAPI**: A modern web framework for building APIs with Python 3.6+ based on standard Python type hints.
- **PostgreSQL**: A powerful, open-source object-relational database system.
- **SQLAlchemy**: The Python SQL toolkit and Object-Relational Mapping (ORM) system.
- **Pydantic**: Data validation and settings management using Python type annotations.
- **Alembic**: A lightweight database migration tool for use with SQLAlchemy.
- **Docker**: Containerization platform to easily deploy the application.

## Project Structure

```
comfyui-backend-system
├── src
│   ├── main.py                # Entry point of the FastAPI application
│   ├── config.py              # Configuration settings
│   ├── database.py            # Database connection and session management
│   ├── models                  # SQLAlchemy models
│   ├── schemas                 # Pydantic schemas for validation
│   ├── api                     # API endpoints
│   ├── services                # Business logic and services
│   ├── workers                 # Background workers for processing
│   └── utils                   # Utility functions and error handling
├── alembic                     # Alembic migration scripts
├── tests                       # Unit tests for the application
├── docker                      # Docker configuration files
├── alembic.ini                # Alembic configuration file
├── requirements.txt            # Project dependencies
├── .env.example                # Example environment configuration
├── .gitignore                  # Git ignore file
└── README.md                   # Project documentation
```

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd comfyui-backend-system
   ```

2. **Create a virtual environment**:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

4. **Set up the database**:
   - Create a PostgreSQL database and update the connection details in the `.env` file.

5. **Run migrations**:
   ```
   alembic upgrade head
   ```

6. **Start the application**:
   ```
   uvicorn src.main:app --reload
   ```

7. **Access the API**:
   - Open your browser and navigate to `http://localhost:8000/docs` to view the API documentation.

## Usage

- Send a POST request to `/api/v1/generations` with the prompt to generate an image.
- Check job status by sending a GET request to `/api/v1/jobs/{job_id}`.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.