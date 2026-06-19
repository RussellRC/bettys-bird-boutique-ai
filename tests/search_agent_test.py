import asyncio
import os
import sys
import unittest

from dotenv import load_dotenv
from google.adk.runners import InMemoryRunner

from search_agent import search_with_grounding_agent

# Add the solution directory to sys.path so we can import from it
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'solution')))

# Load environment variables using load_dotenv
env_file = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'solution', '.env'))
load_dotenv(env_file)



class TestSearchWithGrounding(unittest.TestCase):

    def test_search_agent(self):
        user_query = "Do all humming birds migrate?"

        runner = InMemoryRunner(agent=search_with_grounding_agent)
        response_events = asyncio.run(runner.run_debug(user_messages=user_query))
        self.assertGreater(len(response_events), 0)

        final_response_event = None
        for event in response_events:
            if event.is_final_response():
                final_response_event = event

        if not final_response_event:
            self.fail("No final response found")
        else:
            self.assertTrue(final_response_event.content.parts[0].text)
            self.assertIsNotNone(final_response_event.grounding_metadata)


if __name__ == '__main__':
    unittest.main()
