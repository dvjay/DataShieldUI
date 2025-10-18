from flask import jsonify, request
from werkzeug.exceptions import HTTPException
from app.core.exceptions import APIException
import logging

logger = logging.getLogger(__name__)


def register_error_handlers(app):
    """Register error handlers for the application."""
    
    @app.errorhandler(APIException)
    def handle_api_exception(error):
        """Handle custom API exceptions."""
        response = {
            "error": error.message,
            "status_code": error.status_code
        }
        return jsonify(response), error.status_code
    
    @app.errorhandler(HTTPException)
    def handle_http_exception(error):
        """Handle HTTP exceptions."""
        response = {
            "error": error.description,
            "status_code": error.code
        }
        return jsonify(response), error.code
    
    @app.errorhandler(Exception)
    def handle_generic_exception(error):
        """Handle unhandled exceptions."""
        logger.error(f"Unhandled exception: {str(error)}", exc_info=True)
        response = {
            "error": "Internal server error",
            "status_code": 500
        }
        return jsonify(response), 500


def register_middleware(app):
    """Register middleware for the application."""
    
    @app.before_request
    def log_request():
        """Log incoming requests."""
        logger.info(f"{request.method} {request.path} - IP: {request.remote_addr}")
    
    @app.after_request
    def add_security_headers(response):
        """Add security headers to all responses."""
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        return response
