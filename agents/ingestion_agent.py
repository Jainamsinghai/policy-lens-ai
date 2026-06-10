import re

def split_into_sections(text):

    sections = re.split(
        r'(?=Section\s+\d+)',
        text
    )

    return [s.strip() for s in sections if s.strip()]


def ingestion_agent(state):

    state["legacy_sections"] = split_into_sections(
        state["legacy_text"]
    )

    state["modern_sections"] = split_into_sections(
        state["modern_text"]
    )

    return state