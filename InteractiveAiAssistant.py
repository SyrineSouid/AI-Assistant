from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()
key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=key,base_url="https://openrouter.ai/api/v1")
print("Hello! I am your chatbot. Ask me any question you need to know.")
while True:
    quest=input("Question: ")
    if quest=='exit':
        break
    messages=[
        {
            "role": "system",
            "content": "You are a helpful chatbot."
        },
  
        {
            "role":"user",
            "content":quest
        }
    ]
    
    try:
        res=client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            stream=True
        )
        for chunk in res:
            content=chunk.choices[0].delta.content
            if content is not None:
                print("Response: ", content, end="", flush=True)


    except Exception as e:
        print("Error:", e)
    