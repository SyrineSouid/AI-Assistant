from dotenv import load_dotenv
from openai import OpenAI
import os
import json # import json module to handle JSON files

load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")

memory=[
    {
        "role": "user",
        "content": "Hello, my name is Syrine"
    }
]

# Create a json file to store the conversation history
with open("history.json", "w") as file:
    json.dump(memory,file,ensure_ascii=False, indent=4)

# Load the conversation history from the json file
with open("history.json", "r") as file:
    memory=json.load(file)
print(memory)

# Save the conversation history to a json file
def save_history():
    with open("history.json", "w") as file:
        json.dump(memory,file,ensure_ascii=False, indent=4)

# Ensure history.json exists and load it into memory
def load_history():
    if os.path.exists("history.json"):
        with open("history.json", "r") as file:
            return json.load(file)
    return []