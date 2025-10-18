import logging
from flask import Flask
from flask_cors import CORS
from flask_migrate import Migrate
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

from app.core.config import settings
from app.core.database import db
from app.api.middleware import register_error_handlers, register_middleware
from app.api.routes.health import health_bp
from app.api.routes.users import users_bp


def create_app() -> Flask:
    """Application factory pattern."""
    app = Flask(__name__)
    
    # Configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = settings.DATABASE_URL
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = settings.SQLALCHEMY_TRACK_MODIFICATIONS
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] = settings.SQLALCHEMY_ENGINE_OPTIONS
    app.config['SECRET_KEY'] = settings.SECRET_KEY
    app.config['DEBUG'] = settings.DEBUG
    
    # Logging
    logging.basicConfig(
        level=logging.INFO if not settings.DEBUG else logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Initialize extensions
    db.init_app(app)
    Migrate(app, db)
    CORS(app, origins=settings.CORS_ORIGINS)
    
    # Rate limiting
    Limiter(
        get_remote_address,
        app=app,
        default_limits=[settings.RATELIMIT_DEFAULT],
        storage_uri=settings.RATELIMIT_STORAGE_URI
    )
    
    # Register middleware and error handlers
    register_middleware(app)
    register_error_handlers(app)
    
    # Register blueprints
    app.register_blueprint(health_bp)
    app.register_blueprint(users_bp)
    
    return app

