import os
import json
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API configuration
API_URL = os.environ.get("API_URL", "http://localhost:5000")
API_KEY = os.environ.get("API_KEY", "your_api_key_here")

def check_health():
    """
    Check if the API is healthy
    """
    try:
        # Make request to health endpoint
        response = requests.get(f"{API_URL}/health")
        
        # Print response
        print("Health Check Response:")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        print()
        
        return response.status_code == 200
        
    except Exception as e:
        print(f"Error checking health: {str(e)}")
        return False

def generate_response(query, user_id):
    """
    Generate a response using the API
    
    Args:
        query (str): The user's question or request
        user_id (str): The unique identifier for the user
    """
    try:
        # Prepare request
        headers = {
            "Content-Type": "application/json",
            "X-API-Key": API_KEY
        }
        
        data = {
            "query": query,
            "user_id": user_id
        }
        
        # Make request to generate-response endpoint
        response = requests.post(
            f"{API_URL}/generate-response",
            headers=headers,
            data=json.dumps(data)
        )
        
        # Print request and response
        print("Generate Response Request:")
        print(f"Query: {query}")
        print(f"User ID: {user_id}")
        print()
        
        print("Generate Response Response:")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        print()
        
        return response.json() if response.status_code == 200 else None
        
    except Exception as e:
        print(f"Error generating response: {str(e)}")
        return None

def main():
    """
    Main function to demonstrate API usage
    """
    # Check if API is healthy
    if not check_health():
        print("API is not healthy. Please check if the service is running.")
        return
    
    # Sample queries and user IDs
    samples = [
        {
            "query": "What is the status of my order?",
            "user_id": "cust_123"
        },
        {
            "query": "When will my order arrive?",
            "user_id": "cust_456"
        },
        {
            "query": "Do you have any discounts available?",
            "user_id": "cust_789"
        }
    ]
    
    # Generate responses for each sample
    for sample in samples:
        generate_response(sample["query"], sample["user_id"])

if __name__ == "__main__":
    main()