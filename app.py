import streamlit as st
import requests
import json

# ---------- Page Config ----------
st.set_page_config(
    page_title="Issue Insight AI",
    page_icon="🧠",
    layout="centered"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
body {
    background-color: #f7f9fc;
}
.card {
    background-color: white;
    padding: 1.5rem;
    border-radius: 12px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.06);
    margin-bottom: 1.2rem;
}
.tag {
    display: inline-block;
    padding: 6px 12px;
    border-radius: 20px;
    background-color: #eef2ff;
    color: #3730a3;
    font-size: 13px;
    margin-right: 6px;
}
.header {
    font-size: 22px;
    font-weight: 600;
    margin-bottom: 8px;
}
.subtle {
    color: #6b7280;
}
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown("## 🧠 Issue Insight AI")
st.markdown(
    "<span class='subtle'>AI-powered GitHub Issue Analysis for faster prioritization</span>",
    unsafe_allow_html=True
)
st.divider()

# ---------- Input Section ----------
repo_url = st.text_input(
    "GitHub Repository URL",
    placeholder="https://github.com/facebook/react"
)

issue_number = st.text_input(
    "Issue Number",
    placeholder="e.g. 1"
)

if st.button("🚀 Analyze Issue"):
    if not repo_url or not issue_number:
        st.warning("Please enter both repository URL and issue number.")
    else:
        with st.spinner("Thinking like an AI agent..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/analyze",
                    params={
                        "repo_url": repo_url,
                        "issue_number": int(issue_number)
                    },
                    timeout=30
                )

                analysis = response.json()["analysis"]

                st.success("Analysis Complete")

                # ---------- Summary ----------
                st.markdown(
                    f"""
                    <div class="card">
                        <div class="header">📝 Summary</div>
                        {analysis["summary"]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # ---------- Type & Priority ----------
                col1, col2 = st.columns(2)

                with col1:
                    st.markdown(
                        f"""
                        <div class="card">
                            <div class="header">📌 Issue Type</div>
                            <b>{analysis["type"].replace("_"," ").title()}</b>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                with col2:
                    st.markdown(
                        f"""
                        <div class="card">
                            <div class="header">⚡ Priority Score</div>
                            <b>{analysis["priority_score"]} / 5</b>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                # ---------- Labels ----------
                labels_html = "".join(
                    [f"<span class='tag'>{label}</span>" for label in analysis["suggested_labels"]]
                )

                st.markdown(
                    f"""
                    <div class="card">
                        <div class="header">🏷️ Suggested Labels</div>
                        {labels_html}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # ---------- Impact ----------
                st.markdown(
                    f"""
                    <div class="card">
                        <div class="header">📈 Potential Impact</div>
                        {analysis["potential_impact"]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # ---------- JSON Output ----------
                st.markdown("### 📦 Structured JSON Output")
                st.code(json.dumps(analysis, indent=2), language="json")

            except Exception as e:
                st.error(f"Error analyzing issue: {e}")
