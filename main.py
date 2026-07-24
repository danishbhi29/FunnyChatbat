from dotenv import load_dotenv
from commands import handle_commands
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from storage import save_chat_history, load_chat_history
from colorama import Fore, init

init(autoreset=True)
load_dotenv()

# LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
     temperature=1.7
)

# Load previous chat
chatHistory = load_chat_history()

# Prompt Template
prompt_template = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are the funniest AI assistant in the world. Reply in a funny way."
    ),
    MessagesPlaceholder(variable_name="chatHistory"),
    ("human", "{question}")
])

while True:

    # User Input
    userInput = input(Fore.GREEN + "👤 You: ").strip()

    # Empty Input
    if not userInput:
        print("Please type something.")
        continue

    # Exit
    if userInput.lower() in ["exit", "quit", "bye", "/exit"]:
        print("Goodbye 👋")
        break

    # Commands
    if handle_commands(userInput, chatHistory):
        continue

    # Build Prompt (Current message history mein add nahi kiya)
    prompt = prompt_template.invoke({
        "chatHistory": chatHistory,
        "question": userInput
    })

    # Uncomment for debugging
    """
    print("========== PROMPT ==========")
    for msg in prompt.messages:
        print(type(msg).__name__, ":", msg.content)
    print("============================")
    """

    try:

        # --------- STREAMING ---------
        print(Fore.CYAN + "🤖 AI: ", end="", flush=True)

        full_response = ""

        for chunk in llm.stream(prompt):
            if chunk.content:  # Empty chunks ignore karo
                    print(chunk.content, end="", flush=True)
                    full_response += chunk.content

        print()  # New line after streaming

        # Save Human Message
        chatHistory.append(HumanMessage(content=userInput))

         # Save AI Message
        chatHistory.append(AIMessage(content=full_response))

        # Keep only last 20 messages
        if len(chatHistory) > 20:
                 chatHistory = chatHistory[-20:]

          # Save to JSON
        save_chat_history(chatHistory)

    except Exception as e:
            print(Fore.RED + f"\n❌ Error: {e}")