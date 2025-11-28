import os
from dotenv import load_dotenv

_ = load_dotenv()

def get_e2b_api_key() -> str | None:
    try:
        api_key = os.getenv("E2B_API_KEY")
        return api_key
    except Exception as e:
        raise NameError("🛑 E2B api key not found")
    