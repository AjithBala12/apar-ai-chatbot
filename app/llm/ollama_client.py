import requests

from app.core.config import OLLAMA_BASE_URL, MODEL_NAME, SYSTEM_PROMPT


def generate_response(
    prompt: str,
    system_prompt: str = SYSTEM_PROMPT,
    history: list | None = None
) -> str:
    """
    Send a prompt to Ollama, with an optional system prompt and
    conversation history, and return the AI response.
    """

    url = f"{OLLAMA_BASE_URL}/api/chat"

    messages = []

    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})

    if history:
        messages.extend(history)

    messages.append({"role": "user", "content": prompt})

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False
    }

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        answer = result["message"]["content"]

        return answer

    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Cannot connect to Ollama. Check whether Ollama is running."
        )

    except requests.exceptions.Timeout:
        raise RuntimeError(
            "Ollama took too long to respond. Please try again."
        )

    except requests.exceptions.HTTPError as error:
        raise RuntimeError(
            f"Ollama returned an HTTP error: {error}"
        ) from error

    except (ValueError, KeyError, TypeError) as error:
        raise RuntimeError(
            f"Unexpected response received from Ollama: {error}"
        ) from error