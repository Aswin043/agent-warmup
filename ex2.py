import os 
from dotenv import load_dotenv
from google import genai
from google.genai import types 
from pydantic import BaseModel

load_dotenv()
client = genai.Client()
class SubQ(BaseModel):
    qs:str
    priority: int

class Plan(BaseModel):
    sub_q : list[SubQ]
    needs_cnt_evi: bool

response = client.models.generate_content(
        model=os.environ["LLM_MODEL"],
        contents="Break this into 3-6 research sub-questions: "
                 "How are mid sized banks using AI agents in fraud detection ops?",
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Plan,
        ),
    )

plan = response.parsed
for q in plan.sub_q:
    print("-",q)
print("counter-evidence needed:", plan.needs_cnt_evi)


