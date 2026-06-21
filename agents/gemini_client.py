import os
import google.generativeai as genai
from dotenv import load_dotenv

#Load environment variables from .env file
load_dotenv()

#Read API key from environment variable
API_KEY = os.getenv("Gemini_API_KEY")
if not API_KEY:
    raise ValueError("Gemini_API_KEY not found")

#Configure the Gemini
genai.configure(api_key=API_KEY)

#Create model object
model = genai.GenerativeModel("gemini-2.5-flash")