import os
import logging
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from werkzeug.middleware.proxy_fix import ProxyFix
from services.openai_service import generate_ai_response
from services.database_service import get_user_context, log_interaction
from middleware.auth import require_api_key
from middleware.rate_limiter import limiter
from utils.sanitizer import sanitize_input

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

# Initialize Flask app
app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_port=1)

# Apply CORS
CORS(app, resources={r"/*": {"origins": "*"}})

# Apply rate limiter
limiter.init_app(app)

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint to verify service is running"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "Smart Response Generator"
    }), 200

@app.route('/generate-response', methods=['POST'])
@require_api_key
@limiter.limit("10 per minute")
def generate_response():
    """Generate AI response based on user query and context"""
    try:
        # Get request data
        data = request.get_json()
        
        # Validate required fields
        if not data or 'query' not in data or 'user_id' not in data:
            return jsonify({
                "error": "Missing required fields: 'query' and 'user_id' are required"
            }), 400
            
        # Sanitize inputs
        query = sanitize_input(data['query'])
        user_id = sanitize_input(data['user_id'])
        
        # Log request (redact PII)
        logger.info(f"Request received for user_id: {user_id[:4]}***")
        
        # Get user context from database
        user_context = get_user_context(user_id)
        
        # Generate AI response
        response = generate_ai_response(query, user_context)
        
        # Log interaction in database
        log_interaction(user_id, query, response)
        
        return jsonify({
            "response": response
        }), 200
        
    except Exception as e:
        logger.error(f"Error generating response: {str(e)}")
        return jsonify({
            "error": "An error occurred while processing your request"
        }), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=os.environ.get("DEBUG", "False").lower() == "true")