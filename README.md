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
