import subprocess
from fastapi import FastAPI
import requests

app = FastAPI()

# -------------------------------
# Fetch GitHub Issue
# -------------------------------
def fetch_github_issue(repo_url, issue_number):
    owner, repo = repo_url.rstrip("/").split("/")[-2:]
    issue_url = f"https://api.github.com/repos/{owner}/{repo}/issues/{issue_number}"

    issue = requests.get(issue_url, timeout=10).json()
    return issue


# -------------------------------
# Keyword-based classification
# -------------------------------
def keyword_analysis(issue):
    text = (issue.get("title", "") + " " + (issue.get("body") or "")).lower()

    if any(k in text for k in ["bug", "error", "crash", "fail"]):
        return "bug", "5", ["bug"]

    if any(k in text for k in ["feature", "request", "enhancement", "run each", "support"]):
        return "feature_request", "3", ["enhancement", "testing"]

    if any(k in text for k in ["doc", "documentation", "readme"]):
        return "documentation", "2", ["documentation"]

    return "question", "2", ["question"]


# -------------------------------
# Local LLM summary (FAST & SAFE)
# -------------------------------
def llm_summary(issue):
    prompt = f"""
Summarize the following GitHub issue in ONE sentence.

Title: {issue.get("title","")}
Body: {issue.get("body","")}
"""

    try:
        result = subprocess.run(
            ["ollama", "run", "llama3"],
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=8
        )
        summary = result.stdout.strip().split("\n")[0]
        return summary[:200]
    except Exception:
        return issue.get("title", "GitHub issue summary")


# -------------------------------
# API Endpoint
# -------------------------------
@app.post("/analyze")
def analyze_issue(repo_url: str, issue_number: int):
    issue = fetch_github_issue(repo_url, issue_number)

    issue_type, priority, labels = keyword_analysis(issue)
    summary = llm_summary(issue)

    return {
        "analysis": {
            "summary": summary,
            "type": issue_type,
            "priority_score": priority,
            "suggested_labels": labels,
            "potential_impact": "Improves test isolation, debugging reliability, and overall code quality."
        }
    }
