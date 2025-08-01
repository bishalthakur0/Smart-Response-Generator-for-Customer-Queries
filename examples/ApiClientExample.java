import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Duration;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import com.fasterxml.jackson.databind.ObjectMapper;

/**
 * Example client for the Smart Response Generator API
 */
public class ApiClientExample {

    private final HttpClient httpClient;
    private final ObjectMapper objectMapper;
    private final String apiUrl;
    private final String apiKey;

    /**
     * Constructor
     * 
     * @param apiUrl The base URL of the API
     * @param apiKey The API key for authentication
     */
    public ApiClientExample(String apiUrl, String apiKey) {
        this.httpClient = HttpClient.newBuilder()
                .connectTimeout(Duration.ofSeconds(10))
                .build();
        this.objectMapper = new ObjectMapper();
        this.apiUrl = apiUrl;
        this.apiKey = apiKey;
    }

    /**
     * Check if the API is healthy
     * 
     * @return True if the API is healthy, false otherwise
     */
    public boolean checkHealth() throws IOException, InterruptedException {
        try {
            // Make request to health endpoint
            HttpRequest request = HttpRequest.newBuilder()
                    .uri(URI.create(apiUrl + "/health"))
                    .GET()
                    .build();

            HttpResponse<String> response = httpClient.send(request, HttpResponse.BodyHandlers.ofString());
            Map<String, Object> data = objectMapper.readValue(response.body(), Map.class);

            // Print response
            System.out.println("Health Check Response:");
            System.out.println("Status Code: " + response.statusCode());
            System.out.println("Response: " + objectMapper.writerWithDefaultPrettyPrinter().writeValueAsString(data));
            System.out.println();

            return response.statusCode() == 200;

        } catch (Exception e) {
            System.err.println("Error checking health: " + e.getMessage());
            return false;
        }
    }

    /**
     * Generate a response using the API
     * 
     * @param query  The user's question or request
     * @param userId The unique identifier for the user
     * @return The response object or null if an error occurred
     */
    public Map<String, Object> generateResponse(String query, String userId) throws IOException, InterruptedException {
        try {
            // Prepare request data
            Map<String, String> requestData = new HashMap<>();
            requestData.put("query", query);
            requestData.put("user_id", userId);

            String requestBody = objectMapper.writeValueAsString(requestData);

            // Make request to generate-response endpoint
            HttpRequest request = HttpRequest.newBuilder()
                    .uri(URI.create(apiUrl + "/generate-response"))
                    .header("Content-Type", "application/json")
                    .header("X-API-Key", apiKey)
                    .POST(HttpRequest.BodyPublishers.ofString(requestBody))
                    .build();

            HttpResponse<String> response = httpClient.send(request, HttpResponse.BodyHandlers.ofString());
            Map<String, Object> data = objectMapper.readValue(response.body(), Map.class);

            // Print request and response
            System.out.println("Generate Response Request:");
            System.out.println("Query: " + query);
            System.out.println("User ID: " + userId);
            System.out.println();

            System.out.println("Generate Response Response:");
            System.out.println("Status Code: " + response.statusCode());
            System.out.println("Response: " + objectMapper.writerWithDefaultPrettyPrinter().writeValueAsString(data));
            System.out.println();

            return response.statusCode() == 200 ? data : null;

        } catch (Exception e) {
            System.err.println("Error generating response: " + e.getMessage());
            return null;
        }
    }

    /**
     * Main method to demonstrate API usage
     */
    public static void main(String[] args) throws IOException, InterruptedException {
        // Get API URL and key from environment variables or use defaults
        String apiUrl = System.getenv("API_URL");
        if (apiUrl == null || apiUrl.isEmpty()) {
            apiUrl = "http://localhost:5000";
        }

        String apiKey = System.getenv("API_KEY");
        if (apiKey == null || apiKey.isEmpty()) {
            apiKey = "your_api_key_here";
        }

        ApiClientExample client = new ApiClientExample(apiUrl, apiKey);

        // Check if API is healthy
        boolean isHealthy = client.checkHealth();
        if (!isHealthy) {
            System.err.println("API is not healthy. Please check if the service is running.");
            return;
        }

        // Sample queries and user IDs
        List<Map<String, String>> samples = new ArrayList<>();

        Map<String, String> sample1 = new HashMap<>();
        sample1.put("query", "What is the status of my order?");
        sample1.put("userId", "cust_123");
        samples.add(sample1);

        Map<String, String> sample2 = new HashMap<>();
        sample2.put("query", "When will my order arrive?");
        sample2.put("userId", "cust_456");
        samples.add(sample2);

        Map<String, String> sample3 = new HashMap<>();
        sample3.put("query", "Do you have any discounts available?");
        sample3.put("userId", "cust_789");
        samples.add(sample3);

        // Generate responses for each sample
        for (Map<String, String> sample : samples) {
            client.generateResponse(sample.get("query"), sample.get("userId"));
        }
    }
}