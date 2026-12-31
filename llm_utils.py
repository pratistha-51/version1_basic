"""Talks to the local AI model through Ollama."""
import time
import ollama
from config import MODEL


def generate(messages, temperature=0.8, length_words=200):
    """Send messages to the model. Returns (story_text, seconds_taken)."""
    start = time.time()
    response = ollama.chat(
        model=MODEL,
        messages=messages,
        options={"temperature": temperature, "num_predict": int(length_words * 2)},
    )
    seconds = round(time.time() - start, 2)
    return response["message"]["content"].strip(), seconds
