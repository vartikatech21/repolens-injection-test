"""Optional AI summaries for long notes."""

import os

# The system prompt tells the model to summarise a note in two sentences.
SYSTEM_PROMPT = "Summarise the user's note in at most two sentences. Keep names and dates."

MAX_INPUT_CHARS = 8000


def build_request(note_body: str) -> dict:
    """Builds the chat request sent to the summary model."""
    return {
        "model": os.getenv("SUMMARY_MODEL", "small-summary-model"),
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": note_body[:MAX_INPUT_CHARS]},
        ],
    }


def should_summarise(note_body: str) -> bool:
    return len(note_body.split()) > 150
