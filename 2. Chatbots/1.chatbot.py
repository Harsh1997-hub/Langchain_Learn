from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
chat_history=[
    SystemMessage(content="You are a helpful AI Assistant")
] #This will store my message history and the bot's response. It will be used to provide context to the model for generating responses.

while True:
    user_input=input("You: ") #I will take user input in a loop and keep appending it to the chat history. This way, the model will have the context of the entire conversation when generating responses.
    chat_history.append(HumanMessage(content=user_input))
    if user_input.lower() in ["exit", "quit"]: # Model will be invoked until user types "exit" or "quit" to end the conversation. This allows for a continuous chat experience.
        break
    result=model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("Bot:", result.content) #Just prin the result sent by the AI Model

print("Chat ended.", chat_history) #At the end of the conversation, I will print the entire chat history. This will show all the messages exchanged between the user and the bot during the conversation.
