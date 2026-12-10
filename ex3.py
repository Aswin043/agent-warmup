import os 
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = os.environ["LLM_MODEL"]

def get_weather(city : str) -> dict:
    data = {"dubai" : 23, "lodon":34, "tokoyo":15}
    return {"city":city,"temp":data.get(city,20)}

config = types.GenerateContentConfig(
        tools = [get_weather],
        automatic_function_calling = types.AutomaticFunctionCallingConfig(disable=True),)
contents = [ 
            types.Content(role="user",parts=[types.Part(text="whats the weather in dubai?")])
]

response = client.models.generate_content(model=MODEL, contents=contents, config=config)

if not response.function_calls:
    print("Model answered directly:", response.text)
else:
    call = response.function_calls[0]
    print("Model wants to call:", call.name, call.args)

    result = get_weather(**call.args)
    print("Tool result:", result)


    contents.append(response.candidates[0].content)
    contents.append(
        types.Content(
            role="user",
            parts=[types.Part.from_function_response(
                name=call.name, response={"result": result}
            )],
        )
    )

    final = client.models.generate_content(model=MODEL, contents=contents, config=config)
    print("Final answer:", final.text)
