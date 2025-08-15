from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

class GroqLLM:
    def __init__(self):
        load_dotenv()

    def get_llm(self):
        try:
            # Get the API key
            self.groq_api_key = os.getenv("GROQ_API_KEY")
            if not self.groq_api_key:
                raise ValueError("Missing GROQ_API_KEY in environment variables")

            print("GROQ_API_KEY:", self.groq_api_key)

            # Set environment variable
            os.environ["GROQ_API_KEY"] = self.groq_api_key

            # Initialize the LLM
            llm = ChatGroq(api_key=self.groq_api_key, model="llama-3.1-8b-instant")
            return llm

        except Exception as e:
            # Show the actual error
            raise ValueError(f"Error occurred with exception: {e}") from e
