import unittest
from types import SimpleNamespace
from unittest.mock import Mock
from openai_adapter import OpenAIAdapter
class AdapterTests(unittest.TestCase):
    def test_mock_response(self):
        client=Mock()
        client.responses.create.return_value=SimpleNamespace(output_text='{"type":"final","content":"hello"}')
        self.assertEqual(OpenAIAdapter("test-model",client)([])["content"],"hello")
    def test_invalid(self):
        client=Mock()
        client.responses.create.return_value=SimpleNamespace(output_text='[]')
        with self.assertRaises(ValueError):
            OpenAIAdapter("test-model",client)([])
