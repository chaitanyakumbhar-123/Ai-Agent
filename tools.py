# from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain.tools import tool
import os
import json
import requests

load_dotenv()

@tool
def calculate(num_1: float, num_2: float, operation: str):
    """
    Useful for solving mathematical operations like:
    addition, subtraction, multiplication, division.
    Only use when operation is clearly specified.
    If operation is unclear, ask the user for clarification.
    """

    num_1 = float(num_1)
    num_2 = float(num_2)

    operation = operation.lower()

    if operation in ("+", "addition", "add", "sum"):
        return num_1 + num_2
    elif operation in ("-", "subtract", "subtraction", "minus"):
        return num_1 - num_2
    elif operation in ("*", "x", "multiply", "multiplication", "times"):
        return num_1 * num_2
    elif operation in ("/", "divide", "division"):
        return num_1/num_2
    else:
        return "Pls enter valid operation like sum, subtract, multiply, divide."
    

@tool
def get_weather(city:str):

    '''
    Get current weather information for a city.
    '''

    api_key = os.getenv("WEATHER_API_KEY")

    url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"

    response = requests.get(url)

    data = response.json()

    return {

        "city": data["location"]["name"],

        "temperature": data["current"]["temp_c"],

        "condition": data["current"]["condition"]["text"],

        "humidity": data["current"]["humidity"]

    }

    
    



# tools = [
#     {
#         "type": "function",
#         "function": {
#             "name": "get_weather",
#             "description": "Get weather for a city if ask specifically.",
#             "parameters": {
#                 "type": "object",
#                 "properties": {
#                     "city": {
#                         "type": "string"
#                     }
#                 },
#                 "required": ["city"]
#             }
#         }
#     },

#     {
#         "type": "function",
#         "function": {
#             "name": "calculate",
#             "description": "calculate the numbers by performing given algebric operation",
#             "parameters": {
#                 "type": "object",
#                 "properties": {
#                     "num_1":{
#                         "type": "number"
#                     },
#                     "num_2": {
#                         "type": "number"
#                     },
#                     "operation": {
#                         "type": "string"
#                     }
#                 },
#                 "required": ["num_1", "num_2", "operation"]
#             }
#         }
#     }
# ]
