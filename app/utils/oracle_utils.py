"""Oracle-specific utility functions."""
try:
    import cx_Oracle
except ImportError:
    try:
        import oracledb as cx_Oracle
    except ImportError:
        cx_Oracle = None


def init_oracle_client(lib_dir=None):
    """
    Initialize Oracle client (if using thick mode).
    
    Args:
        lib_dir: Path to Oracle Instant Client (optional)
    """
    if cx_Oracle is None:
        raise ImportError("Neither cx_Oracle nor oracledb is installed")
    
    try:
        # For cx_Oracle or oracledb in thick mode
        if hasattr(cx_Oracle, 'init_oracle_client'):
            if lib_dir:
                cx_Oracle.init_oracle_client(lib_dir=lib_dir)
            else:
                cx_Oracle.init_oracle_client()
    except Exception as e:
        # Already initialized or using thin mode
        pass


def get_oracle_version(engine):
    """Get Oracle database version."""
    with engine.connect() as conn:
        result = conn.execute("SELECT * FROM v$version WHERE banner LIKE 'Oracle%'")
        row = result.fetchone()
        return row[0] if row else "Unknown"


def create_sequence_trigger_sql(table_name, id_column="id"):
    """
    Generate SQL for Oracle sequence and trigger for auto-increment.
    Oracle doesn't have AUTO_INCREMENT like MySQL/PostgreSQL.
    
    Returns:
        tuple: (sequence_sql, trigger_sql)
    """
    sequence_name = f"{table_name}_seq"
    trigger_name = f"{table_name}_trigger"
    
    sequence_sql = f"""
CREATE SEQUENCE {sequence_name}
START WITH 1
INCREMENT BY 1
NOCACHE
NOCYCLE
"""
    
    trigger_sql = f"""
CREATE OR REPLACE TRIGGER {trigger_name}
BEFORE INSERT ON {table_name}
FOR EACH ROW
BEGIN
    IF :NEW.{id_column} IS NULL THEN
        SELECT {sequence_name}.NEXTVAL INTO :NEW.{id_column} FROM DUAL;
    END IF;
END;
"""
    
    return sequence_sql, trigger_sql


def test_oracle_connection(connection_string):
    """
    Test Oracle database connection.
    
    Args:
        connection_string: Oracle connection string
        
    Returns:
        tuple: (success: bool, message: str)
    """
    try:
        if cx_Oracle is None:
            return False, "Oracle driver not installed"
        
        # Parse connection string
        # Format: user/password@host:port/service
        import re
        match = re.match(r'(.+?)/(.+?)@(.+?):(\d+)/(.+)', connection_string)
        if not match:
            return False, "Invalid connection string format"
        
        user, password, host, port, service = match.groups()
        
        dsn = cx_Oracle.makedsn(host, int(port), service_name=service)
        conn = cx_Oracle.connect(user, password, dsn)
        version = conn.version
        conn.close()
        
        return True, f"Connected successfully to Oracle {version}"
    except Exception as e:
        return False, f"Connection failed: {str(e)}"