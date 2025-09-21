# Install required packages (uncomment if not installed)
# !pip install openai python-dotenv

# Import libraries
from dotenv import load_dotenv
import os
from openai import OpenAI

# Load environment variables from .env
load_dotenv()

# Initialize OpenAI client with API key
openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Initial user message
messages = [
    {"role": "user", "content": "Pick a business area that might be worth exploring for an agentic AI opportunity."}
]

# Run 3 iterations to generate and expand business ideas
for i in range(3):
    # Call OpenAI chat completion
    response = openai.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages
    )
    
    # Extract AI response text
    business_idea = response.choices[0].message.content.strip()
    
    # Print iteration result
    print(f"\nIteration {i+1}:\n{business_idea}")
    
    # Feed AI response back into conversation for next iteration
    messages.append({"role": "assistant", "content": business_idea})
    messages.append({"role": "user", "content": f"Great, now expand on this idea: {business_idea}"})
