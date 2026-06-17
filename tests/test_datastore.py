import unittest
import os
import sys
from dotenv import load_dotenv

# Add the solution directory to sys.path so we can import from it
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'solution')))

# Load environment variables using load_dotenv
env_file = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'solution', '.env'))
load_dotenv(env_file)

from datastore import datastore_search_tool


class TestDatastore(unittest.TestCase):

    def test_get_store_hours_success(self):
        # Simulate a user query about store hours
        user_query = "What are your store hours?"

        # Note: This will still fail if the actual Google Cloud services are not reachable,
        # but we have now addressed the requirement of loading environment variables.
        try:
            results = datastore_search_tool(user_query)
            self.assertIsNotNone(results, "Results is empty or None")
            self.assertNotEqual(results, "No results found.", "No results found")
            self.assertFalse("A problem occurred" in results, "A problem occurred")
        except Exception as e:
            self.fail(f"datastore_search_tool raised {type(e).__name__} unexpectedly! error: {e}")

if __name__ == '__main__':
    unittest.main()
