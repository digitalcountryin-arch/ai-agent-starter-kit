import json
import unittest
from types import SimpleNamespace
from unittest.mock import Mock
from agent import Agent
from runner import run
from openai_adapter import OpenAIAdapter

class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.client = Mock()
        self.model = OpenAIAdapter("offline-test", self.client)
        self.agent = Agent()
        self.tool = Mock(return_value=42)
        self.agent.register("calculate", self.tool)

    def responses(self, *actions):
        self.client.responses.create.side_effect = [
            SimpleNamespace(output_text=json.dumps(a)) for a in actions
        ]

    def test_end_to_end(self):
        self.responses({"type":"tool","name":"calculate","arguments":{"x":21}},
                       {"type":"final","content":"42"})
        approval = Mock(return_value=True)
        self.assertEqual(run(self.agent,self.model,"Calculate",approval),"42")
        approval.assert_called_once_with("calculate",{"x":21})
        self.tool.assert_called_once_with(x=21)
        messages = json.loads(self.client.responses.create.call_args.kwargs["input"])
        self.assertEqual(messages[-1],{"role":"tool","content":"42"})
        self.assertEqual(self.client.responses.create.call_count,2)

    def test_denied_stops(self):
        self.responses({"type":"tool","name":"calculate","arguments":{}})
        with self.assertRaises(PermissionError):
            run(self.agent,self.model,"Calculate",lambda *_:False)
        self.tool.assert_not_called()
        self.assertEqual(self.client.responses.create.call_count,1)

    def test_unknown_tool(self):
        self.responses({"type":"tool","name":"unknown","arguments":{}})
        with self.assertRaises(ValueError):
            run(self.agent,self.model,"prompt",lambda *_:True)
        self.tool.assert_not_called()

    def test_invalid_action(self):
        for data in (None, [], {"type":"final"}, {"type":"tool","name":"calculate","arguments":[]},
                     {"type":"tool","arguments":{}}, {"type":"final","content":7}):
            with self.subTest(data=data):
                self.responses(data)
                with self.assertRaises(ValueError):
                    run(self.agent,self.model,"prompt",lambda *_:True)
        self.tool.assert_not_called()

    def test_provider_error_propagates_without_dispatch(self):
        self.client.responses.create.side_effect = TimeoutError("offline timeout")
        with self.assertRaises(TimeoutError):
            run(self.agent,self.model,"prompt",lambda *_:True)
        self.tool.assert_not_called()

    def test_tool_error_is_not_retried(self):
        self.responses({"type":"tool","name":"calculate","arguments":{}})
        self.tool.side_effect = RuntimeError("failure")
        with self.assertRaises(RuntimeError):
            run(self.agent,self.model,"prompt",lambda *_:True)
        self.tool.assert_called_once()

    def test_step_limit_and_strict_boolean(self):
        self.responses({"type":"tool","name":"calculate","arguments":{}})
        with self.assertRaises(RuntimeError):
            run(self.agent,self.model,"prompt",lambda *_:True,max_steps=1)
        with self.assertRaises(ValueError):
            run(self.agent,self.model,"prompt",max_steps=True)

    def test_non_boolean_approval(self):
        self.responses({"type":"tool","name":"calculate","arguments":{}})
        with self.assertRaises(PermissionError):
            run(self.agent,self.model,"prompt",lambda *_:1)
        self.tool.assert_not_called()
