"""Flask extensions initialization."""
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from prometheus_flask_exporter import PrometheusMetrics

# Initialize extensions
db = SQLAlchemy()
migrate = Migrate()
cors = CORS()
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"],
    storage_uri="memory://",  # In-memory storage
)
metrics = PrometheusMetrics.for_app_factory()


def init_extensions(app):
    """Initialize Flask extensions."""
    # Initialize Oracle client if needed
    from app.utils.oracle_utils import init_oracle_client
    try:
        oracle_home = app.config.get("ORACLE_HOME")
        init_oracle_client(lib_dir=oracle_home)
        app.logger.info("Oracle client initialized")
    except Exception as e:
        app.logger.warning(f"Oracle client initialization: {e}")
    
    # Initialize SQLAlchemy with Oracle
    db.init_app(app)
    
    # Configure Alembic for Oracle
    migrate.init_app(app, db, render_as_batch=False)
    
    # CORS
    cors.init_app(app, resources={r"/api/*": {"origins": app.config["CORS_ORIGINS"]}})
    
    # Rate limiting (in-memory)
    limiter.init_app(app)
    
    # Metrics
    if app.config.get("ENABLE_METRICS"):
        metrics.init_app(app)
    
    # Log Oracle connection info
    with app.app_context():
        try:
            from app.utils.oracle_utils import get_oracle_version
            version = get_oracle_version(db.engine)
            app.logger.info(f"Connected to Oracle: {version}")
        except Exception as e:
            app.logger.warning(f"Could not retrieve Oracle version: {e}")