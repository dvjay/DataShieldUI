"""Logging configuration."""
import logging
import os
from logging.handlers import RotatingFileHandler


def setup_logging(app):
    """Setup application logging."""
    # Create logs directory
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    # Set log level
    log_level = getattr(logging, app.config["LOG_LEVEL"].upper(), logging.INFO)
    app.logger.setLevel(log_level)
    
    # File handler with rotation
    file_handler = RotatingFileHandler(
        app.config.get("LOG_FILE", "logs/app.log"),
        maxBytes=10485760,  # 10MB
        backupCount=10
    )
    file_handler.setLevel(log_level)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    
    # Formatter
    formatter = logging.Formatter(app.config["LOG_FORMAT"])
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Add handlers
    app.logger.addHandler(file_handler)
    app.logger.addHandler(console_handler)
    
    # Suppress werkzeug logs in production
    if not app.debug:
        logging.getLogger("werkzeug").setLevel(logging.ERROR)