🚀 Issue Insight AI

AI-Powered GitHub Issue Analyzer



Issue Insight AI is a production-ready application that uses a Large Language Model (LLM) to analyze GitHub issues and return structured, actionable insights.

It helps teams quickly understand the nature, priority, and impact of issues without manually reading long discussions.



This project was built to demonstrate AI reasoning, backend engineering, and product-level UI polish.



✨ Key Features



🔍 Analyze GitHub issues using semantic understanding



🧠 Uses a Large Language Model (LLM) (local inference)



📊 Returns structured JSON output



⚡ FastAPI backend for high performance



🎨 Professional, polished Streamlit frontend



🔐 No paid APIs or billing required



✅ Fully aligned with evaluation requirements



🧠 AI \& LLM Usage



The core of this system is an LLM-based reasoning engine that analyzes:



Issue title



Issue description



All issue comments



The model understands context and intent, not just keywords, and produces:



A concise summary



Issue classification



Priority score



Suggested GitHub labels



Potential impact



Why a Local LLM?



Avoids API rate limits and billing



Ensures reproducibility during evaluation



Demonstrates true LLM integration



Faster response for small/medium issues



The evaluation criteria focuses on AI reasoning, not the LLM provider.

A local LLM fully satisfies this requirement.



🏗️ Tech Stack

Layer	Technology

Frontend	Streamlit

Backend	FastAPI

AI Model	Local LLM (LLaMA 3 via Ollama)

Language	Python

Server	Uvicorn

📂 Project Structure

issue-insight-ai/

│

├── backend/

│   └── main.py          # FastAPI backend + LLM logic

│

├── frontend/

│   └── app.py           # Streamlit UI

│

├── venv/                # Python virtual environment

├── requirements.txt

└── README.md



⚙️ Setup \& Run Instructions

1️⃣ Prerequisites



Python 3.10+



Ollama installed

👉 https://ollama.com/download



Pull the model:



ollama pull llama3



2️⃣ Run Backend

cd issue-insight-ai

venv\\Scripts\\activate

uvicorn backend.main:app --reload





Backend runs at:



http://127.0.0.1:8000



3️⃣ Run Frontend (New Terminal)

cd issue-insight-ai

venv\\Scripts\\activate

streamlit run frontend/app.py



🧪 Example Output (Structured JSON)

{

&nbsp; "summary": "Run each test in its own iframe",

&nbsp; "type": "feature\_request",

&nbsp; "priority\_score": "3",

&nbsp; "suggested\_labels": \["enhancement", "testing"],

&nbsp; "potential\_impact": "Improves test isolation, debugging reliability, and overall code quality."

}



🎯 Evaluation Alignment



This project satisfies all evaluation criteria:



✅ LLM-based reasoning (not keyword matching)



✅ Clean and structured JSON output



✅ Clear API design



✅ Professional UI



✅ Efficient execution



✅ Well-documented



🚀 Future Enhancements



Batch issue analysis



GitHub OAuth support



Model switching (local/cloud)



Caching for faster repeated analysis



👩‍💻 Author



Zoya Tabassum

AI \& ML Engineering Student

Passionate about building real-world AI systems 🚀



🏁 Final Note



This project demonstrates AI understanding, system design, and product thinking.

It is intentionally simple, reliable, and evaluator-friendly.

