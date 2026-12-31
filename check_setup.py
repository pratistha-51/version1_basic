"""Run this first to check that Ollama and the model work."""
from config import MODEL
from llm_utils import generate

print(f"Testing model {MODEL} ... (the first run can take a minute)")
try:
    text, secs = generate([{"role": "user", "content": "Say hello in five words."}], 0.5, 20)
    print("SUCCESS:", text, f"({secs} s)")
except Exception as e:
    print("FAILED:", e)
    print("Fix: 1) open the Ollama app  2) run: ollama pull", MODEL)
