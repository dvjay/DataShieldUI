"""Application middleware."""
import time
import uuid
from flask import Flask, g, request


def setup_middleware(app: Flask) -> None:
    """Setup application middleware."""
    
    @app.before_request
    def before_request():
        """Execute before each request."""
        g.request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        g.start_time = time.time()
        
        app.logger.info(
            f"Request started: {request.method} {request.path}",
            extra={
                "request_id": g.request_id,
                "method": request.method,
                "path": request.path,
                "ip": request.remote_addr,
            }
        )
    
    @app.after_request
    def after_request(response):
        """Execute after each request."""
        # Add security headers
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        response.headers["X-Request-ID"] = g.get("request_id", "")
        
        # Remove server header
        response.headers.pop("Server", None)
        
        # Log request completion
        duration = time.time() - g.get("start_time", time.time())
        app.logger.info(
            f"Request completed: {response.status_code}",
            extra={
                "request_id": g.get("request_id"),
                "status": response.status_code,
                "duration": f"{duration:.3f}s",
            }
        )
        
        return response
    
    @app.teardown_appcontext
    def teardown(error=None):
        """Cleanup after request."""
        if error:
            app.logger.error(f"Request teardown error: {error}")