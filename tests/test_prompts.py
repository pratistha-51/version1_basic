from prompts import build_messages

INPUTS = {"genre": "Fantasy", "characters": "Mira (dead)", "setting": "A harbour",
          "facts": "Iron cannot cross water.\nThe bell rings at dawn.", "length": 200}


def test_first_prompt_has_action_and_facts():
    msgs = build_messages(INPUTS, [], "I open the door.")
    assert len(msgs) == 1 and msgs[0]["role"] == "user"
    assert "I open the door." in msgs[0]["content"]
    assert "Iron cannot cross water. The bell rings at dawn." in msgs[0]["content"]


def test_continue_prompt_contains_history():
    msgs = build_messages(INPUTS, ["Part one text."], "I run.")
    assert "Part one text." in msgs[0]["content"]
