from core.ollama_client import generate as _ollama_generate


def summary_agent(state):

    total = len(state["impact_results"])

    high = sum(
        1
        for x in state["impact_results"]
        if "High" in x["risk"]
    )

    medium = sum(
        1
        for x in state["impact_results"]
        if "Medium" in x["risk"]
    )

    low = sum(
        1
        for x in state["impact_results"]
        if "Low" in x["risk"]
    )

    prompt = f"""
You are a Policy Compliance Analyst.

Analyze the following results:

Total Sections Compared: {total}
High Risk Changes: {high}
Medium Risk Changes: {medium}
Low Risk Changes: {low}

Generate:

1. Executive Summary
2. Key Findings
3. Recommended Actions

Keep the response concise and professional.
"""

    try:

        summary = _ollama_generate(
            prompt,
            model="phi3:mini"
        )

        state["executive_summary"] = summary

    except Exception:

        state["executive_summary"] = f"""
## Executive Summary

Total Sections Compared: {total}

High Risk Changes: {high}
Medium Risk Changes: {medium}
Low Risk Changes: {low}

## Recommended Action

Review all High Risk sections before approving policy rollout.
"""

    return state