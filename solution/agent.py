import os
from datetime import datetime

from dotenv import load_dotenv
from google.adk import Agent
from google.adk.sessions import InMemorySessionService
from google.adk.tools import AgentTool
from google.genai.types import GenerateContentConfig, HttpOptions, HttpRetryOptions
from toolbox_core import ToolboxSyncClient

from .search_agent import search_with_grounding
from .datastore import datastore_search_tool

load_dotenv()

# Configure short-term session to use the in-memory service
session_service = InMemorySessionService()

# Read the instructions from a file in the same
# directory as this agent.py file.
script_dir = os.path.dirname(os.path.abspath(__file__))
instruction_file_path = os.path.join(script_dir, "agent-prompt.txt")
with open(instruction_file_path, "r") as f:
    instruction = f.read()

# Set up the tools that we will be using for the root agent
toolbox_url = os.environ.get("TOOLBOX_URL", "http://127.0.0.1:5000")
print(f"Connecting to Toolbox at {toolbox_url}")
db_client = ToolboxSyncClient( toolbox_url )

def get_current_date():
    """
    Returns the current date and time in ISO format (e.g., '2026-12-31T11:50:00.123456'
    """
    return datetime.now().isoformat()

def get_current_day_of_the_week():
    """
    Returns the current day of the week, e.g., Monday, Tuesday, Wednesday, etc.
    """
    return datetime.now().strftime('%A')

tools=[
    db_client.load_tool("get_product_by_name"),
    db_client.load_tool("get_all_products"),
    datastore_search_tool,
    search_with_grounding,
    get_current_date,
    get_current_day_of_the_week
]

# Create our agent
model = "gemini-2.5-flash"

root_agent = Agent(
    name="bettys_bird_boutique_agent",
    description="An agent that answers questions about birds in general and what Betty's Bird Boutique offers.",
    instruction=instruction,
    model=model,
    tools=tools,
    generate_content_config=GenerateContentConfig(
        http_options=HttpOptions(
            retry_options=HttpRetryOptions(initial_delay=1, attempts=3),
        )
    )
)
