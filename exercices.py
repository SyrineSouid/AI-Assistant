from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")

#convesation history
messages=[
      
        {
        "role": "system",
        "content": "You are a Java professor .Answer in simple French and with simple examples."
        }
                
    ]
messages.append(
    {
        "role": "user",
        "content": "My name is Syrine and I am learning java"
    })

res=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
 
)
answer=res.choices[0].message.content
print("\nAi:",answer)
#save the conversation history
messages.append(
    
    {
        "role": "assistant",
        "content": answer
    }
)


#second question
messages.append(
    {
        "role": "user",
        "content": "What is Object-Oriented Programming in Java?"
    }
)
res2=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)
print("\nAi:",res2.choices[0].message.content)