def mapping_agent(state):

    pairs = []

    min_len = min(
        len(state["legacy_sections"]),
        len(state["modern_sections"])
    )

    for i in range(min_len):

        pairs.append({
            "old": state["legacy_sections"][i],
            "new": state["modern_sections"][i]
        })

    state["section_pairs"] = pairs

    return state