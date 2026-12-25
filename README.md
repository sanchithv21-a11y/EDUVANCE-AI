# 🎓 EDUVANCE AI

### Autonomous Learning & Research Agent

**Learn smarter. Think deeper. Grow independently.**

EDUVANCE AI is an AI-powered educational system designed to make learning more structured, personalized, and adaptive.

Instead of simply answering questions like a conventional chatbot, EDUVANCE AI follows a learning workflow: it understands a student's objective, creates a learning plan, generates learning resources and explanations, assesses understanding, and recommends the next learning step based on performance.

## ✨ Features

- **Learning Planner:** Converts learning objectives into structured learning plans.
- **Resource Researcher:** Generates curated educational resource suggestions for a given topic.
- **AI Content Generator:** Produces topic-based learning explanations.
- **Assessment Agent:** Generates questions and evaluates student answers.
- **Adaptive Learning Agent:** Analyzes assessment results and recommends whether to revise or proceed.
- **Progress Tracker:** Stores learning objectives, completed topics, assessment scores, and weak topics.
- **Interactive Dashboard:** Provides a Streamlit interface for accessing the learning workflow.

## 🧠 How It Works

```mermaid
flowchart TD
    A[Student Learning Objective] --> B[Learning Planner]
    B --> C[Resource Researcher]
    C --> D[Content Generator]
    D --> E[Assessment Agent]
    E --> F[Answer Evaluation]
    F --> G[Adaptive Learning Agent]
    G --> H{Next Step}
    H -->|Revise| D
    H -->|Proceed| I[Next Learning Topic]
    I --> B
    F --> J[Progress Tracker]
    G --> J
```

## 🏗️ Project Architecture

```text
EDUVANCE-AI/
│
├── agents/
│   ├── adaptive_agent.py
│   ├── assessment_agent.py
│   ├── content_generator.py
│   ├── coordinator.py
│   ├── planner.py
│   └── __init__.py
│
├── memory/
│   ├── progress.json
│   ├── progress_tracker.py
│   └── __init__.py
│
├── tools/
│   └── resource_researcher.py
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Groq API | LLM-powered functionality |
| Streamlit | Interactive user interface |
| Pydantic | Structured data validation |
| python-dotenv | Environment variable management |
| JSON | Local learning progress storage |

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sanchithv21-a11y/EDUVANCE-AI.git
cd EDUVANCE-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your own Groq API credentials:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

**Important:** Keep your API key private. Never commit your `.env` file to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Learning Workflow

1. Enter a learning objective.
2. Generate a structured learning plan.
3. Select a topic to study.
4. Retrieve suggested learning resources and generate explanations.
5. Complete an AI-generated assessment.
6. Receive an evaluation of your answers.
7. Get an adaptive recommendation based on your performance.
8. Track learning progress through the dashboard.

## 💾 Data Storage

EDUVANCE AI uses a local JSON file (`memory/progress.json`) to maintain learning progress, including objectives, completed topics, assessment history, and topics requiring revision.

## 🔮 Future Improvements

- Integration with external educational resource platforms.
- More advanced long-term learner memory.
- Personalized difficulty adjustment.
- Additional learning analytics and visualizations.
- Expanded multi-agent collaboration.

## 🎯 Project Goal

To explore how agentic AI systems can improve education through planning, tool usage, assessment, memory, and adaptive decision-making.

**EDUVANCE AI — Moving from passive AI assistance to adaptive learning.**

---

**Developed by:** Sanchith V  
**Domain:** Artificial Intelligence in Education  
**Event:** AgentVerse 2026