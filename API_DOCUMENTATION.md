# Smart Response Generator API Documentation

## Overview
This document provides detailed information about the Smart Response Generator API endpoints, request/response formats, and authentication requirements.

## Base URL
When running locally: `http://localhost:5000`
When deployed: `https://your-deployment-url.com`

## Authentication
All API endpoints (except `/health`) require API key authentication. The API key should be provided in one of the following ways:

1. **HTTP Header (Preferred)**
   ```
   X-API-Key: your_api_key_here
   ```

2. **Query Parameter**
   ```
   ?api_key=your_api_key_here
   ```

## Rate Limiting
The API implements rate limiting to prevent abuse:
- 10 requests per minute for `/generate-response` endpoint
- 100 requests per day per IP address (global limit)

## Endpoints

### Health Check
**Endpoint:** `/health`  
**Method:** GET  
**Authentication:** None  
**Description:** Check if the service is running properly  

**Response Example:**
```json
{
  "status": "healthy",
  "timestamp": "2023-08-02T15:30:45.123456Z",
  "service": "Smart Response Generator"
}
```

### Generate Response
**Endpoint:** `/generate-response`  
**Method:** POST  
**Authentication:** Required  
**Description:** Generate an AI response based on user query and context  

**Request Format:**
```json
{
  "query": "What is the status of my order?",
  "user_id": "cust_123"
}
```

**Request Parameters:**
- `query` (string, required): The user's question or request
- `user_id` (string, required): The unique identifier for the user

**Response Format:**
```json
{
  "response": "Hi John, your order #4567 is currently being processed and will ship today. It should arrive by August 3rd."
}
```

**Response Fields:**
- `response` (string): The AI-generated response

**Error Responses:**

1. **Missing Required Fields (400 Bad Request)**
   ```json
   {
     "error": "Missing required fields: 'query' and 'user_id' are required"
   }
   ```

2. **Authentication Error (401 Unauthorized)**
   ```json
   {
     "error": "Unauthorized. Valid API key required."
   }
   ```

3. **Rate Limit Exceeded (429 Too Many Requests)**
   ```json
   {
     "error": "Rate limit exceeded. Please try again later."
   }
   ```

4. **Server Error (500 Internal Server Error)**
   ```json
   {
     "error": "An error occurred while processing your request"
   }
   ```

## Example Usage

### cURL
```bash
curl -X POST \
  http://localhost:5000/generate-response \
  -H 'Content-Type: application/json' \
  -H 'X-API-Key: your_api_key_here' \
  -d '{
    "query": "What is the status of my order?",
    "user_id": "cust_123"
  }'
```

### Python
```python
import requests
import json

url = "http://localhost:5000/generate-response"
headers = {
    "Content-Type": "application/json",
    "X-API-Key": "your_api_key_here"
}
data = {
    "query": "What is the status of my order?",
    "user_id": "cust_123"
}

response = requests.post(url, headers=headers, data=json.dumps(data))
print(response.json())
```

### JavaScript
```javascript
fetch('http://localhost:5000/generate-response', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-API-Key': 'your_api_key_here'
  },
  body: JSON.stringify({
    query: 'What is the status of my order?',
    user_id: 'cust_123'
  })
})
.then(response => response.json())
.then(data => console.log(data))
.catch(error => console.error('Error:', error));
```