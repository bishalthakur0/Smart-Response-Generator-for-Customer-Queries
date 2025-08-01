import re
import html
import logging

# Configure logging
logger = logging.getLogger(__name__)

def sanitize_input(input_str):
    """
    Sanitize user input to prevent security vulnerabilities
    
    Args:
        input_str (str): The input string to sanitize
        
    Returns:
        str: The sanitized input string
    """
    if not isinstance(input_str, str):
        # Convert to string if not already
        input_str = str(input_str)
    
    # Trim whitespace
    input_str = input_str.strip()
    
    # HTML escape to prevent XSS
    input_str = html.escape(input_str)
    
    # Remove any potentially dangerous SQL patterns
    # This is a basic approach - a proper ORM would be better for SQL safety
    sql_patterns = [
        r'--',                # SQL comment
        r';\s*$',             # SQL statement terminator
        r'\bUNION\b',         # SQL UNION operator
        r'\bSELECT\b',        # SQL SELECT statement
        r'\bDROP\b',          # SQL DROP statement
        r'\bDELETE\b',        # SQL DELETE statement
        r'\bUPDATE\b',        # SQL UPDATE statement
        r'\bINSERT\b',        # SQL INSERT statement
        r'\bALTER\b',         # SQL ALTER statement
        r'\bCREATE\b',        # SQL CREATE statement
        r'\bEXEC\b',          # SQL EXEC statement
    ]
    
    # Replace SQL patterns with empty string
    for pattern in sql_patterns:
        input_str = re.sub(pattern, '', input_str, flags=re.IGNORECASE)
    
    # Limit input length to prevent abuse
    max_length = 1000  # Adjust as needed
    if len(input_str) > max_length:
        logger.warning(f"Input truncated: exceeded {max_length} characters")
        input_str = input_str[:max_length]
    
    return input_str