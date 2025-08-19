import os
from dotenv import load_dotenv
from agents import set_default_openai_key

load_dotenv()



openai_api_key = os.getenv("OPENAI_API_KEY")
if not openai_api_key:
    raise RuntimeError("OPENAI_API_KEY is required in environment or .env")

set_default_openai_key(openai_api_key)


