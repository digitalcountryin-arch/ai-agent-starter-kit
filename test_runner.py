import unittest
from agent import Agent
from runner import run

class RunnerTests(unittest.TestCase):
    def test_final(self):
        self.assertEqual(run(Agent(), lambda m: {"type":"final","content":"ok"}, "hello"), "ok")
    def test_tool(self):
        agent = Agent()
        agent.register("add", lambda x,y:x+y)
        actions = iter([{"type":"tool","name":"add","arguments":{"x":1,"y":2}},{"type":"final","content":"done"}])
        self.assertEqual(run(agent,lambda m:next(actions),"add",lambda n,a:True),"done")
    def test_limit(self):
        agent = Agent()
        agent.register("noop",lambda:None,requires_approval=False)
        with self.assertRaises(RuntimeError):
            run(agent,lambda m:{"type":"tool","name":"noop","arguments":{}},"test",max_steps=1)
