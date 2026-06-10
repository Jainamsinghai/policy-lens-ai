from typing import TypedDict

class ComparisonState(TypedDict):

    legacy_text: str
    modern_text: str

    legacy_sections: list
    modern_sections: list

    structural_diff: list

    semantic_results: list

    impact_results: list

    executive_summary: str