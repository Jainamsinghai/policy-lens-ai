import difflib

def structural_diff_agent(state):

    results = []

    for pair in state["section_pairs"]:

        diff = list(
            difflib.ndiff(
                pair["old"].splitlines(),
                pair["new"].splitlines()
            )
        )

        results.append(diff)

    state["structural_diff"] = results

    return state