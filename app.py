import streamlit as st
import pdfplumber
from agent import analyze_skill_gaps, find_resources, build_roadmap, self_check_roadmap, generate_interview_questions

st.set_page_config(page_title="Career Path Agent", page_icon="🎯", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700;800&family=Inter:wght@400;500&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

[data-testid="stHeader"] { background: rgba(0,0,0,0) !important; }


.stApp {
    background: linear-gradient(120deg, #0a0a17, #1e1147, #0a1a2e, #0a0a17);
    background-size: 300% 300%;
    animation: gradientShift 18s ease infinite;
    color: #eae6ff;
}
@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.block-container { padding-top: 2.5rem; max-width: 1120px; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0d0a1f !important;
    border-right: 1px solid rgba(167,139,250,0.15);
}
.sidebar-logo {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 20px;
    font-weight: 700;
    color: #eae6ff;
    margin-bottom: 2px;
}
.sidebar-tagline {
    font-size: 12.5px;
    color: #8f89b3;
    margin-bottom: 22px;
}
.sidebar-heading {
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #7dd3fc;
    margin: 14px 0 10px 0;
}
.step-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 9px 10px;
    border-radius: 10px;
    margin-bottom: 6px;
    font-size: 13.5px;
    color: #c9c5e8;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.06);
}
.step-item.active {
    background: rgba(167,139,250,0.14);
    border: 1px solid rgba(167,139,250,0.45);
    color: #eae6ff;
    font-weight: 600;
}
.step-item.done {
    background: rgba(52,211,153,0.08);
    border: 1px solid rgba(52,211,153,0.3);
    color: #6ee7b7;
}

.eyebrow {
    font-size: 12.5px;
    font-weight: 600;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: #7dd3fc;
    margin-bottom: 10px;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 60px;
    font-weight: 800;
    background: linear-gradient(90deg, #a78bfa, #38bdf8 45%, #34d399);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 6px;
    line-height: 1.05;
    letter-spacing: -1px;
}

.hero-accent {
    width: 64px;
    height: 4px;
    border-radius: 4px;
    background: linear-gradient(90deg, #a78bfa, #38bdf8);
    margin: 14px 0 18px 0;
}

.hero-sub { font-size: 17px; color: #a8a3cc; max-width: 700px; margin-bottom: 18px; line-height: 1.5; }

.tech-pill {
    display: inline-block;
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.12);
    color: #c9c5e8;
    padding: 6px 15px;
    border-radius: 8px;
    font-size: 12.5px;
    margin-right: 8px;
}

/* Feature highlight cards - describe REAL capabilities */
.feat-card {
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(167,139,250,0.18);
    border-radius: 14px;
    padding: 16px 16px;
    height: 100%;
}
.feat-icon {
    font-size: 20px;
    margin-bottom: 6px;
}
.feat-title {
    font-weight: 700;
    font-size: 14px;
    color: #eae6ff;
    margin-bottom: 3px;
}
.feat-desc {
    font-size: 12.5px;
    color: #a8a3cc;
    line-height: 1.4;
}

.section-label {
    font-weight: 600;
    color: #eae6ff;
    margin-bottom: 10px;
    font-size: 15px;
}

.stTextArea textarea {
    background-color: #171029 !important;
    color: #eae6ff !important;
    border-radius: 10px !important;
    border: 1px solid rgba(167,139,250,0.25) !important;
    min-height: 180px !important;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: #171029 !important;
    border: 1.5px dashed rgba(167,139,250,0.45) !important;
    border-radius: 10px !important;
    min-height: 180px !important;
}
[data-testid="stFileUploaderDropzone"] button {
    background-color: #a78bfa !important;
    color: #0a0a17 !important;
    font-weight: 600 !important;
    border: none !important;
}
[data-testid="stFileUploaderDropzone"] section span,
[data-testid="stFileUploaderDropzone"] section small {
    color: #c9c5e8 !important;
}

.stButton>button {
    background: linear-gradient(90deg, #a78bfa, #38bdf8);
    color: #0a0a17;
    font-weight: 700;
    border-radius: 12px;
    border: none;
    padding: 14px 30px;
    font-size: 16.5px;
    width: 100%;
    box-shadow: 0 6px 24px rgba(167,139,250,0.35);
    transition: transform 0.15s ease, box-shadow 0.2s ease;
}
.stButton>button:hover {
    opacity: 0.95;
    color: #0a0a17;
    transform: translateY(-2px);
    box-shadow: 0 10px 30px rgba(56,189,248,0.4);
}

.step-pill {
    display: inline-block;
    padding: 9px 18px;
    border-radius: 999px;
    background: rgba(56,189,248,0.12);
    border: 1px solid rgba(56,189,248,0.45);
    color: #7dd3fc;
    font-size: 13px;
    margin-right: 8px;
    margin-bottom: 8px;
}
.stExpander p, .stExpander span, .stExpander div { color: #eae6ff !important; }
.stMarkdown p { color: #eae6ff !important; }
[data-testid="stExpander"] summary {
    background-color: #171029 !important;
    color: #eae6ff !important;
    border-radius: 8px !important;
}
[data-testid="stExpander"] summary:hover { background-color: #1f1840 !important; }
[data-testid="stExpanderDetails"] {
    background-color: #14102a !important;
    color: #eae6ff !important;
    border-radius: 0 0 8px 8px !important;
}
[data-testid="stExpanderDetails"] p,
[data-testid="stExpanderDetails"] span,
[data-testid="stExpanderDetails"] div { color: #eae6ff !important; }

[data-testid="stDownloadButton"] button {
    background: linear-gradient(90deg, #a78bfa, #38bdf8) !important;
    color: #0a0a17 !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 10px !important;
}
[data-testid="stDownloadButton"] button p { color: #0a0a17 !important; }
[data-testid="stDownloadButton"] button:hover { opacity: 0.9 !important; color: #0a0a17 !important; }
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar: real process tracker, not fake nav ----------
step_labels = [
    "🧩 Skill Gap Analysis",
    "📚 Resource Search",
    "🗺️ Roadmap Draft",
    "🔁 Self-Check & Refine",
    "🎤 Interview Prep",
]

def render_steps(status_list):
    html = ""
    for label, status in zip(step_labels, status_list):
        css_class = "step-item"
        if status == "active":
            css_class += " active"
        elif status == "done":
            css_class += " done"
        html += f'<div class="{css_class}">{label}</div>'
    return html

with st.sidebar:
    st.markdown('<p class="sidebar-logo">🎯 Career Path Agent</p>', unsafe_allow_html=True)
    st.markdown('<p class="sidebar-tagline">Your AI Career Co-Pilot</p>', unsafe_allow_html=True)
    st.markdown('<p class="sidebar-heading">How it works</p>', unsafe_allow_html=True)
    sidebar_steps = st.empty()
    sidebar_steps.markdown(render_steps(st.session_state.get("step_status", ["pending"] * 5)), unsafe_allow_html=True)
# ---------- Hero ----------
st.markdown('<p class="eyebrow">Agentic AI · Career Intelligence</p>', unsafe_allow_html=True)
st.markdown('<p class="hero-title">Career Path Agent</p>', unsafe_allow_html=True)
st.markdown('<div class="hero-accent"></div>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">Upload your resume and a target job. Your agent autonomously finds skill gaps, searches learning resources, drafts a roadmap, and self-checks it before showing you the final plan.</p>', unsafe_allow_html=True)
st.markdown("""
<span class="tech-pill">⚡ Fireworks AI (AMD-hosted)</span>
<span class="tech-pill">🧠 LLM Agent Loop</span>
<span class="tech-pill">🐍 Python</span>
""", unsafe_allow_html=True)

st.write("")

# ---------- Feature highlight cards (describe REAL capabilities only) ----------
f1, f2, f3, f4 = st.columns(4)
with f1:
    st.markdown('<div class="feat-card"><div class="feat-icon">🎯</div><div class="feat-title">Smart Analysis</div><div class="feat-desc">Compares your resume against the target role to find real gaps</div></div>', unsafe_allow_html=True)
with f2:
    st.markdown('<div class="feat-card"><div class="feat-icon">📚</div><div class="feat-title">Curated Resources</div><div class="feat-desc">Finds specific courses and materials for each missing skill</div></div>', unsafe_allow_html=True)
with f3:
    st.markdown('<div class="feat-card"><div class="feat-icon">🗺️</div><div class="feat-title">Personalized Roadmap</div><div class="feat-desc">Builds a day-by-day plan that fits your available time</div></div>', unsafe_allow_html=True)
with f4:
    st.markdown('<div class="feat-card"><div class="feat-icon">🔁</div><div class="feat-title">Self-Check & Refine</div><div class="feat-desc">Reviews its own plan for realism before showing it to you</div></div>', unsafe_allow_html=True)

st.write("")

# ---------- Inputs ----------
col1, col2 = st.columns(2)

with col1:
    st.markdown('<p class="section-label">📄 Upload your resume (PDF)</p>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Resume upload", type=["pdf"], label_visibility="collapsed")

    resume_text = ""
    if uploaded_file is not None:
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    resume_text += text + "\n"
        st.success(f"Extracted {len(resume_text)} characters from your resume.")
        with st.expander("Preview extracted text"):
            st.text(resume_text[:1000])

with col2:
    st.markdown('<p class="section-label">🎯 Target job description</p>', unsafe_allow_html=True)
    job_description = st.text_area("Job description", height=180,
                                    placeholder="Paste the job description you're targeting...",
                                    label_visibility="collapsed")

st.write("")
days_available = st.slider("⏳ Days available to prepare", 3, 60, 14)
generate = st.button("✨ Generate My Roadmap")

# ---------- Agent run ----------
if generate:
    if not resume_text or not job_description:
        st.warning("Please upload a resume and paste a job description.")
    else:
        progress_area = st.empty()

        st.session_state.step_status = ["active", "pending", "pending", "pending", "pending"]
        sidebar_steps.markdown(render_steps(st.session_state.step_status), unsafe_allow_html=True)
        progress_area.markdown('<span class="step-pill">🔍 Step 1: Analyzing skill gaps...</span>', unsafe_allow_html=True)
        gaps = analyze_skill_gaps(resume_text, job_description)
        if gaps is None:
            st.error("⚠️ Step 1 failed — the AI service didn't respond correctly. This is usually a temporary API/credits issue. Please try again in a moment.")
            st.stop()

        st.session_state.step_status = ["done", "active", "pending", "pending", "pending"]
        sidebar_steps.markdown(render_steps(st.session_state.step_status), unsafe_allow_html=True)
        progress_area.markdown('<span class="step-pill">✅ Gaps found</span><span class="step-pill">📚 Step 2: Searching resources...</span>', unsafe_allow_html=True)
        resources = find_resources(gaps)
        if resources is None:
            st.error("⚠️ Step 2 failed — the AI service didn't respond correctly. Please try again in a moment.")
            st.stop()

        st.session_state.step_status = ["done", "done", "active", "pending", "pending"]
        sidebar_steps.markdown(render_steps(st.session_state.step_status), unsafe_allow_html=True)
        progress_area.markdown('<span class="step-pill">✅ Gaps found</span><span class="step-pill">✅ Resources found</span><span class="step-pill">🗺️ Step 3: Drafting roadmap...</span>', unsafe_allow_html=True)
        draft = build_roadmap(resources, days_available)
        if draft is None:
            st.error("⚠️ Step 3 failed — the AI service didn't respond correctly. Please try again in a moment.")
            st.stop()

        st.session_state.step_status = ["done", "done", "done", "active", "pending"]
        sidebar_steps.markdown(render_steps(st.session_state.step_status), unsafe_allow_html=True)
        progress_area.markdown('<span class="step-pill">✅ Gaps found</span><span class="step-pill">✅ Resources found</span><span class="step-pill">✅ Draft ready</span><span class="step-pill">🔁 Step 4: Self-checking...</span>', unsafe_allow_html=True)
        final_roadmap = self_check_roadmap(draft, days_available)
        if final_roadmap is None:
            st.error("⚠️ Step 4 failed — the AI service didn't respond correctly. Please try again in a moment.")
            st.stop()

        st.session_state.step_status = ["done", "done", "done", "done", "active"]
        sidebar_steps.markdown(render_steps(st.session_state.step_status), unsafe_allow_html=True)
        progress_area.markdown('<span class="step-pill">✅ Gaps found</span><span class="step-pill">✅ Resources found</span><span class="step-pill">✅ Draft ready</span><span class="step-pill">✅ Self-checked</span><span class="step-pill">🎤 Step 5: Prepping interview questions...</span>', unsafe_allow_html=True)
        interview_questions = generate_interview_questions(gaps)
        if interview_questions is None:
            st.error("⚠️ Step 5 failed — the AI service didn't respond correctly. Please try again in a moment.")
            st.stop()

        st.session_state.step_status = ["done", "done", "done", "done", "done"]
        sidebar_steps.markdown(render_steps(st.session_state.step_status), unsafe_allow_html=True)
        progress_area.markdown('<span class="step-pill">🎉 Agent finished all 5 steps</span>', unsafe_allow_html=True)

        with st.expander("🧩 Skill Gaps"):
            st.write(gaps)
        with st.expander("📚 Learning Resources"):
            st.write(resources)
        with st.expander("🗺️ Draft Roadmap"):
            st.write(draft)
        with st.expander("🎤 Likely Interview Questions"):
            st.write(interview_questions)

        st.markdown("### ✅ Your Final Personalized Roadmap")
        st.write(final_roadmap)

        full_report = f"""CAREER PATH AGENT — YOUR PERSONALIZED PLAN
{'='*50}

SKILL GAPS
{gaps}

LEARNING RESOURCES
{resources}

FINAL ROADMAP
{final_roadmap}

LIKELY INTERVIEW QUESTIONS
{interview_questions}
"""
        st.download_button(
            label="⬇️ Download Full Report",
            data=full_report,
            file_name="career_path_report.txt",
            mime="text/plain"
        )