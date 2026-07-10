# Career Path Agent

An autonomous AI agent that analyzes your resume against a target job description, identifies skill gaps, finds real learning resources, builds a personalized day-by-day roadmap, self-checks its own work for realism, and generates likely interview questions — all automatically, in one flow.

## Why I built this

Job seekers often don't know exactly which skills they're missing for a role, or how to realistically close that gap in the time they have. I built this to solve that — an agent that does the analysis and planning automatically, instead of leaving it to guesswork.

## How the agent works

This isn't a single prompt-response tool — it's a true multi-step agent loop, visible live in the UI as it runs:

1. **Skill Gap Analysis** — compares your resume against the target job description
2. **Resource Search** — finds specific learning resources for each missing skill
3. **Roadmap Draft** — builds a day-by-day plan based on your available time
4. **Self-Check** — the agent reviews its own roadmap for realism and revises it if needed
5. **Interview Prep** — generates likely interview questions targeting your specific skill gaps

Each step's output feeds into the next, and the self-check step is what makes this genuinely *agentic* — the AI evaluates and improves its own previous output before presenting a final answer. A live sidebar tracker and progress indicators show each step completing in real time.

## Tech Stack

- **Python**
- **Streamlit** — UI
- **Fireworks AI API** — LLM inference, hosted on AMD Instinct GPUs
- **pdfplumber** — resume PDF text extraction
- **Docker** — containerization

## Running locally

1. Clone this repository:
git clone https://github.com/fatima-athar08/career-path-agent.git
cd career-path-agent
2. Install dependencies:
pip install -r requirements.txt
3. Create a `.env` file in the project root with your Fireworks API key:
FIREWORKS_API_KEY=your_key_here
4. Run the app:
streamlit run app.py
5. Open your browser at `http://localhost:8501`

## Running with Docker

1. Build the image:
docker build -t career-path-agent .
2. Run the container:
docker run -p 8501:8501 career-path-agent
3. Open your browser at `http://localhost:8501`

Note: You'll still need a `.env` file with your Fireworks API key in the project root before building, since it's copied into the image.

## How to use

1. Upload your resume (PDF)
2. Paste the job description you're targeting
3. Set how many days you have to prepare
4. Click "Generate My Roadmap"
5. Watch the agent work through all 5 steps live, in both the main panel and the sidebar tracker
6. Download your full report

## Author

Fatima Athar — Final-year BSIT student, University of Agriculture Faisalabad
## Built for
AMD Developer Hackathon: ACT II
[GitHub](https://github.com/fatima-athar08) · [LinkedIn](https://linkedin.com/in/fatima-athar-94190037a)
