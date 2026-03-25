from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

try:
    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash")
    print("Testing gemini-2.0-flash...")
    res = llm.invoke("Hi")
    print(f"Success: {res.content}")
except Exception as e:
    print(f"Error gemini-2.0-flash: {e}")

try:
    llm = ChatGoogleGenerativeAI(model="gemini-flash-latest")
    print("\nTesting gemini-flash-latest...")
    res = llm.invoke("Hi")
    print(f"Success: {res.content}")
except Exception as e:
    print(f"Error Gemini Pro: {e}")
