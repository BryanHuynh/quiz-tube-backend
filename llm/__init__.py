from langchain_google_genai import ChatGoogleGenerativeAI
from config import GOOGLE_API_KEY, GOOGLE_AI_MODEL

llm = ChatGoogleGenerativeAI(
    model=GOOGLE_AI_MODEL,
    google_api_key=GOOGLE_API_KEY,
)