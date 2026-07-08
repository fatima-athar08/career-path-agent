import requests
import json
import os
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.environ.get("FIREWORKS_API_KEY")
def ask_ai(prompt):
    response = requests.post(
        "https://api.fireworks.ai/inference/v1/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "model": "accounts/fireworks/models/llama-v3p3-70b-instruct",
            "messages": [{"role": "user", "content": prompt}]
        }
    )
    data = response.json()

    if "choices" not in data:
        print("⚠️ API did not return a normal answer. Error details:")
        print(data)
        return None

    return data["choices"][0]["message"]["content"]
def analyze_skill_gaps(resume_text, job_description):
    """
    Step 1 of the agent.
    Compares the resume against the job description,
    and asks the AI to list what skills are missing.
    """
    prompt = f"""
You are a career advisor AI.

Here is a person's resume/skills:
{resume_text}

Here is the job description they are targeting:
{job_description}

Compare the two. List clearly:
1. Skills the person already has that match the job
2. Skills the job requires that the person is MISSING

Keep it short and in bullet points.
"""
    return ask_ai(prompt)


def find_resources(missing_skills_text):
    """
    Step 2 of the agent.
    Takes the missing skills identified in step 1,
    and asks the AI to suggest real learning resources for each.
    """
    prompt = f"""
You are a learning advisor AI.

Here is a list of skills someone needs to learn:
{missing_skills_text}

For EACH missing skill, suggest:
- One specific free or low-cost learning resource (course, platform, or documentation)
- Roughly how many days it would take a beginner to learn the basics

Keep the answer organized by skill, short and practical.
"""
    return ask_ai(prompt)
def build_roadmap(resources_text, days_available):
    """
    Step 3 of the agent.
    Takes the learning resources found in step 2,
    and turns them into an actual day-by-day plan.
    """
    prompt = f"""
You are a career coach AI.

Here are learning resources for various skills:
{resources_text}

The person has {days_available} days available to prepare.

Create a realistic day-by-day roadmap (Day 1, Day 2, etc.) 
that fits everything into the given number of days.
Keep it practical and not overloaded.
"""
    return ask_ai(prompt)
def self_check_roadmap(roadmap_text, days_available):
    """
    Step 4 of the agent — the 'agentic' part.
    The AI reviews its OWN previous output and decides
    if it's realistic. If not, it fixes it before finalizing.
    """
    prompt = f"""
You are reviewing a learning roadmap you created earlier.

Here is the roadmap:
{roadmap_text}

The person only has {days_available} days.

Check carefully:
- Is this roadmap realistic for the time given?
- Is anything missing or too rushed?

If it's good, respond with the roadmap unchanged, starting with "FINAL PLAN:".
If it needs fixing, respond with an improved version, starting with "FINAL PLAN:".
Always end with "FINAL PLAN:" followed by the roadmap, nothing else after it.
"""
    return ask_ai(prompt)
def generate_interview_questions(gaps_text):
    """
    Bonus step.
    Takes the skill gaps identified earlier, and generates
    likely interview questions to help the person prepare.
    """
    prompt = f"""
You are an interview coach AI.

Here are the skill gaps a candidate is working on:
{gaps_text}

Generate 5 realistic interview questions an interviewer might ask
to test these specific skills/gaps, with a short (1-2 sentence) 
tip on how to answer each one well.

Keep it practical and specific, not generic.
"""
    return ask_ai(prompt)
def run_career_agent(resume_text, job_description, days_available):
    print("Step 1: Analyzing skill gaps...")
    gaps = analyze_skill_gaps(resume_text, job_description)
    print(gaps, "\n")

    print("Step 2: Finding learning resources...")
    resources = find_resources(gaps)
    print(resources, "\n")

    print("Step 3: Building roadmap draft...")
    draft_roadmap = build_roadmap(resources, days_available)
    print(draft_roadmap, "\n")

    print("Step 4: Self-checking the roadmap...")
    final_roadmap = self_check_roadmap(draft_roadmap, days_available)
    print(final_roadmap)

    return final_roadmap


if __name__ == "__main__":
    my_resume = "Python, Scikit-learn, Streamlit, basic ML, React Native, Flask"
    target_job = "AI/ML Engineer needing Python, TensorFlow, Docker, cloud deployment, NLP"
    days = 14

    run_career_agent(my_resume, target_job, days)