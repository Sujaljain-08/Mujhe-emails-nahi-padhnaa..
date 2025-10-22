import os
from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model

os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_API_KEY")

classification_model = init_chat_model("google_genai:gemini-2.5-flash")

