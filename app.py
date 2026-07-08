import streamlit as st
import pdfplumber
from agent import analyze_skill_gaps, find_resources, build_roadmap, self_check_roadmap, generate_interview_questions

st.set_page_config(page_title="Career Path Agent", page_icon="🎯", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* Hide Streamlit's default white header bar */
[data-testid="stHeader"] { background: rgba(0,0,0,0) !important; }
[data-testid="stToolbar"] { display: none; }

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

.block-container { padding-top: 2rem; max-width: 1100px; }

.hero-badge {
    display: inline-block;
    background: rgba(167,139,250,0.12);
    border: 1px solid rgba(167,139,250,0.4);
    color: #c4b5fd;
    padding: 6px 16px;
    border-radius: 999px;
    font-size: 13px;
    margin-bottom: 16px;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 50px;
    font-weight: 700;
    background: linear-gradient(90deg, #a78bfa, #38bdf8 50%, #34d399);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 4px;
    line-height: 1.1;
}

.hero-sub { font-size: 16px; color: #a8a3cc; max-width: 720px; margin-bottom: 6px; }

.tech-pill {
    display: inline-block;
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.12);
    color: #c9c5e8;
    padding: 5px 14px;
    border-radius: 8px;
    font-size: 12px;
    margin-right: 8px;
}

.section-label {
    font-weight: 600;
    color: #eae6ff;
    margin-bottom: 8px;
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
    border-radius: 10px;
    border: none;
    padding: 12px 30px;
    font-size: 16px;
    width: 100%;
}
.stButton>button:hover { opacity: 0.9; color: #0a0a17; }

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
            .stExpander p, .stExpander span, .stExpander div {
    color: #eae6ff !important;
}
.stMarkdown p {
    color: #eae6ff !important;
}
[data-testid="stExpanderDetails"] {
    background-color: #14102a !important;
    border-radius: 8px;
    padding: 10px;
}
            /* Expander header + content */
[data-testid="stExpander"] summary {
    background-color: #171029 !important;
    color: #eae6ff !important;
    border-radius: 8px !important;
}
[data-testid="stExpander"] summary:hover {
    background-color: #1f1840 !important;
}
[data-testid="stExpanderDetails"] {
    background-color: #14102a !important;
    color: #eae6ff !important;
    border-radius: 0 0 8px 8px !important;
}
[data-testid="stExpanderDetails"] p,
[data-testid="stExpanderDetails"] span,
[data-testid="stExpanderDetails"] div {
    color: #eae6ff !important;
}

/* Download button */
[data-testid="stDownloadButton"] button {
    background: linear-gradient(90deg, #a78bfa, #38bdf8) !important;
    color: #0a0a17 !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 10px !important;
}
[data-testid="stDownloadButton"] button p {
    color: #0a0a17 !important;
}
[data-testid="stDownloadButton"] button:hover {
    opacity: 0.9 !important;
    color: #0a0a17 !important;
}
</style>
""", unsafe_allow_html=True)

# ---------- Hero ----------
st.markdown('<div class="hero-badge">🤖 Agentic AI · AMD Developer Hackathon: ACT II</div>', unsafe_allow_html=True)
st.markdown('<p class="hero-title">Career Path Agent</p>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">Upload your resume and a target job. Your agent autonomously finds skill gaps, searches learning resources, drafts a roadmap, and self-checks it before showing you the final plan.</p>', unsafe_allow_html=True)
st.markdown("""
<span class="tech-pill">⚡ Fireworks AI</span>
<span class="tech-pill">🧠 LLM Agent Loop</span>
<span class="tech-pill">☁️ AMD Cloud</span>
<span class="tech-pill">🐍 Python</span>
""", unsafe_allow_html=True)

st.write("")

# ---------- Inputs (native containers, no broken HTML nesting) ----------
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

        progress_area.markdown('<span class="step-pill">🔍 Step 1: Analyzing skill gaps...</span>', unsafe_allow_html=True)
        gaps = analyze_skill_gaps(resume_text, job_description)
        if gaps is None:
            st.error("⚠️ Step 1 failed — the AI service didn't respond correctly. This is usually a temporary API/credits issue. Please try again in a moment.")
            st.stop()

        progress_area.markdown('<span class="step-pill">✅ Gaps found</span><span class="step-pill">📚 Step 2: Searching resources...</span>', unsafe_allow_html=True)
        resources = find_resources(gaps)
        if resources is None:
            st.error("⚠️ Step 2 failed — the AI service didn't respond correctly. Please try again in a moment.")
            st.stop()

        progress_area.markdown('<span class="step-pill">✅ Gaps found</span><span class="step-pill">✅ Resources found</span><span class="step-pill">🗺️ Step 3: Drafting roadmap...</span>', unsafe_allow_html=True)
        draft = build_roadmap(resources, days_available)
        if draft is None:
            st.error("⚠️ Step 3 failed — the AI service didn't respond correctly. Please try again in a moment.")
            st.stop()

        progress_area.markdown('<span class="step-pill">✅ Gaps found</span><span class="step-pill">✅ Resources found</span><span class="step-pill">✅ Draft ready</span><span class="step-pill">🔁 Step 4: Self-checking...</span>', unsafe_allow_html=True)
        final_roadmap = self_check_roadmap(draft, days_available)
        if final_roadmap is None:
            st.error("⚠️ Step 4 failed — the AI service didn't respond correctly. Please try again in a moment.")
            st.stop()

        progress_area.markdown('<span class="step-pill">✅ Gaps found</span><span class="step-pill">✅ Resources found</span><span class="step-pill">✅ Draft ready</span><span class="step-pill">✅ Self-checked</span><span class="step-pill">🎤 Step 5: Prepping interview questions...</span>', unsafe_allow_html=True)
        interview_questions = generate_interview_questions(gaps)
        if interview_questions is None:
            st.error("⚠️ Step 5 failed — the AI service didn't respond correctly. Please try again in a moment.")
            st.stop()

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