from fastapi import HTTPException
from starlette.status import HTTP_400_BAD_REQUEST, HTTP_404_NOT_FOUND, HTTP_500_INTERNAL_SERVER_ERROR

def handle_http_exception(exc: HTTPException):
    return {
        "detail": exc.detail,
        "status_code": exc.status_code
    }

def handle_generic_exception(exc: Exception):
    return {
        "detail": "An unexpected error occurred.",
        "status_code": HTTP_500_INTERNAL_SERVER_ERROR
    }

def handle_validation_error(exc):
    return {
        "detail": exc.errors(),
        "status_code": HTTP_400_BAD_REQUEST
    }

def handle_not_found_error():
    return {
        "detail": "Resource not found.",
        "status_code": HTTP_404_NOT_FOUND
    }