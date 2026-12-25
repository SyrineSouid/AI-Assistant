from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")

print("Welcome to the AI assistant. You can ask questions and get answers from the AI.")
print("Type '/exit' to quit the program.")
# Initialize the system message
system_message={
    "role":"system",
    "content":"You are a helpful and friendly assistant.answer in simple french."
}
# Initialize the conversation memory
memory=[]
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

    except Exception as e:
        memory.pop()  # Remove the last user message if an error occurs
        print("Error:", e)

