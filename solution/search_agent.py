import os

from google.adk import Agent
from google.adk.tools import google_search
from google.genai.types import GenerateContentConfig, HttpOptions, HttpRetryOptions

# Definition of an agent tool that accesses Grounding with Google Search

# Read the instructions from a file in the same
# directory as this file.
script_dir = os.path.dirname(os.path.abspath(__file__))
instruction_file_path = os.path.join(script_dir, "search-prompt.txt")
with open(instruction_file_path, "r") as f:
    instruction = f.read()

# TODO: Implement
model = "gemini-2.5-flash"

tools = [
    google_search
]

web_search_agent = Agent(
    name="web_search_agent",
    description="An agent that can search the web for bird information.",
    instruction=instruction,
    model=model,
    tools=tools,
    generate_content_config=GenerateContentConfig(
        http_options=HttpOptions(
            retry_options=HttpRetryOptions(initial_delay=1, attempts=3),
        )
    )
)
