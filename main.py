from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import json
# from tool_schemas import tools
import tools as tool_functions

load_dotenv()

client = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY")
)

model_with_tools = client.bind_tools(tool_functions.tools)

while True:
    if os.path.exists("chat_history.json"):

        with open("chat_history.json", "r", encoding="utf-8") as file:
            chat_history = json.load(file)

    else:

        chat_history = []

    User = input("User: ")



    if User.strip().lower() in ['exit', 'quit', 'bye']:
        break
    
    chat_history.append({
    "role": "user",
    "content": User
    })
    # message = [
    #     {
    #         "role":"user",
    #         "content": User 
    #     }
    # ]

    response = model_with_tools.invoke(chat_history)

    if response.tool_calls:

        tool_call = response.tool_calls[0]

        tool_name = tool_call["name"]
        arguments = tool_call["args"]

        available_tools = {
            "calculate": tool_functions.calculate,
            "get_weather": tool_functions.get_weather,
        }

        selected_tool = available_tools[tool_name]

        result = selected_tool(**arguments)
        # chat_history = { "user": User ,
        #                 "assistant": response.content,
        #                 "tool_called": tool_name, 
        #                 "tool_result": result }

        chat_history.append({
            "role": "assistant",
            "content": f"Tool called: {tool_name}"
        })

        chat_history.append({
            "role": "tool",
            "content": str(result)
        })

        print(result)
        with open("chat_history.json", "w", encoding="utf-8") as file:
            json.dump(chat_history, file, indent=2) 

    else:
        chat_history.append({
    "role": "assistant",
    "content": response.content
    })
        print(f"Assistant: {response.content}")


    with open("chat_history.json", "w", encoding="utf-8") as file:

        json.dump(chat_history, file, indent=2)

   

     




