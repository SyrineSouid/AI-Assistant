from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")

print("Welcome to the AI assistant. You can ask questions and get answers from the AI.")
print("Type '/exit' to quit the program.")
while True:
    question = input("Ask your programming question: ")
    if question== "/exit":
        print("Goodbye!")
        break

    messages=[
      
        {

            "role": "system",
            "content": "You are a java professor. Explain concepts in simple french and without examples."
        }
        ,
        {
            "role": "user",
            "content": question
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
                print(content,end="",flush=True)

    except Exception as e:
        print("Error:", e)
