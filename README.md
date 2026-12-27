# ai-agent-starter-kit

[![Tests](https://github.com/digitalcountryin-arch/ai-agent-starter-kit/actions/workflows/tests.yml/badge.svg)](https://github.com/digitalcountryin-arch/ai-agent-starter-kit/actions/workflows/tests.yml)

Dispatch registered Python tools with explicit human approval.

## Status
Early experimental prototype by Digital Country.

## Usage
Import Agent from agent.py. Register trusted functions only. Optional model integration is available; no persistent memory or sandbox.

## Tests
Run `python -m unittest discover -v` from the repository root.

## Contributing
Submit reproducible issues and tested pull requests. Never include client data or secrets.

## License
See LICENSE.

## Model adapter

See PROVIDER.md for optional OpenAI integration and runner.py for bounded orchestration. Mock tests do not verify live API compatibility. No sandbox or persistent memory is included.

## Offline quick start

Python 3.10+; no extra packages, API keys, or network access are required.

```sh
python -m examples.offline_agent
python -m unittest discover -v
```

The example prints `Word count: 4`. The runner accepts a callable that returns
one structured action per step. The agent dispatches only explicitly registered
tools. Approval is required by default; only the literal boolean True authorizes
the proposed invocation, and changes to the approval copy cannot alter arguments.

## Architecture and integration

`runner.run` → model adapter → validated action → registered tool + approval →
tool result → next model call. A final action returns text; the step limit (1–20,
default 5) stops unfinished loops. Invalid actions, denied calls, provider and
tool errors stop execution rather than silently retrying side effects.

See [USAGE.md](USAGE.md) for action format, [PROVIDER.md](PROVIDER.md) for optional
paid-provider setup, and [SECURITY.md](SECURITY.md) for trust boundaries.
All automated provider tests inject a mock client; they consume no API credits.
