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
        "content": "you are a friendly AI assistant .Answer in simple French."
        }
                
    ]
messages.append(
    {
        "role": "user",
        "content": "My name is Amine and I am learning Python"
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
        "content": "What programming language am i learning ?"
    }
)
res2=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)
print("\nAi:",res2.choices[0].message.content)