import os

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

print("\n✅ Models available in your API Key:\n")
for m in genai.list_models():
    print(m.name, " | supports:", m.supported_generation_methods)
