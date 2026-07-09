from langchain_community.chat_models import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

# Initialize your local Gemma model (served via Ollama)
llm = ChatOllama(model="gemma3")  # OR "gemma:2b" or "gemma:7b" if those are loaded

# Optional system message (sets the assistant's behavior)
system_message = SystemMessage(content="You are a helpful AI assistant.")

# Start interaction loop
print("Chatbot ready. Type 'exit' to quit.")
chat_history = [system_message]

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break

    chat_history.append(HumanMessage(content=user_input))
    response = llm.invoke(chat_history)
    print("AI:", response.content)
    chat_history.append(response)
