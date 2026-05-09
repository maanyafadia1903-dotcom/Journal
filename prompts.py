import random
from typing import Generator

DEFAULT_PROMPTS = (
    "Write about a moment today that surprised you.",
    "Describe a challenge you overcame and what you learned.",
    "What are three things you're grateful for right now?",
    "Write about someone who inspired you recently.",
    "Describe your ideal day from start to finish.",
    "What would you tell your past self from one year ago?",
    "Write about a place that makes you feel at peace.",
    "What fear have you been avoiding, and why?",
    "Describe a small win you haven't celebrated enough.",
    "What does success look like to you today — not in five years, today?",
    "Write about the last time you laughed uncontrollably.",
    "If you could master one skill instantly, what would it be and why?",
)

def prompt_generator(prompts_list : tuple = DEFAULT_PROMPTS) -> Generator[str, None, None]:
    """Yields a random prompt from the list each time it's called."""
    shuffled = list(prompts_list)
    while True:
       random.shuffle(shuffled)
       for prompt in shuffled:
           yield prompt # we dont use random.choice(shuffled) --> as it can have repeated prompts