"""VERSION 1 (baseline): one plain prompt, nothing clever.

The whole story so far is simply pasted in each time. This is the weak
starting point that Versions 2 and 3 will be compared against.
"""


def _facts_text(facts):
    return " ".join(line.strip() for line in facts.splitlines() if line.strip())


def build_messages(inputs, passages, action):
    genre, length = inputs["genre"], inputs["length"]
    world = (f"Characters: {inputs['characters']}\n"
             f"Setting: {inputs['setting']}\n"
             f"World details: {_facts_text(inputs['facts'])}")
    if not passages:
        prompt = (f"Write a {genre} story of about {length} words.\n{world}\n"
                  f"The story begins like this: {action}")
    else:
        history = "\n\n".join(passages)
        prompt = (f"Here is a {genre} story so far.\n{world}\n\n{history}\n\n"
                  f"Continue the story in about {length} words. What happens next: {action}")
    return [{"role": "user", "content": prompt}]
