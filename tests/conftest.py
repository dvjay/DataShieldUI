import pytest
from app import create_app
from app.core.database import db
from app.core.config import settings


@pytest.fixture
def app():
    """Create and configure a test app instance."""
    settings.TESTING = True
    # Use Oracle in-memory or test database
    settings.ORACLE_USER = "test_user"
    settings.ORACLE_PASSWORD = "test_password"
    settings.ORACLE_SERVICE_NAME = "TESTDB"
    
    app = create_app()
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Create a test client."""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Create a test CLI runner."""
    return app.test_cli_runner()
