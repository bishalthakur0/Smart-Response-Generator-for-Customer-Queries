# Smart Response Generator (GenAI Microservice)

## Overview
A lightweight and reusable microservice powered by Generative AI that generates intelligent, context-aware responses to customer queries. The service uses the OpenAI API and contextual data stored in PostgreSQL to personalize responses and expose them through a secure REST API.

## Problem Statement
Traditional rule-based chatbots or static FAQ systems lack the flexibility and intelligence to handle complex or contextual customer queries. Manual responses are time-consuming and inconsistent. A GenAI-powered system can dynamically generate relevant and personalized answers to improve efficiency and user satisfaction.

## Key Features
- 🤖 **Generative AI Integration**: Uses OpenAI GPT models to generate human-like responses
- 📊 **Contextual Personalization**: Fetches customer-specific data from PostgreSQL to tailor responses
- 🔐 **RESTful API Endpoints**: Exposes endpoints for external systems to send queries and receive replies
- 🐳 **Containerized Deployment**: Dockerized for easy deployment and scaling
- 🔁 **Stateless Microservice**: Lightweight design for horizontal scaling and fault tolerance
- 🛡️ **Security**: API key authentication and input sanitization

## Tech Stack
| Component | Technology |
|-----------|------------|
| Backend API | Flask (Python) |
| AI Model | OpenAI GPT API |
| Database | PostgreSQL |
| API Format | RESTful JSON |
| Deployment | Docker, Docker Compose |
| Auth/Security | API Key, CORS, Rate Limiting |

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/generate-response` | POST | Generates AI response based on query |
| `/health` | GET | Health check for service |

### Request Example
```json
{
  "query": "What is the status of my order?",
  "user_id": "cust_123"
}
```

### Response Example
```json
{
  "response": "Hi John, your order #4567 is currently being packed and will ship today."
}
```

## Getting Started

### Prerequisites
- Docker and Docker Compose
- OpenAI API key
- PostgreSQL database

### Environment Variables
Create a `.env` file with the following variables:
```
OPENAI_API_KEY=your_openai_api_key
POSTGRES_USER=postgres_user
POSTGRES_PASSWORD=postgres_password
POSTGRES_DB=postgres_db
POSTGRES_HOST=postgres
API_KEY=your_api_key_for_authentication
```

### Running with Docker Compose
```bash
docker-compose up -d
```

### Running Locally for Development
```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

## Architecture
```
[Client App / Bot]
       |
    [REST API]
       |
[Flask Service]
       |
  [OpenAI GPT API]  <--->  [PostgreSQL: Customer Context]
       |
     [Response]
```

## Non-Functional Requirements
- **Latency**: Average response time < 1.5s
- **Availability**: 99.9% uptime
- **Scalability**: Support for 100+ concurrent API calls
- **Security**: No PII exposure; secure API gateway
- **Logging**: Log each query/response for traceability (PII redacted)

## License
MIT