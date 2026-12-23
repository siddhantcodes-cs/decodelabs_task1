"""Basic tests for Nova's predefined response rules."""

import unittest
from chatbot import get_response


class ChatbotTests(unittest.TestCase):
    def test_greeting(self):
        self.assertTrue(get_response("hello"))

    def test_ai_topic(self):
        self.assertIn("Artificial Intelligence", get_response("What is AI?"))

    def test_python_topic(self):
        self.assertIn("Python", get_response("Tell me about Python"))

    def test_thanks(self):
        self.assertIn(get_response("thank you"), ["You're welcome!", "No problem!", "Happy to help!"])

    def test_unknown_input_has_response(self):
        self.assertTrue(get_response("something completely unknown"))


if __name__ == "__main__":
    unittest.main()
