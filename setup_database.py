import os
import logging
from dotenv import load_dotenv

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

def setup_database():
    """
    Initialize the database and load sample data
    """
    try:
        # Import database modules
        from database.init_db import init_database
        from database.load_sample_data import load_sample_data
        
        # Initialize database schema
        logger.info("Initializing database schema...")
        if init_database():
            logger.info("Database schema initialized successfully.")
        else:
            logger.error("Failed to initialize database schema.")
            return False
        
        # Ask user if they want to load sample data
        load_data = input("Do you want to load sample data? (y/n): ").lower() == 'y'
        
        if load_data:
            # Load sample data
            logger.info("Loading sample data...")
            if load_sample_data():
                logger.info("Sample data loaded successfully.")
            else:
                logger.error("Failed to load sample data.")
                return False
        
        logger.info("Database setup completed successfully.")
        return True
        
    except Exception as e:
        logger.error(f"Error setting up database: {str(e)}")
        return False

if __name__ == "__main__":
    setup_database()