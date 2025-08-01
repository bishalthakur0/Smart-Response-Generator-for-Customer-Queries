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
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def check_environment():
    """
    Check if all required environment variables are set
    """
    required_vars = [
        "OPENAI_API_KEY",
        "API_KEY"
    ]
    
    missing_vars = [var for var in required_vars if not os.environ.get(var)]
    
    if missing_vars:
        logger.error(f"Missing required environment variables: {', '.join(missing_vars)}")
        logger.error("Please set these variables in .env file or environment.")
        return False
    
    return True

def main():
    """
    Main function to run the application
    """
    try:
        # Check environment variables
        if not check_environment():
            return False
        
        # Import app after environment check
        from app import app
        
        # Run the application
        port = int(os.environ.get("PORT", 5000))
        debug = os.environ.get("DEBUG", "False").lower() == "true"
        
        logger.info(f"Starting Smart Response Generator on port {port}")
        app.run(host='0.0.0.0', port=port, debug=debug)
        
        return True
        
    except Exception as e:
        logger.error(f"Error running application: {str(e)}")
        return False

if __name__ == "__main__":
    main()