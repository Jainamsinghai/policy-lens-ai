import re


def extract_numbers(text):

    return re.findall(r"\d+", text)


def detect_changes(old_text, new_text):

    changes = []

    old_numbers = extract_numbers(old_text)
    new_numbers = extract_numbers(new_text)

    if old_numbers and new_numbers:

        for old, new in zip(old_numbers, new_numbers):

            if old != new:

                changes.append(
                    f"Value changed from {old} to {new}"
                )

    return changes


def generate_analysis(old_text, new_text, similarity):

    changes = detect_changes(
        old_text,
        new_text
    )

    analysis = []

    if changes:

        analysis.append(
            "### Key Changes"
        )

        for change in changes:
            analysis.append(
                f"• {change}"
            )

    if similarity < 0.70:

        risk = "🔴 High"

        analysis.append(
            "\n### Impact"
        )

        analysis.append(
            "• Significant policy modification detected."
        )

        analysis.append(
            "• Security and compliance review recommended."
        )

    elif similarity < 0.90:

        risk = "🟡 Medium"

        analysis.append(
            "\n### Impact"
        )

        analysis.append(
            "• Moderate policy updates identified."
        )

    else:

        risk = "🟢 Low"

        analysis.append(
            "\n### Impact"
        )

        analysis.append(
            "• Minimal policy changes."
        )

    return risk, "\n".join(analysis)


def impact_agent(state):

    impacts = []

    for item in state["semantic_results"]:

        risk, analysis = generate_analysis(
            item["old"],
            item["new"],
            item["similarity"]
        )

        impacts.append(
            {
                "risk": risk,
                "similarity": item["similarity"],
                "analysis": analysis,
                "old": item["old"],
                "new": item["new"]
            }
        )

    state["impact_results"] = impacts

    return state