class APIException(Exception):
    """Base exception for API errors."""
    status_code = 500
    message = "Internal server error"
    
    def __init__(self, message: str = None, status_code: int = None):
        if message:
            self.message = message
        if status_code:
            self.status_code = status_code
        super().__init__(self.message)


class NotFoundException(APIException):
    status_code = 404
    message = "Resource not found"


class BadRequestException(APIException):
    status_code = 400
    message = "Bad request"


class UnauthorizedException(APIException):
    status_code = 401
    message = "Unauthorized"


class ForbiddenException(APIException):
    status_code = 403
    message = "Forbidden"


class ConflictException(APIException):
    status_code = 409
    message = "Resource already exists"

