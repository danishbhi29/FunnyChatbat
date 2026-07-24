import json
import os
from langchain_core.messages import HumanMessage, AIMessage

def save_chat_history(chatHistory):

    chat_data = []

    for message in chatHistory:

        if isinstance(message, HumanMessage):
            chat_data.append({
                    "role": "human",
                    "content": message.content
                     })                 

        elif isinstance(message, AIMessage):
                            chat_data.append({   
                    "role": "ai",
                    "content": message.content
                     })                         
                            
    with open("chat_history.json", "w", encoding="utf-8") as file:
              json.dump(chat_data, file, indent=4, ensure_ascii=False)
              
               
def load_chat_history():
    if not os.path.exists("chat_history.json"):
           return []
    with open("chat_history.json", "r", encoding="utf-8") as file:
              chat_data = json.load(file)
              
    chatHistory = []
    
    for message in chat_data:
        if message["role"] == "human":
            chatHistory.append(HumanMessage(content=message["content"]))
        elif message["role"] == "ai":
            chatHistory.append(AIMessage(content=message["content"]))
    return chatHistory
 