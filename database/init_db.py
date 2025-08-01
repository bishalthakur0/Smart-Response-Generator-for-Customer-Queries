import os
import logging
import psycopg2
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("db_init.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Database connection parameters
DB_PARAMS = {
    "host": os.environ.get("POSTGRES_HOST", "localhost"),
    "database": os.environ.get("POSTGRES_DB", "postgres"),
    "user": os.environ.get("POSTGRES_USER", "postgres"),
    "password": os.environ.get("POSTGRES_PASSWORD", "postgres"),
    "port": os.environ.get("POSTGRES_PORT", "5432")
}

def init_database():
    """
    Initialize the database with the schema
    """
    try:
        # Connect to PostgreSQL
        logger.info("Connecting to PostgreSQL database...")
        connection = psycopg2.connect(**DB_PARAMS)
        connection.autocommit = True
        cursor = connection.cursor()
        
        # Read schema SQL file
        logger.info("Reading schema file...")
        schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
        with open(schema_path, 'r') as schema_file:
            schema_sql = schema_file.read()
        
        # Execute schema SQL
        logger.info("Executing schema SQL...")
        cursor.execute(schema_sql)
        
        # Close connection
        cursor.close()
        connection.close()
        
        logger.info("Database initialization completed successfully.")
        return True
        
    except Exception as e:
        logger.error(f"Error initializing database: {str(e)}")
        return False

if __name__ == "__main__":
    init_database()