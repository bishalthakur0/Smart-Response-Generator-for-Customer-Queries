import os
import sys
import logging
from dotenv import load_dotenv

# Add parent directory to path to import services
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.openai_service import generate_ai_response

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

def test_openai_integration():
    """
    Test the OpenAI integration by generating a response to a sample query
    """
    try:
        # Check if OpenAI API key is set
        if not os.environ.get("OPENAI_API_KEY"):
            logger.error("OPENAI_API_KEY environment variable is not set. Please set it in .env file.")
            return False
        
        # Sample user context
        user_context = {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "total_orders": 2,
            "latest_order": {
                "order_id": "ord_4567",
                "status": "processing",
                "estimated_delivery": "2023-08-03T16:20:00Z"
            }
        }
        
        # Sample query
        query = "What is the status of my order?"
        
        # Generate response
        logger.info(f"Generating response for query: {query}")
        response = generate_ai_response(query, user_context)
        
        # Log response
        logger.info(f"Generated response: {response}")
        
        return True
        
    except Exception as e:
        logger.error(f"Error testing OpenAI integration: {str(e)}")
        return False

if __name__ == "__main__":
    test_openai_integration()