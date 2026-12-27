"""Validate model actions before any tool dispatch."""
def validate_action(action):
    if not isinstance(action, dict):
        raise ValueError("Model action must be an object")
    kind = action.get("type")
    if kind == "final":
        if not isinstance(action.get("content"), str):
            raise ValueError("Final content must be a string")
    elif kind == "tool":
        if not isinstance(action.get("name"), str) or not action["name"]:
            raise ValueError("Tool name must be a nonempty string")
        if not isinstance(action.get("arguments"), dict):
            raise ValueError("Tool arguments must be an object")
    else:
        raise ValueError("Unknown action type")
    return action
