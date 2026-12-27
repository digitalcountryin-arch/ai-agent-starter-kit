# Usage

Run `python -m examples.offline_agent` from the root on Python 3.10+.

A model callable receives a tuple of message dictionaries with role/content and
returns either:

```json
{"type":"tool","name":"word_count","arguments":{"text":"hello world"}}
```

or:

```json
{"type":"final","content":"Two words"}
```

Register trusted callables with `Agent.register(name, function)`; then use
`run(agent, model, prompt, approve=approval_callback, max_steps=5)`. The callback
receives the tool name and a deep copy of the proposed arguments and must return
True to permit execution. Use an actual human confirmation or a narrowly scoped
trusted policy. Setting requires_approval=False bypasses approval and is suitable
only for safe, read-only trusted tools.

Errors propagate to the caller; do not automatically repeat side-effecting
tools. Tools run synchronously, with no sandbox or per-tool timeout. Set timeouts
in your own network tools. Treat model responses and tool results as untrusted.
