## LLM Gateway
- Responses can be received through an API for just about any LLM using python requests. However, the JSON structure of the messages that you send to each LLM can vary.
- **The Goal:**  Create a function called "generate" that takes a single JSON strucutre, an LLM model name, and returns a response from that model.
- This will be useful for getting multiple LLMs to respond within the same program (LLM vs. LLM in chess).
```python
def generate(provider, model, messages, max_tokens=constants.DEFAULT_MAX_TOKENS):...

```
## JSON Structures for Payloads
### Open AI
I'm trying to use the formatting in messages as a user input to be transformed to fit the payloads for other LLMs in the LLM Gateway.
```python
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": model,
        "messages": messages,
        "max_completion_tokens": max_tokens
    }
    messages = [
    {"role": "system", "content": "Response length is a single integer."},
    {"role": "user", "content": "How much wood would a woodchuck chuck if a woodchuck could chuck wood?"}
    ]
```
### Anthropic
```python
    headers = {
        "x-api-key": api_key,
        "Constant-Type": "application/json",
        "Anthropic-Version": constants.ANTHROPIC_VERSION
    }
    payload = {
        "model": model,
        "messages": non_system_messages,
        "max_tokens": max_tokens,
        "system": system_messages
    }
```
### Gemini
Currently working on this one.
```python
   headers = {
        "x-goog-api-key": constants.GEMINI_API_KEY,
        "Content-Type": "application/json"
    }
   payload = {
        "model": model,
        "content": messages
    }
```
## References

Anna Strahl, Dataquest. “Build an LLM Gateway in Python | Connect OpenAI and Anthropic with One Function.” YouTube, 24 Apr. 2026, [www.youtube.com/watch?v=yc4oDNKEfQQ](www.youtube.com/watch?v=yc4oDNKEfQQ). Accessed 30 June 2026.
