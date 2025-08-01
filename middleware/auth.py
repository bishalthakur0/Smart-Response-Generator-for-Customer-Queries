import os
import logging
from functools import wraps
from flask import request, jsonify
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logger = logging.getLogger(__name__)

# Get API key from environment
API_KEY = os.environ.get("API_KEY")

def require_api_key(f):
    """
    Decorator to require API key authentication for routes
    
    Args:
        f: The function to decorate
        
    Returns:
        function: The decorated function that checks for a valid API key
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check if API key is provided in header
        provided_key = request.headers.get('X-API-Key')
        
        # If no key provided, check query parameters
        if not provided_key:
            provided_key = request.args.get('api_key')
            
        # Validate API key
        if not provided_key or provided_key != API_KEY:
            logger.warning(f"Unauthorized access attempt from IP: {request.remote_addr}")
            return jsonify({
                "error": "Unauthorized. Valid API key required."
            }), 401
            
        return f(*args, **kwargs)
    return decorated_function