JobScout AI — Autonomous Career Agent

AI-powered autonomous job hunting assistant built for the SMIT Agentic AI Hackathon.
Upload a CV → Analyze profile → Search real-time jobs → Rank matches → Explain recommendations.


🚀 Overview
JobScout AI is an Agentic AI system that autonomously helps candidates discover relevant job opportunities based on their CV.
Unlike traditional job boards or keyword-based search tools, JobScout AI acts like a real AI career assistant:


Reads and understands uploaded CVs


Extracts skills, experience, education, and job preferences


Generates intelligent job search queries automatically


Searches real-time job listings using external search APIs


Evaluates and scores job matches using LLM reasoning


Explains why each job is a strong or weak match


The system is designed using an Agentic Workflow Architecture, where the AI independently plans, searches, evaluates, and ranks opportunities without requiring manual prompts from the user.

✨ Features
📄 CV Processing


Upload PDF or DOCX resumes


Extract structured candidate information


Detect:


Skills


Experience


Education


Preferred roles


Location preferences





🧠 Agentic AI Workflow
The AI agent autonomously:


Parses the candidate CV


Generates optimized search queries


Searches real-time jobs


Evaluates job relevance


Scores job matches


Explains recommendations



🔍 Real-Time Job Search
Integrated with:


Tavily API


Serper API


Jina AI Reader


No hardcoded job listings are used.

📊 Intelligent Match Scoring
Each job is evaluated using:


Skill alignment


Experience relevance


Role similarity


Location compatibility


Technology stack matching



💡 Explainable AI
Every recommendation includes reasoning such as:

“Strong match because the candidate has 2+ years of React.js experience and the job requires modern frontend development skills.”


🎨 Modern Dashboard


Upload CV interface


Autonomous agent execution logs


Ranked job cards


Match percentage indicators


Responsive UI



🏗️ System Architecture
                 ┌─────────────────────┐                 │   Upload CV (PDF)   │                 └──────────┬──────────┘                            │                            ▼                 ┌─────────────────────┐                 │   CV Parsing Layer  │                 └──────────┬──────────┘                            │                            ▼                 ┌─────────────────────┐                 │   RAG Processing    │                 │ Chunk + Embedding   │                 └──────────┬──────────┘                            │                            ▼                 ┌─────────────────────┐                 │   AI Agent Planner  │                 └──────────┬──────────┘                            │                            ▼                 ┌─────────────────────┐                 │ Real-Time Job Search│                 └──────────┬──────────┘                            │                            ▼                 ┌─────────────────────┐                 │ Match Evaluation AI │                 └──────────┬──────────┘                            │                            ▼                 ┌─────────────────────┐                 │ Ranked Job Results  │                 └─────────────────────┘

⚙️ Tech Stack
Frontend


Next.js


Tailwind CSS


TypeScript



Backend


FastAPI


Python



AI & Agent Frameworks


LangChain


LangGraph


Google Gemini



Vector Database


FAISS



Search APIs


Tavily


Serper


Jina Reader



Deployment


Vercel


Render



🧠 Agent Workflow
Step 1 — Ingest
The uploaded CV is parsed and transformed into structured candidate data.

Step 2 — Retrieval-Augmented Generation (RAG)
The CV content is:


Chunked


Embedded


Stored in vector memory


This enables contextual retrieval during job evaluation.

Step 3 — Autonomous Planning
The LLM generates multiple optimized search queries dynamically based on the candidate profile.
Example:
Frontend React Developer RemoteNext.js Developer PakistanMERN Stack Engineer Lahore

Step 4 — Real-Time Job Search
The agent calls external search APIs to fetch live job opportunities.

Step 5 — Match Evaluation
Each job description is compared against:


Candidate skills


Experience


Education


Preferred technologies



Step 6 — Ranking & Reasoning
Jobs are ranked with:


Match score


AI-generated explanation



📂 Project Structure
jobscout-ai/│├── frontend/│   ├── app/│   ├── components/│   ├── lib/│   └── styles/│├── backend/│   ├── agents/│   ├── rag/│   ├── routes/│   ├── services/│   ├── utils/│   └── main.py│├── vectorstore/├── uploads/├── requirements.txt├── package.json└── README.md

🔥 Installation
1. Clone Repository
git clone https://github.com/yourusername/jobscout-ai.gitcd jobscout-ai

2. Backend Setup
cd backendpython -m venv venv# Windowsvenv\Scripts\activate# Mac/Linuxsource venv/bin/activatepip install -r requirements.txt

3. Frontend Setup
cd frontendnpm install

🔑 Environment Variables
Create .env file inside backend:
GEMINI_API_KEY=your_keySERPER_API_KEY=your_keyTAVILY_API_KEY=your_key

▶️ Run Application
Backend
uvicorn main:app --reload

Frontend
npm run dev

🌐 Deployment
Frontend
Deploy on:


Vercel


Backend
Deploy on:


Render



📸 Demo Workflow


Upload CV


AI extracts candidate profile


Agent generates job search strategies


Real-time jobs are fetched


Jobs are evaluated and ranked


Dashboard displays recommendations with reasoning



📈 Future Improvements


LinkedIn integration


ATS resume scoring


Cover letter generation


Interview preparation assistant


Skill gap analysis


Multi-language support



🛡️ Security Notes


API keys are stored securely using environment variables


No sensitive user data is persisted permanently


Uploaded resumes are processed temporarily



🎯 Hackathon Objective
This project demonstrates:


Autonomous AI agents


Real-world AI applications


RAG pipelines


Tool-using LLM systems


Explainable AI recommendations



👨‍💻 Team
Developed for:
🏆 SMIT Agentic AI Hackathon
Theme: Build Pakistan’s Digital Future

📜 License
MIT License

⭐ Support
If you like this project, consider giving it a ⭐ on GitHub.
