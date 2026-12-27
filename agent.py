"""Minimal explicit-approval tool dispatcher; no model provider required."""
from copy import deepcopy

class Agent:
    def __init__(self):
        self.tools = {}
    def register(self, name, function, requires_approval=True):
        if not isinstance(name, str) or not name or not callable(function) or type(requires_approval) is not bool:
            raise ValueError("Invalid tool registration")
        if name in self.tools:
            raise ValueError("Duplicate tool")
        self.tools[name] = (function, requires_approval)
    def execute(self, name, arguments, approve=None):
        if not isinstance(arguments, dict):
            raise ValueError("Tool arguments must be an object")
        arguments = deepcopy(arguments)
        if name not in self.tools:
            raise ValueError("Unknown tool")
        function, required = self.tools[name]
        if required and (approve is None or approve(name, deepcopy(arguments)) is not True):
            raise PermissionError("Tool execution not approved")
        return function(**arguments)
