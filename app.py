import streamlit as st

from services.pdf_service import extract_text
from core.orchestrator import run_pipeline

# ----------------------------------------
# PAGE CONFIG
# ----------------------------------------

st.set_page_config(
    page_title="PolicyLens AI",
    page_icon="📄",
    layout="wide"
)

# ----------------------------------------
# CUSTOM CSS
# ----------------------------------------

st.markdown(
    """
    <style>

    .main {
        background-color: #f7f9fc;
    }

    div[data-testid="metric-container"] {
        background-color: white;
        padding: 15px;
        border-radius: 12px;
        box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ----------------------------------------
# HEADER
# ----------------------------------------

st.title("📄 PolicyLens AI")

st.success(
    "🤖 AI Powered Policy Comparison Engine"
)

st.markdown(
    """
### Governance • Risk • Compliance

Upload two policy documents and receive:

✅ Semantic Comparison

✅ Change Detection

✅ Risk Assessment

✅ Impact Analysis

✅ Executive Summary
"""
)

# ----------------------------------------
# FILE UPLOADS
# ----------------------------------------

col1, col2 = st.columns(2)

with col1:
    legacy_pdf = st.file_uploader(
        "📂 Upload Legacy Policy",
        type=["pdf"]
    )

with col2:
    modern_pdf = st.file_uploader(
        "📂 Upload Modern Policy",
        type=["pdf"]
    )

# ----------------------------------------
# COMPARE BUTTON
# ----------------------------------------

if st.button(
    "🚀 Compare Policies",
    use_container_width=True
):

    if not legacy_pdf or not modern_pdf:

        st.error(
            "Please upload both policy PDFs."
        )

        st.stop()

    with st.spinner(
        "Analyzing policies..."
    ):

        state = {
            "legacy_text": extract_text(
                legacy_pdf
            ),
            "modern_text": extract_text(
                modern_pdf
            )
        }

        result = run_pipeline(
            state
        )

    semantic_results = result.get(
        "semantic_results",
        []
    )

    impact_results = result.get(
        "impact_results",
        []
    )

    total_sections = len(
        semantic_results
    )

    changed_sections = len([
        item
        for item in semantic_results
        if item["similarity"] < 0.95
    ])

    high_risk_sections = len([
        item
        for item in semantic_results
        if item["similarity"] < 0.80
    ])

    if total_sections > 0:

        avg_similarity = (
            sum(
                item["similarity"]
                for item in semantic_results
            )
            / total_sections
        )

    else:

        avg_similarity = 0

    compliance_score = int(
        avg_similarity * 100
    )

    # ----------------------------------------
    # TABS
    # ----------------------------------------

    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Executive Summary",
        "🔍 Change Analysis",
        "⚠️ Risk Dashboard",
        "📄 Detailed Comparison"
    ])

    # ----------------------------------------
    # TAB 1
    # ----------------------------------------

    with tab1:

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Sections Compared",
            total_sections
        )

        c2.metric(
            "Changes Found",
            changed_sections
        )

        c3.metric(
            "High Risk",
            high_risk_sections
        )

        c4.metric(
            "Compliance Score",
            f"{compliance_score}/100"
        )

        st.subheader(
            "Overall Similarity"
        )

        st.progress(
            avg_similarity
        )

        st.write(
            f"Policies are {round(avg_similarity * 100, 2)}% similar."
        )

        if avg_similarity > 0.95:

            st.success(
                "Policies are nearly identical."
            )

        elif avg_similarity > 0.80:

            st.warning(
                "Moderate policy changes detected."
            )

        else:

            st.error(
                "Significant policy changes detected."
            )

    # ----------------------------------------
    # TAB 2
    # ----------------------------------------

    with tab2:

        st.subheader(
            "Section-wise Change Analysis"
        )

        for idx, item in enumerate(
            semantic_results
        ):

            similarity = item[
                "similarity"
            ]

            if similarity > 0.90:

                st.success(
                    f"Section {idx + 1} | Similarity: {round(similarity * 100, 2)}%"
                )

            elif similarity > 0.70:

                st.warning(
                    f"Section {idx + 1} | Similarity: {round(similarity * 100, 2)}%"
                )

            else:

                st.error(
                    f"Section {idx + 1} | Similarity: {round(similarity * 100, 2)}%"
                )

    # ----------------------------------------
    # TAB 3
    # ----------------------------------------

    with tab3:

        st.subheader(
            "Risk Assessment"
        )

        if not impact_results:

            st.info(
                "No impact analysis available."
            )

        for idx, impact in enumerate(
            impact_results
        ):

            risk = impact.get(
                "risk",
                impact.get(
                    "impact",
                    "Unknown"
                )
            )

            if "Low" in str(risk):

                st.success(
                    f"Section {idx + 1} | {risk}"
                )

            elif "Medium" in str(risk):

                st.warning(
                    f"Section {idx + 1} | {risk}"
                )

            else:

                st.error(
                    f"Section {idx + 1} | {risk}"
                )

            with st.expander(
                f"View Analysis - Section {idx + 1}"
            ):

                st.metric(
                    "Similarity",
                    f"{round(impact['similarity'] * 100, 2)}%"
                )

                st.write(
                    impact
                )

    # ----------------------------------------
    # TAB 4
    # ----------------------------------------

    with tab4:

        st.subheader(
            "Detailed Comparison"
        )

        for idx, item in enumerate(
            semantic_results
        ):

            with st.expander(
                f"Section {idx + 1}"
            ):

                left, right = st.columns(
                    2
                )

                with left:

                    st.markdown(
                        "### Legacy Policy"
                    )

                    st.code(
                        item["old"]
                    )

                with right:

                    st.markdown(
                        "### Modern Policy"
                    )

                    st.code(
                        item["new"]
                    )

                st.progress(
                    item["similarity"]
                )

                st.write(
                    f"Similarity: {round(item['similarity'] * 100, 2)}%"
                )

    st.divider()

    st.success(
        "✅ Analysis Complete"
    )