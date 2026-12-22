import unittest
from agent import Agent
class Tests(unittest.TestCase):
    def test_approval(self):
        a=Agent()
        a.register("add",lambda x,y:x+y)
        with self.assertRaises(PermissionError):
            a.execute("add",{"x":1,"y":2})
        self.assertEqual(a.execute("add",{"x":1,"y":2},lambda n,args:True),3)
