import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

# Setup API Key
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

# Initialize the model
# Common models: "gemini-1.5-flash" (fast) or "gemini-1.5-pro" (complex tasks)
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

# Simple Invocation
response = llm.invoke("Write a brief hello world script in Python.")

print(response.content)
