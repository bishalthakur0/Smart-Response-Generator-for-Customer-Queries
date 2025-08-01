// Smart Response Generator API Client Example

// API configuration
const API_URL = process.env.API_URL || 'http://localhost:5000';
const API_KEY = process.env.API_KEY || 'your_api_key_here';

/**
 * Check if the API is healthy
 * @returns {Promise<boolean>} True if the API is healthy, false otherwise
 */
async function checkHealth() {
  try {
    // Make request to health endpoint
    const response = await fetch(`${API_URL}/health`);
    const data = await response.json();
    
    // Print response
    console.log('Health Check Response:');
    console.log(`Status Code: ${response.status}`);
    console.log(`Response: ${JSON.stringify(data, null, 2)}`);
    console.log();
    
    return response.status === 200;
    
  } catch (error) {
    console.error(`Error checking health: ${error.message}`);
    return false;
  }
}

/**
 * Generate a response using the API
 * @param {string} query - The user's question or request
 * @param {string} userId - The unique identifier for the user
 * @returns {Promise<object|null>} The response object or null if an error occurred
 */
async function generateResponse(query, userId) {
  try {
    // Prepare request
    const headers = {
      'Content-Type': 'application/json',
      'X-API-Key': API_KEY
    };
    
    const data = {
      query,
      user_id: userId
    };
    
    // Make request to generate-response endpoint
    const response = await fetch(`${API_URL}/generate-response`, {
      method: 'POST',
      headers,
      body: JSON.stringify(data)
    });
    
    const responseData = await response.json();
    
    // Print request and response
    console.log('Generate Response Request:');
    console.log(`Query: ${query}`);
    console.log(`User ID: ${userId}`);
    console.log();
    
    console.log('Generate Response Response:');
    console.log(`Status Code: ${response.status}`);
    console.log(`Response: ${JSON.stringify(responseData, null, 2)}`);
    console.log();
    
    return response.status === 200 ? responseData : null;
    
  } catch (error) {
    console.error(`Error generating response: ${error.message}`);
    return null;
  }
}

/**
 * Main function to demonstrate API usage
 */
async function main() {
  // Check if API is healthy
  const isHealthy = await checkHealth();
  if (!isHealthy) {
    console.error('API is not healthy. Please check if the service is running.');
    return;
  }
  
  // Sample queries and user IDs
  const samples = [
    {
      query: 'What is the status of my order?',
      userId: 'cust_123'
    },
    {
      query: 'When will my order arrive?',
      userId: 'cust_456'
    },
    {
      query: 'Do you have any discounts available?',
      userId: 'cust_789'
    }
  ];
  
  // Generate responses for each sample
  for (const sample of samples) {
    await generateResponse(sample.query, sample.userId);
  }
}

// Run the main function
main().catch(error => {
  console.error(`Unhandled error: ${error.message}`);
});