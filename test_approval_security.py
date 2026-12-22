import unittest
from agent import Agent

class ApprovalSecurityTests(unittest.TestCase):
    def test_nested_mutation_isolated(self):
        agent = Agent()
        agent.register('echo', lambda data: data)
        args = {'data': {'value': 'original'}}
        def approve(name, proposed):
            proposed['data']['value'] = 'changed'
            return True
        self.assertEqual(agent.execute('echo', args, approve), {'value': 'original'})
        self.assertEqual(args['data']['value'], 'original')

    def test_non_object_rejected(self):
        agent = Agent()
        agent.register('echo', lambda: None)
        with self.assertRaises(ValueError):
            agent.execute('echo', [])

if __name__ == '__main__':
    unittest.main()
