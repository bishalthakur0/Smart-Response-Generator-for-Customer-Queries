import os
import sys
import logging
from dotenv import load_dotenv

# Add parent directory to path to import services
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.database_service import get_db_connection, get_user_context

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def test_database_connection():
    """
    Test the database connection and queries
    """
    try:
        # Test database connection
        logger.info("Testing database connection...")
        connection = get_db_connection()
        
        if connection:
            logger.info("Database connection successful.")
            connection.close()
        else:
            logger.error("Failed to connect to database.")
            return False
        
        # Test user context retrieval
        logger.info("Testing user context retrieval...")
        user_id = "cust_123"  # Sample user ID from sample data
        user_context = get_user_context(user_id)
        
        if user_context:
            logger.info(f"User context retrieved successfully: {user_context}")
        else:
            logger.warning(f"No user context found for user_id: {user_id}")
            logger.info("This is expected if the sample data has not been loaded yet.")
        
        return True
        
    except Exception as e:
        logger.error(f"Error testing database connection: {str(e)}")
        return False

if __name__ == "__main__":
    test_database_connection()