 # Optional OpenAI adapter

Install the OpenAI Python SDK (`pip install openai`) and set OPENAI_API_KEY in your environment. Never commit keys. Instantiate `OpenAIAdapter(model="YOUR_AVAILABLE_MODEL")` and pass it as the model callable to `runner.run`. Explicitly describe permitted tools and retain human approval. Model output is untrusted; the dispatcher is not a sandbox. Messages are sent to the provider, so do not include secrets or private data without authorization. API usage may incur charges. Tests use a mock client; live API compatibility has not been verified.

The adapter defaults to a 30-second SDK timeout and one SDK retry when it creates
its own client. Injected clients control their own settings. The runner never
retries tool execution. To test the adapter without a key, inject a fake client
with a responses.create method returning an object with output_text, as in
test_integration.py. Real provider calls are optional and not necessary for CI.
