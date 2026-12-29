   
from dotenv import load_dotenv
from openai import OpenAI
import os
import json

load_dotenv()

api_key=os.getenv("OPENROUTER_API_KEY")  
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")


#history file path

#HISTORY_File="/home/medamine/Desktop/assistant-ia/history.json"


HISTORY_File=os.path.join(
    os.path.dirname(__file__),
    "history.json"
    )



#system prompt
system_message={
    "role": "system",
    "content": """
    you are a friendly AI programming Assistant.
    
    Rules:
    -Answer in simple French .
    -Explain tchnical concepts clearly.
    -Give practical examples.
    -Use Python exemples when relvant.
    -Avoid unnecessary complicated explanations.
    
    
    """
    
}


def load_history():
    
    if os.path.exists(HISTORY_File):
        
        try:
            with open(HISTORY_File,"r",encoding="utf-8") as file:
                return json.load(file)
            
        except (json.JSONDecodeError,OSError):
            print("History file could not be read")
            return []
        
    return []



#save consersation history

def save_history(memory):
    
    with open(HISTORY_File,"w",encoding="utf-8")as file:
        json.dump(
            memory,
            file,
            ensure_ascii=False,
            indent=4
            )
    
    
    
#Intialize memory with the loaded history    
memory=load_history()

WINDOW_TURNS=3

def build_context(memory):

    recent_memory = memory[-(WINDOW_TURNS * 2):]

    return [system_message] + recent_memory



print("Ai assistant Started!")
print("Type /exit to stop  the conversation.")
print("Type /clear to clear the conversation history.")


while True:
    question=input("\nYou: ")
    
    
    #Exit the conversation
    if question.strip().lower()=="/exit":
        print("Goodbye!")
        break
    
    
    
    #clear history
    if question.lower()=="/clear":
        memory=[]
        save_history(memory)
        print("AI:Conversation history cleared!")
        continue
        
   #Add user message 
    memory.append({
            "role": "user",
            "content": question
        })
    
    
    
    messages = build_context(memory)
    
    try:
        res=client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            temperature=0.3, 
            max_tokens=600,
            stream=True
        )
        
        print("AI:",end=" ",flush=True)
        answer=""
        for chunk in res:
            content= chunk.choices[0].delta.content
            if content is not None:
                print(content,end="",flush=True)
                answer+=content
                
                
        
        
        #append the answer to the conversation history
        memory.append({
            "role": "assistant",
            "content": answer
        })
        
        #save Conversation
        save_history(memory)
        
    except Exception as e:
        # Remove the last user message from memory if there's an error
        memory.pop()  
        print("Error:",e)
    
    