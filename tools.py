from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import json

load_dotenv()


def calculate(num_1,num_2,operation ):
    if operation in ("+", "addition", "add", "sum"):
        return num_1 + num_2
    elif operation in ("-", "subtract", "subtraction", "minus"):
        return num_1 - num_2
    elif operation in ("*", "x", "multiply", "multiplication", "times"):
        return num_1 * num_2
    elif operation in ("/", "divide", "division"):
        return num_1/num_2
    else:
        return "PLs enter valid operation like sum, subtract, multiply, divide."
    


def get_weather(city):
    return f"The weather in {city} is 28°C"



tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather for a city if ask specifically.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string"
                    }
                },
                "required": ["city"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "calculate the numbers by performing given algebric operation",
            "parameters": {
                "type": "object",
                "properties": {
                    "num_1":{
                        "type": "number"
                    },
                    "num_2": {
                        "type": "number"
                    },
                    "operation": {
                        "type": "string"
                    }
                },
                "required": ["num_1", "num_2", "operation"]
            }
        }
    }
]
