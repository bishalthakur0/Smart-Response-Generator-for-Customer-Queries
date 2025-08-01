import os
import json
import logging
import psycopg2
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("sample_data_load.log"),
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

def load_sample_data():
    """
    Load sample data from JSON file into PostgreSQL database
    """
    try:
        # Connect to PostgreSQL
        logger.info("Connecting to PostgreSQL database...")
        connection = psycopg2.connect(**DB_PARAMS)
        connection.autocommit = False
        cursor = connection.cursor()
        
        # Read sample data JSON file
        logger.info("Reading sample data file...")
        sample_data_path = os.path.join(os.path.dirname(__file__), 'sample_data.json')
        with open(sample_data_path, 'r') as data_file:
            sample_data = json.load(data_file)
        
        # Insert users
        logger.info("Inserting users...")
        for user in sample_data.get('users', []):
            cursor.execute("""
                INSERT INTO users (id, name, email, preferred_language, account_type, created_at)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING
            """, (
                user['id'],
                user['name'],
                user['email'],
                user['preferred_language'],
                user['account_type'],
                user['created_at']
            ))
        
        # Insert orders
        logger.info("Inserting orders...")
        for order in sample_data.get('orders', []):
            cursor.execute("""
                INSERT INTO orders (id, user_id, status, total_amount, created_at, estimated_delivery)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING
            """, (
                order['id'],
                order['user_id'],
                order['status'],
                order['total_amount'],
                order['created_at'],
                order['estimated_delivery']
            ))
        
        # Insert interactions
        logger.info("Inserting interactions...")
        for interaction in sample_data.get('interactions', []):
            cursor.execute("""
                INSERT INTO interactions (id, user_id, query, response, created_at)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING
            """, (
                interaction['id'],
                interaction['user_id'],
                interaction['query'],
                interaction['response'],
                interaction['created_at']
            ))
        
        # Commit transaction
        connection.commit()
        
        # Close connection
        cursor.close()
        connection.close()
        
        logger.info("Sample data loaded successfully.")
        return True
        
    except Exception as e:
        logger.error(f"Error loading sample data: {str(e)}")
        if connection:
            connection.rollback()
        return False

if __name__ == "__main__":
    load_sample_data()