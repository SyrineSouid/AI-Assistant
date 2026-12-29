from dotenv import load_dotenv
from openai import OpenAI
import os
import json # import json module to handle JSON files

load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")

#history file path
history_file=os.path.join(
    os.path.dirname(__file__), 
    "history.json"
)

print("Welcome to the AI assistant. You can ask questions and get answers from the AI.")
print("Type '/exit' to quit the program.")
# Initialize the system message
system_message={
    "role":"system",
    "content":"You are a helpful and friendly assistant.answer in simple french."
}

# Load the conversation history from the json file
def load_history():
    if os.path.exists(history_file):
        try:
            with open(history_file, "r") as file:
                return json.load(file)
            
        except (json.JSONDecodeError,OSError):
            print("History file could not be read")
            return []
    return []

# Save the conversation history to a json file
def save_history(memory):

        with open(history_file, "w") as file:
            json.dump(
                memory,
                file,
                ensure_ascii=False, 
                indent=4
        )

# Initialize the conversation memory
memory=load_history()
while True:
    question = input("Ask your programming question: ")
    if question== "/exit":
        print("Goodbye!")
        break
    memory.append({
            "role": "user",
            "content": question
        }
    )
    # Send system prompt+conversation history to the model
    messages=[system_message]+memory
    try: 
        res=client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            temperature=0.3,
            max_tokens=800,
            stream=True
        )
        answer=""
        for chunk in res:
            content=chunk.choices[0].delta.content
            if content is not None:
                print(content, end="", flush=True)
                answer+=content
        """
        answer=res.choices[0].message.content
        print("\nAI:",answer)"""
        # Append the AI's response to the memory
        memory.append(
            {"role": "assistant",
            "content": answer}
        )
        save_history(memory)

    except Exception as e:
        memory.pop()  # Remove the last user message if an error occurs
        print("Error:", e)

