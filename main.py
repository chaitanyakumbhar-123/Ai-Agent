from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.tools import tool
import os
import json
import tools as tool_functions

load_dotenv()

client = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature = 0
)

model_with_tools = client.bind_tools([
    tool_functions.calculate,
    tool_functions.get_weather
])


def load_history():

    if os.path.exists("chat_history.json"):

        try:

            with open("chat_history.json", "r", encoding="utf-8") as file:

                return json.load(file)

        except json.JSONDecodeError:

            return []

    return []


def save_history(chat_history):

    with open("chat_history.json", "w", encoding="utf-8") as file:

        json.dump(chat_history, file, indent=2)


while True:

    chat_history = load_history()

    User = input("User: ")

    if User.strip().lower() in ['exit', 'quit', 'bye']:
        break


    # =========================
    # BUILD CONTEXT MESSAGES
    # =========================

    messages = []

    messages.append({
        "role": "system",
        "content": """   You are a smart AI assistant.
                    Rules:
                    - Use tools whenever required.
                    - If the user asks math questions, use calculate tool.
                    - If operation is unclear, ask the user clearly.
                    - Give natural human responses.
                    - Never output raw JSON or structured blocks to user."""
    })

    # Previous memory
    messages.extend(chat_history[-6:])

    # Current user message
    messages.append({
        "role": "user",
        "content": User
    })


    # =========================
    # FIRST LLM CALL
    # =========================

    response = model_with_tools.invoke(messages)


    # Save current user message to memory
    chat_history.append({
        "role": "user",
        "content": User
    })


    # =========================
    # TOOL CALL FLOW
    # =========================

    if response.tool_calls:

        tool_call = response.tool_calls[0]

        tool_name = tool_call["name"]

        arguments = tool_call["args"]


        # Available tools
        available_tools = {

            "calculate": tool_functions.calculate,

            "get_weather": tool_functions.get_weather,
        }


        # Select tool dynamically
        selected_tool = available_tools[tool_name]


        # Execute tool
        result = selected_tool.invoke(arguments)

        # =========================
        # ADD TOOL FLOW TO MESSAGES
        # =========================

        # Add assistant tool-call message
        messages.append(response)


        # Add tool result message
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call["id"],
            "content": json.dumps(result)
        })


        # =========================
        # SECOND LLM CALL
        # =========================

        final_response = model_with_tools.invoke(messages)


        # Print natural response
        print(f"Assistant: {final_response.content}")


        # Save final assistant response ONLY
        chat_history.append({
            "role": "assistant",
            "content": final_response.content
        })


    # =========================
    # NORMAL CHAT FLOW
    # =========================

    else:

        print(f"Assistant: {response.content}")

        chat_history.append({
            "role": "assistant",
            "content": response.content
        })


    # =========================
    # SAVE MEMORY
    # =========================

    save_history(chat_history)

