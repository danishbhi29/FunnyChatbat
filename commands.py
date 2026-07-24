# commands.py
from langchain_core.messages import HumanMessage, AIMessage
from storage import save_chat_history
from colorama import Fore


def handle_commands(userInput, chatHistory):
    """
    Handles all chatbot commands.

    Returns:
        True  -> Command was executed.
        False -> Not a command.
    """

    if userInput == "/help":
        print("""
Available Commands

/help      -> Show commands
/history   -> Show chat history
/clear     -> Clear chat history
/size      -> Total messages
/exit      -> Exit chatbot
""")
        return True

    if userInput == "/clear":
        chatHistory.clear()
        save_chat_history(chatHistory)
        print(Fore.YELLOW + "✅ Chat history cleared.")
        return True

    if userInput == "/history":
        if not chatHistory:
            print("No chat history.")
        else:
            print("\n------ Chat History ------")
            for msg in chatHistory:
                if isinstance(msg, HumanMessage):
                    print(f"You: {msg.content}")
                elif isinstance(msg, AIMessage):
                    print(f"AI : {msg.content}")
            print("--------------------------\n")
        return True

    if userInput == "/size":
        print(f"Total Messages: {len(chatHistory)}")
        return True

    return False