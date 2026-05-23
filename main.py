from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import sqlite3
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

# Created Database

conn = sqlite3.connect("memory.db")

cursor = conn.cursor()

#Creating Table

cursor.execute("""
CREATE TABLE IF NOT EXISTS chat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT NOT NULL,
    content TEXT NOT NULL
)

""")

conn.commit()

def save_message(role,content):

    cursor.execute(
        "INSERT INTO chat_history (role, content) VALUES (?, ?)",
    (role,content)
    )

    conn.commit()

def load_history(limit=6):

    cursor.execute(
        "SELECT role, content FROM chat_history ORDER BY ID DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()

    rows.reverse()
    
    return[
        {
            "role": row[0],
            "content": row[1]
        }
        for row in rows
    ]

def extract_text(content):

    if isinstance(content, list):

        return content[0]["text"]

    return str(content)
# def save_history(chat_history):

#     with open("chat_history.json", "w", encoding="utf-8") as file:

#         json.dump(chat_history, file, indent=2) 


while True:

    # chat_history = load_history()  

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
                    - Never output raw JSON or structured blocks or list to user."""
    })

    # Previous memory
    messages.extend(load_history(limit=6))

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
    save_message("user", User)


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
        save_message("assistant", final_response.content)


    # =========================
    # NORMAL CHAT FLOW
    # =========================

    else:

        assistant_text = extract_text(response.content)

        print(f"Assistant: {assistant_text}")

        save_message("assistant", assistant_text)

    # =========================
    # SAVE MEMORY
    # =========================

    # save_history(chat_history)

