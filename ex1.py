import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

response = client.models.generate_content(
        model=os.environ["LLM_MODEL"],
        contents="Explain Ai agents in 3 sentences",
        )
print(response.text)


