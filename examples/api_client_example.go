package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"io/ioutil"
	"net/http"
	"os"
	"time"
)

// API configuration
var (
	APIURL string
	APIKey string
)

// Response represents the API response structure
type Response struct {
	Response string `json:"response,omitempty"`
	Status   string `json:"status,omitempty"`
	Error    string `json:"error,omitempty"`
}

// Request represents the API request structure
type Request struct {
	Query  string `json:"query"`
	UserID string `json:"user_id"`
}

// Sample represents a sample query and user ID
type Sample struct {
	Query  string
	UserID string
}

func init() {
	// Get API URL and key from environment variables or use defaults
	APIURL = os.Getenv("API_URL")
	if APIURL == "" {
		APIURL = "http://localhost:5000"
	}

	APIKey = os.Getenv("API_KEY")
	if APIKey == "" {
		APIKey = "your_api_key_here"
	}
}

// checkHealth checks if the API is healthy
func checkHealth() bool {
	// Make request to health endpoint
	resp, err := http.Get(fmt.Sprintf("%s/health", APIURL))
	if err != nil {
		fmt.Printf("Error checking health: %s\n", err)
		return false
	}
	defer resp.Body.Close()

	// Read response body
	body, err := ioutil.ReadAll(resp.Body)
	if err != nil {
		fmt.Printf("Error reading response body: %s\n", err)
		return false
	}

	// Parse response
	var data map[string]interface{}
	if err := json.Unmarshal(body, &data); err != nil {
		fmt.Printf("Error parsing response: %s\n", err)
		return false
	}

	// Print response
	fmt.Println("Health Check Response:")
	fmt.Printf("Status Code: %d\n", resp.StatusCode)
	prettyJSON, _ := json.MarshalIndent(data, "", "  ")
	fmt.Printf("Response: %s\n\n", string(prettyJSON))

	return resp.StatusCode == http.StatusOK
}

// generateResponse generates a response using the API
func generateResponse(query, userID string) *Response {
	// Prepare request
	req := Request{
		Query:  query,
		UserID: userID,
	}

	// Convert request to JSON
	reqJSON, err := json.Marshal(req)
	if err != nil {
		fmt.Printf("Error marshaling request: %s\n", err)
		return nil
	}

	// Create HTTP request
	httpReq, err := http.NewRequest("POST", fmt.Sprintf("%s/generate-response", APIURL), bytes.NewBuffer(reqJSON))
	if err != nil {
		fmt.Printf("Error creating request: %s\n", err)
		return nil
	}

	// Set headers
	httpReq.Header.Set("Content-Type", "application/json")
	httpReq.Header.Set("X-API-Key", APIKey)

	// Make request
	client := &http.Client{Timeout: 10 * time.Second}
	resp, err := client.Do(httpReq)
	if err != nil {
		fmt.Printf("Error making request: %s\n", err)
		return nil
	}
	defer resp.Body.Close()

	// Read response body
	body, err := ioutil.ReadAll(resp.Body)
	if err != nil {
		fmt.Printf("Error reading response body: %s\n", err)
		return nil
	}

	// Parse response
	var data map[string]interface{}
	if err := json.Unmarshal(body, &data); err != nil {
		fmt.Printf("Error parsing response: %s\n", err)
		return nil
	}

	// Print request and response
	fmt.Println("Generate Response Request:")
	fmt.Printf("Query: %s\n", query)
	fmt.Printf("User ID: %s\n\n", userID)

	fmt.Println("Generate Response Response:")
	fmt.Printf("Status Code: %d\n", resp.StatusCode)
	prettyJSON, _ := json.MarshalIndent(data, "", "  ")
	fmt.Printf("Response: %s\n\n", string(prettyJSON))

	// Create response object
	response := &Response{}
	if resp.StatusCode == http.StatusOK {
		if respStr, ok := data["response"].(string); ok {
			response.Response = respStr
		}
	} else {
		if errStr, ok := data["error"].(string); ok {
			response.Error = errStr
		}
	}

	return response
}

func main() {
	// Check if API is healthy
	if !checkHealth() {
		fmt.Println("API is not healthy. Please check if the service is running.")
		return
	}

	// Sample queries and user IDs
	samples := []Sample{
		{Query: "What is the status of my order?", UserID: "cust_123"},
		{Query: "When will my order arrive?", UserID: "cust_456"},
		{Query: "Do you have any discounts available?", UserID: "cust_789"},
	}

	// Generate responses for each sample
	for _, sample := range samples {
		generateResponse(sample.Query, sample.UserID)
	}
}