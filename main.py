from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")

question=input("Ask your programming question:: ")

res=client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {"role": "system",
        "content": "You are a helpful assistant."
        },  
        {
        "role": "user",
        "content": "what is python"
        }   
    ]
) 
print("\n AI Answer:")
print(res.choices[0].message.content)