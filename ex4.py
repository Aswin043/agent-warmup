import os 
from dotenv import load_dotenv
from google import genai
from google.genai import types 

load_dotenv()
client = genai.Client()
MODEL = os.environ["LLM_MODEL"]

def get_weather(city:str) -> dict:
    fake_data = {"Dubai": 38, "London": 9, "Tokyo": 17}
    if city not in fake_data:
        return {"error": f"No data for {city}"}
    return {"city": city, "temp_c": fake_data[city]}
def calculator(expression:str) ->dict:
    allowed = set("0123456789+-*/(). ")
    if not set(expression) <= allowed:
        return {"error": "Only numbers and + - * / ( ) are allowed"}
    return {"result": eval(expression, {"__builtins__": {}})}
TOOLS = {f.__name__: f for f in [get_weather, calculator]}

config = types.GenerateContentConfig(
    system_instruction="You are a helpful assistant. Use tools whenever they help. "
                       "Never guess numbers you can compute or look up.",
    tools=list(TOOLS.values()),
    automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
)

def call_llm(contents):
    for attempt in range(4):
        try:
            return client.models.generate_content(
                model=MODEL, contents=contents, config=config
            )
        except errors.ServerError as e:        # 503
            wait = 2 ** attempt
            print(f"  [server error, retrying in {wait}s]")
            time.sleep(wait)
    raise RuntimeError("LLM kept failing")

def run_agent(question: str, max_steps: int = 8) -> str:
    contents = [types.Content(role="user", parts=[types.Part(text=question)])]

    for step in range(1, max_steps + 1):
        response = call_llm(contents)

        if not response.function_calls:
            return response.text

    
        contents.append(response.candidates[0].content)

        
        result_parts = []
        for call in response.function_calls:
            print(f"[step {step}] {call.name}({dict(call.args)})")
            try:
                result = TOOLS[call.name](**call.args)
            except Exception as e:
                result = {"error": str(e)}     
            print(f"          -> {result}")
            result_parts.append(
                types.Part.from_function_response(
                    name=call.name, response={"result": result}
                )
            )

        contents.append(types.Content(role="user", parts=result_parts))

    return "Stopped: hit the step limit without a final answer."

if __name__ == "__main__":
    q = "How much hotter is Dubai than London, and what is that difference times 3?"
    print("\nFINAL:", run_agent(q))
