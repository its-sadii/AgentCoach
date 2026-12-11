import os
from dotenv import load_dotenv
from google import genai

load_dotenv()  # reads the .env file

client = genai.Client(api_key=os.getenv("AQ.Ab8RN6I55FjlE6hxRdAw2CkjGJRSrFcnyCEBCNV5zqne8YVo6gp"))

response = client.models.generate_content(
  model="gemini-3.5-flash-lite",  # check AI Studio docs for the current model name
    contents="Explain what an AI agent is in two sentences.",
)

print(response.text)