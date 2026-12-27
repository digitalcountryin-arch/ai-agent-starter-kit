"""Bounded agent loop with an injected model adapter and explicit tool approval."""
from actions import validate_action

def run(agent, model, prompt, approve=None, max_steps=5):
    if type(max_steps) is not int or not 1 <= max_steps <= 20:
        raise ValueError("max_steps must be between 1 and 20")
    messages = [{"role": "user", "content": prompt}]
    for _ in range(max_steps):
        action = validate_action(model(tuple(dict(m) for m in messages)))
        if action.get("type") == "final":
            return action["content"]
        if action.get("type") != "tool":
            raise ValueError("Unknown action type")
        name = action["name"]
        args = action["arguments"]
        if not isinstance(args, dict):
            raise ValueError("Tool arguments must be an object")
        result = agent.execute(name, args, approve)
        messages.append({"role": "assistant", "content": repr(action)})
        messages.append({"role": "tool", "content": str(result)})
    raise RuntimeError("Step limit reached")
