import os
import logging
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

# Configure logging
logger = logging.getLogger(__name__)

# Database connection parameters
DB_PARAMS = {
    "host": os.environ.get("POSTGRES_HOST", "localhost"),
    "database": os.environ.get("POSTGRES_DB", "postgres"),
    "user": os.environ.get("POSTGRES_USER", "postgres"),
    "password": os.environ.get("POSTGRES_PASSWORD", "postgres"),
    "port": os.environ.get("POSTGRES_PORT", "5432")
}

def get_db_connection():
    """
    Create and return a connection to the PostgreSQL database
    
    Returns:
        connection: PostgreSQL database connection
    """
    try:
        connection = psycopg2.connect(**DB_PARAMS)
        return connection
    except Exception as e:
        logger.error(f"Database connection error: {str(e)}")
        raise

def get_user_context(user_id):
    """
    Retrieve user-specific context data from the database
    
    Args:
        user_id (str): The unique identifier for the user
        
    Returns:
        dict: User context data including name, order history, preferences, etc.
    """
    try:
        connection = get_db_connection()
        cursor = connection.cursor(cursor_factory=RealDictCursor)
        
        # Query to get user information
        cursor.execute("""
            SELECT 
                u.name, 
                u.email, 
                u.preferred_language,
                u.account_type,
                u.created_at,
                COUNT(o.id) AS total_orders,
                MAX(o.created_at) AS last_order_date,
                CASE WHEN MAX(o.status) = 'processing' THEN TRUE ELSE FALSE END AS has_active_order
            FROM 
                users u
            LEFT JOIN 
                orders o ON u.id = o.user_id
            WHERE 
                u.id = %s
            GROUP BY 
                u.id, u.name, u.email, u.preferred_language, u.account_type, u.created_at
        """, (user_id,))
        
        user_data = cursor.fetchone()
        
        # If user exists, get their latest order details
        if user_data:
            cursor.execute("""
                SELECT 
                    id AS order_id, 
                    status, 
                    total_amount,
                    created_at,
                    estimated_delivery
                FROM 
                    orders
                WHERE 
                    user_id = %s
                ORDER BY 
                    created_at DESC
                LIMIT 1
            """, (user_id,))
            
            latest_order = cursor.fetchone()
            
            if latest_order:
                # Add latest order to user context
                user_data['latest_order'] = dict(latest_order)
        
        cursor.close()
        connection.close()
        
        return dict(user_data) if user_data else {}
        
    except Exception as e:
        logger.error(f"Error retrieving user context: {str(e)}")
        return {}

def log_interaction(user_id, query, response):
    """
    Log the interaction between the user and the AI in the database
    
    Args:
        user_id (str): The unique identifier for the user
        query (str): The user's question or request
        response (str): The AI-generated response
    """
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        
        # Insert interaction record
        cursor.execute("""
            INSERT INTO interactions (user_id, query, response, created_at)
            VALUES (%s, %s, %s, %s)
        """, (user_id, query, response, datetime.now()))
        
        connection.commit()
        cursor.close()
        connection.close()
        
        logger.info(f"Interaction logged for user_id: {user_id[:4]}***")
        
    except Exception as e:
        logger.error(f"Error logging interaction: {str(e)}")