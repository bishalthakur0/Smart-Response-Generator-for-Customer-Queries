using System;
using System.Net.Http;
using System.Net.Http.Headers;
using System.Text;
using System.Text.Json;
using System.Threading.Tasks;

namespace SmartResponseGenerator.Examples
{
    /// <summary>
    /// Example client for the Smart Response Generator API
    /// </summary>
    public class ApiClientExample
    {
        private readonly HttpClient _httpClient;
        private readonly string _apiUrl;
        private readonly string _apiKey;

        /// <summary>
        /// Constructor
        /// </summary>
        /// <param name="apiUrl">The base URL of the API</param>
        /// <param name="apiKey">The API key for authentication</param>
        public ApiClientExample(string apiUrl = "http://localhost:5000", string apiKey = "your_api_key_here")
        {
            _httpClient = new HttpClient();
            _apiUrl = apiUrl;
            _apiKey = apiKey;
        }

        /// <summary>
        /// Check if the API is healthy
        /// </summary>
        /// <returns>True if the API is healthy, false otherwise</returns>
        public async Task<bool> CheckHealthAsync()
        {
            try
            {
                // Make request to health endpoint
                var response = await _httpClient.GetAsync($"{_apiUrl}/health");
                var content = await response.Content.ReadAsStringAsync();
                var data = JsonSerializer.Deserialize<JsonElement>(content);

                // Print response
                Console.WriteLine("Health Check Response:");
                Console.WriteLine($"Status Code: {(int)response.StatusCode}");
                Console.WriteLine($"Response: {JsonSerializer.Serialize(data, new JsonSerializerOptions { WriteIndented = true })}");
                Console.WriteLine();

                return response.IsSuccessStatusCode;
            }
            catch (Exception ex)
            {
                Console.WriteLine($"Error checking health: {ex.Message}");
                return false;
            }
        }

        /// <summary>
        /// Generate a response using the API
        /// </summary>
        /// <param name="query">The user's question or request</param>
        /// <param name="userId">The unique identifier for the user</param>
        /// <returns>The response object or null if an error occurred</returns>
        public async Task<JsonElement?> GenerateResponseAsync(string query, string userId)
        {
            try
            {
                // Prepare request
                var request = new HttpRequestMessage(HttpMethod.Post, $"{_apiUrl}/generate-response");
                request.Headers.Add("X-API-Key", _apiKey);

                var requestData = new
                {
                    query,
                    user_id = userId
                };

                var json = JsonSerializer.Serialize(requestData);
                request.Content = new StringContent(json, Encoding.UTF8, "application/json");

                // Make request to generate-response endpoint
                var response = await _httpClient.SendAsync(request);
                var content = await response.Content.ReadAsStringAsync();
                var data = JsonSerializer.Deserialize<JsonElement>(content);

                // Print request and response
                Console.WriteLine("Generate Response Request:");
                Console.WriteLine($"Query: {query}");
                Console.WriteLine($"User ID: {userId}");
                Console.WriteLine();

                Console.WriteLine("Generate Response Response:");
                Console.WriteLine($"Status Code: {(int)response.StatusCode}");
                Console.WriteLine($"Response: {JsonSerializer.Serialize(data, new JsonSerializerOptions { WriteIndented = true })}");
                Console.WriteLine();

                return response.IsSuccessStatusCode ? data : null;
            }
            catch (Exception ex)
            {
                Console.WriteLine($"Error generating response: {ex.Message}");
                return null;
            }
        }

        /// <summary>
        /// Main method to demonstrate API usage
        /// </summary>
        public static async Task Main(string[] args)
        {
            // Get API URL and key from environment variables or use defaults
            var apiUrl = Environment.GetEnvironmentVariable("API_URL") ?? "http://localhost:5000";
            var apiKey = Environment.GetEnvironmentVariable("API_KEY") ?? "your_api_key_here";

            var client = new ApiClientExample(apiUrl, apiKey);

            // Check if API is healthy
            var isHealthy = await client.CheckHealthAsync();
            if (!isHealthy)
            {
                Console.WriteLine("API is not healthy. Please check if the service is running.");
                return;
            }

            // Sample queries and user IDs
            var samples = new[]
            {
                new { Query = "What is the status of my order?", UserId = "cust_123" },
                new { Query = "When will my order arrive?", UserId = "cust_456" },
                new { Query = "Do you have any discounts available?", UserId = "cust_789" }
            };

            // Generate responses for each sample
            foreach (var sample in samples)
            {
                await client.GenerateResponseAsync(sample.Query, sample.UserId);
            }
        }
    }
}