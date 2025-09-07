import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables from .env file
load_dotenv()

def get_llm():
    google_api_key = os.getenv("GOOGLE_API_KEY")

    if google_api_key:
        print("[INFO] Using Google API Key from environment.")
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-pro",
            temperature=0,
            google_api_key=google_api_key
        )
    else:
        print("[WARNING] GOOGLE_API_KEY not found. Falling back to ADC (Application Default Credentials).")
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-pro",
            temperature=0
            # No API key passed → will use ADC
        )
    
    return llm


# Example usage
if __name__ == "__main__":
    llm = get_llm()
    response = llm.invoke("Hello Gemini! Are you working?")
    print("Response:", response)