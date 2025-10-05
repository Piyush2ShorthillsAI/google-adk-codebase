from google.adk.agents import Agent
from google.adk.tools import google_search
from datetime import datetime
# def get_current_time() -> dict:
#     """
#     Get the current time in the format YYYY-MM-DD HH:MM:SS
#     """
#     return {
#         "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
#     }

"""
concept 1
adk in just above function interperet return as dict {"result": "hello"} by default"""

# def get_current_time() -> str:
#     """
#     Get the current time in the format YYYY-MM-DD HH:MM:SS
#     """
#     return "hello"
"""
concept 2

default values will not work for adk in function parameters
see below commented code format: str = "%Y-%m-%d %H:%M:%S"
"""
# wrong way
# def get_current_time(format: str  = "%Y-%m-%d %H:%M:%S") -> dict:
#     """
#     Get the current time in the format YYYY-MM-DD HH:MM:SS
#     """
#     return {
#         "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
#     }
# right way
# def get_current_time(format: str) -> dict:
#     """
#     Get the current time in the format YYYY-MM-DD HH:MM:SS
#     """
#     return {
#         "current_time": datetime.now().strftime(format),
#     }
root_agent = Agent(
    name="tool_agent",
    model="gemini-2.5-pro",
    description="Tool agent",
    instruction="""
    You are a helpful assistant that can use the following tools:
    - google_search
    """,
    #  instruction="""
    # You are a helpful assistant that can use the following tools:
    # - google_search
    # """,
    tools=[google_search],
    # tools=[get_current_time],
    # tools=[google_search, get_current_time], # <--- Doesn't work
)
