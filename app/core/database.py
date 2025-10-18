from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import event
from sqlalchemy.pool import Pool

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)


# Oracle-specific connection event handlers
@event.listens_for(Pool, "connect")
def set_oracle_session_parameters(dbapi_conn, connection_record):
    """Set Oracle session parameters for better compatibility."""
    cursor = dbapi_conn.cursor()
    try:
        # Set date format for consistency
        cursor.execute("ALTER SESSION SET NLS_DATE_FORMAT = 'YYYY-MM-DD HH24:MI:SS'")
        cursor.execute("ALTER SESSION SET NLS_TIMESTAMP_FORMAT = 'YYYY-MM-DD HH24:MI:SS.FF'")
        cursor.execute("ALTER SESSION SET TIME_ZONE = 'UTC'")
    except Exception:
        pass
    finally:
        cursor.close()