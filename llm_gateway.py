import constants
import os
import requests

class LLMGatewayError(Exception):
    pass

def generate(provider, model, messages, max_tokens=constants.DEFAULT_MAX_TOKENS):
    """Generate text through select LLM providers.
    param provider: Provider name.
    param model: 
    """
    provider = provider.lower().strip()
    if provider == "openai":
        text = _call_openai(model, messages, max_tokens)
    elif provider == "anthropic":
        text = _call_anthropic(model, messages, max_tokens)
    elif provider == "gemini":
        text = _call_gemini(model, messages, max_tokens)
    else:
        raise LLMGatewayError(f"Unsupported provider: {provider}")
    
    return {"provider": provider, "model": model, "text": text}

def _seperate_system(messages):
    # system text (character/style) seperate
    system_text = None
    non_system_messages = []

    for msg in messages:
        if msg.get("role") == "system":
            system_text = msg.get("content")
        else:
            non_system_messages.append(msg)

    return system_text, non_system_messages

# "_" = don't call function from outside the program
def _call_openai(model, messages, max_tokens):
    api_key = constants.OPENAI_API_KEY

    if not api_key:
        raise LLMGatewayError("OPEN_AI_KEY variable not set in constants.py")
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": messages,
        "max_completion_tokens": max_tokens
    }

    response = requests.post(constants.OPENAI_URL, headers=headers, json=payload, timeout=constants.DEFAULT_TIMEOUT)
    
    if response.status_code != 200:
        raise LLMGatewayError(f"OpenAI API request failed with status code {response.status_code}: {response.text}")
    
    data = response.json()
    choices = data.get("choices",[])
    content = choices[0].get("message",{}).get("content") if choices else None

    return content

def _call_anthropic(model, messages, max_tokens):
    api_key = constants.ANTHROPIC_API_KEY

    if not api_key:
        raise LLMGatewayError("ANTHROPIC_API_KEY variable not set in constants.py")

    headers = {
        "x-api-key": api_key,
        "Constant-Type": "application/json",
        "Anthropic-Version": constants.ANTHROPIC_VERSION
    }

    system_text, non_system_messages = _seperate_system(messages)

    payload = {
        "model": model,
        "messages": non_system_messages,
        "max_tokens": max_tokens
    }

    if system_text:
        payload["system"] = system_text

    response = requests.post(constants.ANTHROPIC_URL, headers=headers, json=payload, timeout=constants.DEFAULT_TIMEOUT)

    if response.status_code != 200:
        raise LLMGatewayError(f"Anthropic API request failed with status code {response.status_code}: {response.text}")

    data = response.json()
    content = data.get("content",[])
    text_block = next((block for block in content if block.get("type") == "text"), None)
    return text_block.get("text") if text_block else None

def _call_gemini(model, messages, max_tokens):
    api_key = constants.GEMINI_API_KEY

    if not api_key:
        raise LLMGatewayError("GEMINI_API_KEY variable not set in constants.py")
    
    headers = {
        "x-goog-api-key": constants.GEMINI_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "content": messages
    }

    response = requests.post(constants.GEMINI_URL, headers=headers, json=payload)

    if response.status_code != 200:
        raise LLMGatewayError(f"Gemini API request failed with status code {response.status_code}: {response.text}")

    data = response.json()

    # Parse out the text response
    return data["candidates"][0]["content"]["parts"][0]["text"]

# _call_openai(model=constants.GEMINI_MODEL, messages=["Should I do it? Just answer yes or no."], max_tokens=300)