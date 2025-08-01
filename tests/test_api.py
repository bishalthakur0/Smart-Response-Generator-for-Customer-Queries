import json
import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add parent directory to path to import app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app

class TestSmartResponseAPI(unittest.TestCase):
    """Test cases for the Smart Response Generator API"""
    
    def setUp(self):
        """Set up test client and mocked environment"""
        self.app = app.test_client()
        self.app.testing = True
        
        # Mock environment variables
        self.env_patcher = patch.dict('os.environ', {
            'API_KEY': 'test_api_key',
            'OPENAI_API_KEY': 'test_openai_key'
        })
        self.env_patcher.start()
        
    def tearDown(self):
        """Clean up after tests"""
        self.env_patcher.stop()
    
    def test_health_endpoint(self):
        """Test the health check endpoint"""
        response = self.app.get('/health')
        data = json.loads(response.data)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['status'], 'healthy')
        self.assertIn('timestamp', data)
        self.assertEqual(data['service'], 'Smart Response Generator')
    
    @patch('app.get_user_context')
    @patch('app.generate_ai_response')
    @patch('app.log_interaction')
    def test_generate_response_endpoint(self, mock_log, mock_generate, mock_get_context):
        """Test the generate response endpoint"""
        # Mock the database and OpenAI service responses
        mock_get_context.return_value = {
            'name': 'John Doe',
            'email': 'john.doe@example.com',
            'total_orders': 2,
            'latest_order': {
                'order_id': '12345',
                'status': 'processing'
            }
        }
        mock_generate.return_value = "Hi John, your order #12345 is currently being processed and will ship soon."
        
        # Test request with valid API key
        headers = {'X-API-Key': 'test_api_key'}
        request_data = {
            'query': 'What is the status of my order?',
            'user_id': 'cust_123'
        }
        
        response = self.app.post(
            '/generate-response',
            headers=headers,
            data=json.dumps(request_data),
            content_type='application/json'
        )
        
        data = json.loads(response.data)
        
        # Verify response
        self.assertEqual(response.status_code, 200)
        self.assertIn('response', data)
        self.assertEqual(
            data['response'],
            "Hi John, your order #12345 is currently being processed and will ship soon."
        )
        
        # Verify service calls
        mock_get_context.assert_called_once_with('cust_123')
        mock_generate.assert_called_once()
        mock_log.assert_called_once()
    
    def test_generate_response_without_api_key(self):
        """Test the generate response endpoint without API key"""
        request_data = {
            'query': 'What is the status of my order?',
            'user_id': 'cust_123'
        }
        
        response = self.app.post(
            '/generate-response',
            data=json.dumps(request_data),
            content_type='application/json'
        )
        
        data = json.loads(response.data)
        
        # Verify unauthorized response
        self.assertEqual(response.status_code, 401)
        self.assertIn('error', data)
        self.assertIn('Unauthorized', data['error'])
    
    def test_generate_response_missing_fields(self):
        """Test the generate response endpoint with missing fields"""
        headers = {'X-API-Key': 'test_api_key'}
        
        # Missing query field
        request_data = {'user_id': 'cust_123'}
        
        response = self.app.post(
            '/generate-response',
            headers=headers,
            data=json.dumps(request_data),
            content_type='application/json'
        )
        
        data = json.loads(response.data)
        
        # Verify bad request response
        self.assertEqual(response.status_code, 400)
        self.assertIn('error', data)
        self.assertIn('Missing required fields', data['error'])

if __name__ == '__main__':
    unittest.main()