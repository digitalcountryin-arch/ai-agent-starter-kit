"""Run from repository root: python -m examples.offline_agent"""
from agent import Agent
from runner import run

def main():
    agent = Agent()
    agent.register("word_count", lambda text: len(text.split()))
    def model(messages):
        if messages[-1]["role"] == "tool":
            return {"type":"final", "content":"Word count: " + messages[-1]["content"]}
        return {"type":"tool","name":"word_count","arguments":{"text":messages[0]["content"]}}
    # Explicit approval policy for this read-only example only.
    print(run(agent, model, "Digital Country builds tools",
              approve=lambda name, args: name == "word_count"))

if __name__ == "__main__":
    main()
