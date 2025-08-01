import os
import logging
import openai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure OpenAI API key
openai.api_key = os.environ.get("OPENAI_API_KEY")

# Configure logging
logger = logging.getLogger(__name__)

def generate_ai_response(query, user_context):
    """
    Generate an AI response using OpenAI GPT based on the user query and context
    
    Args:
        query (str): The user's question or request
        user_context (dict): User-specific context data from the database
        
    Returns:
        str: The generated AI response
    """
    try:
        # Create a prompt that includes user context for personalization
        system_prompt = """
        You are a helpful customer service AI assistant. 
        Provide concise, accurate, and personalized responses based on the customer information provided.
        Never make up information that isn't in the provided context.
        If you don't know something, acknowledge it and offer to help in other ways.
        Keep responses professional, friendly, and under 100 words.
        """
        
        # Format user context into a string
        context_str = "Customer Information:\n"
        if user_context:
            for key, value in user_context.items():
                context_str += f"{key}: {value}\n"
        else:
            context_str += "No specific customer information available.\n"
            
        # Create messages for the chat completion
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Context: {context_str}\n\nCustomer Query: {query}"}
        ]
        
        # Call OpenAI API
        response = openai.ChatCompletion.create(
            model="gpt-4",  # Can be configured via environment variable
            messages=messages,
            max_tokens=150,
            temperature=0.7,
            top_p=1.0,
            frequency_penalty=0.0,
            presence_penalty=0.0
        )
        
        # Extract and return the generated text
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        logger.error(f"Error generating AI response: {str(e)}")
        # Return a fallback response in case of error
        return "I'm sorry, I'm having trouble generating a response right now. Please try again later or contact customer support for assistance."