import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_ai_response(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

def extract_resume(uploaded_file):
    file_type = uploaded_file.name.split(".")[-1].lower()
    if file_type == "pdf":
        import pdfplumber
        text = ""
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text
    elif file_type == "docx":
        import docx
        doc = docx.Document(uploaded_file)
        return "\n".join([p.text for p in doc.paragraphs])
    elif file_type == "txt":
        return uploaded_file.read().decode("utf-8")
    return ""

st.set_page_config(page_title="ElevateAI", page_icon="🚀", layout="wide")

st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        padding: 2rem; border-radius: 15px;
        text-align: center; color: white; margin-bottom: 2rem;
    }
    .sdg-badge {
        background: #e94560; color: white;
        padding: 0.3rem 1rem; border-radius: 20px;
        font-size: 0.9rem; display: inline-block; margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "Home"

st.markdown("""
<div class="main-header">
    <div class="sdg-badge">🌍 SDG 4 — Quality Education</div>
    <h1>🚀 ElevateAI</h1>
    <p>AI-Powered Placement Preparation & Career Guidance Assistant</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🧭 Navigation")
    if st.button("🏠 Home", use_container_width=True):
        st.session_state.page = "Home"
        st.rerun()
    if st.button("📝 Resume Analyzer", use_container_width=True):
        st.session_state.page = "Resume"
        st.rerun()
    if st.button("💼 Mock Interview", use_container_width=True):
        st.session_state.page = "Interview"
        st.rerun()
    if st.button("🛣️ Career Roadmap", use_container_width=True):
        st.session_state.page = "Roadmap"
        st.rerun()
    if st.button("📊 Skills Gap Analyzer", use_container_width=True):
        st.session_state.page = "Skills"
        st.rerun()
    if st.button("💡 Job Role Suggester", use_container_width=True):
        st.session_state.page = "Jobs"
        st.rerun()
    st.markdown("---")
    st.markdown("*🌍 SDG 4 - Quality Education*")
    st.markdown("Free AI career guidance for every student.")

page = st.session_state.page

if page == "Home":
    st.markdown("## 👋 Welcome to ElevateAI!")
    st.info("🌍 300 million+ students lack career guidance. ElevateAI bridges this gap using AI — completely free!")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📝 Resume Analyzer\n\nGet instant AI feedback", use_container_width=True):
            st.session_state.page = "Resume"
            st.rerun()
    with col2:
        if st.button("💼 Mock Interview\n\nPractice with AI questions", use_container_width=True):
            st.session_state.page = "Interview"
            st.rerun()
    with col3:
        if st.button("🛣️ Career Roadmap\n\nPersonalized guidance", use_container_width=True):
            st.session_state.page = "Roadmap"
            st.rerun()
    col4, col5 = st.columns(2)
    with col4:
        if st.button("📊 Skills Gap Analyzer\n\nFind missing skills", use_container_width=True):
            st.session_state.page = "Skills"
            st.rerun()
    with col5:
        if st.button("💡 Job Role Suggester\n\nDiscover best roles", use_container_width=True):
            st.session_state.page = "Jobs"
            st.rerun()

elif page == "Resume":
    st.header("📝 AI Resume Analyzer")
    if st.button("← Back to Home"):
        st.session_state.page = "Home"
        st.rerun()
    uploaded_file = st.file_uploader("📎 Upload Resume (PDF / DOCX / TXT)", type=["pdf", "docx", "txt"])
    resume_text = ""
    if uploaded_file:
        resume_text = extract_resume(uploaded_file)
        st.success("✅ Resume uploaded successfully!")
    else:
        resume_text = st.text_area("Or Paste Resume Here:", height=200)
    job_role = st.text_input("Target Job Role:", placeholder="e.g. Data Scientist")
    if st.button("🔍 Analyze Resume", type="primary"):
        if resume_text:
            with st.spinner("Analyzing your resume..."):
                prompt = f"""You are an expert HR consultant.
                Analyze this resume for {job_role if job_role else 'tech role'}:
                {resume_text}
                Provide:
                1. ✅ Strengths
                2. ❌ Weaknesses
                3. 💡 Specific Improvements
                4. 🎯 ATS Score out of 10
                5. 📋 Missing Keywords
                Be specific and encouraging."""
                st.markdown(get_ai_response(prompt))
        else:
            st.warning("Please upload or paste your resume!")

elif page == "Interview":
    st.header("💼 AI Mock Interview")
    if st.button("← Back to Home"):
        st.session_state.page = "Home"
        st.rerun()
    
    category = st.selectbox("Select Category:", [
        "💼 Technical & IT",
        "🏛️ Government Exams",
        "📐 GATE Preparation",
        "🎓 Entrance Exams",
        "💰 Finance & Management",
        "🌐 Language & Certifications"
    ])
    
    if category == "💼 Technical & IT":
        interview_type = st.selectbox("Interview Type:", [
            "HR Interview",
            "Behavioral (STAR method)",
            "Aptitude & Reasoning",
            "System Design",
            "Technical - Python",
            "Technical - Java",
            "Technical - C/C++",
            "Technical - Data Science",
            "Technical - Machine Learning & AI",
            "Technical - Web Development",
            "Technical - Android Development",
            "Technical - Cloud Computing",
            "Technical - Cyber Security",
            "Technical - Database/SQL",
            "Technical - DevOps & Docker",
            "Technical - Blockchain & Web3",
            "Group Discussion - Current Affairs",
            "Group Discussion - Technology",
            "Group Discussion - Social Issues",
            "Case Study - Consulting",
            "Product Manager Interview",
            "Business Analyst Interview",
            "Data Analyst Interview",
            "UI/UX Design Interview",
            "Digital Marketing Interview"
        ])
    elif category == "🏛️ Government Exams":
        interview_type = st.selectbox("Exam Type:", [
            "UPSC/IAS Prelims & Mains",
            "UPSC CSAT",
            "Banking - IBPS/SBI PO",
            "Banking - Clerk Exam",
            "SSC CGL/CHSL",
            "Railway - RRB NTPC/JE",
            "State PSC/MPSC",
            "Defence - NDA/CDS",
            "Police Exam Prep"
        ])
    elif category == "📐 GATE Preparation":
        interview_type = st.selectbox("GATE Branch:", [
            "GATE - Computer Science (CS/IT)",
            "GATE - Mechanical Engineering",
            "GATE - Civil Engineering",
            "GATE - Electrical Engineering",
            "GATE - Electronics (ECE)",
            "GATE - Chemical Engineering",
            "GATE - Biotechnology",
            "GATE - Data Science & AI"
        ])
    elif category == "🎓 Entrance Exams":
        interview_type = st.selectbox("Entrance Exam:", [
            "JEE Main & Advanced",
            "NEET/Medical Entrance",
            "CLAT/Law Entrance",
            "CAT/MBA Entrance",
            "Core - Mechanical Engineering",
            "Core - Civil Engineering",
            "Core - Electrical Engineering",
            "Core - Electronics (ECE)",
            "Core - Chemical Engineering"
        ])
    elif category == "💰 Finance & Management":
        interview_type = st.selectbox("Finance/Management:", [
            "Finance - Stock Market & Investment",
            "Finance - CA Foundation",
            "Finance - CA Inter/Final",
            "Finance - CFA Certification",
            "Management - MBA Interview",
            "Management - BBA Interview"
        ])
    else:
        interview_type = st.selectbox("Language/Certification:", [
            "GRE/GMAT Prep",
            "IELTS/TOEFL Prep",
            "Certification - AWS",
            "Certification - Google Cloud",
            "Certification - Microsoft Azure",
            "Certification - Data Science"
        ])

    experience = st.selectbox("Level:", [
        "Beginner/Fresher",
        "1-2 years",
        "3-5 years",
        "5+ years"
    ])

    if st.button("🎤 Generate Questions", type="primary"):
        with st.spinner("Preparing..."):
            prompt = f"""Generate 10 {interview_type} questions for {experience} level.
            For each question provide:
            - Ideal answer approach
            - Key points to mention
            - Common mistakes to avoid
            Focus on Indian context and current trends."""
            st.markdown(get_ai_response(prompt))

    st.markdown("---")
    st.subheader("💬 Practice Your Answer")
    question = st.text_input("Type any question:")
    your_answer = st.text_area("Your answer:", height=150)
    if st.button("📊 Evaluate Answer", type="primary"):
        if question and your_answer:
            with st.spinner("Evaluating..."):
                prompt = f"""Question: {question}
                Answer: {your_answer}
                Evaluate and provide:
                1. Score out of 10
                2. What was good
                3. What was missing
                4. Ideal answer
                5. Tips to improve"""
                st.markdown(get_ai_response(prompt))

elif page == "Roadmap":
    st.header("🛣️ Personalized Career Roadmap")
    if st.button("← Back to Home"):
        st.session_state.page = "Home"
        st.rerun()
    current_skills = st.text_area("Your Current Skills:", placeholder="e.g. Python basics, HTML, CSS")
    dream_role = st.text_input("Dream Job Role:", placeholder="e.g. Data Scientist at Google")
    timeline = st.selectbox("Timeline:", ["3 months", "6 months", "1 year", "2 years"])
    if st.button("🗺️ Generate Roadmap", type="primary"):
        if current_skills and dream_role:
            with st.spinner("Creating your roadmap..."):
                prompt = f"""Create detailed career roadmap:
                Current Skills: {current_skills}
                Dream Role: {dream_role}
                Timeline: {timeline}
                Provide month-by-month plan, free resources, projects to build, milestones, salary in India."""
                st.markdown(get_ai_response(prompt))
        else:
            st.warning("Please fill all fields!")

elif page == "Skills":
    st.header("📊 Skills Gap Analyzer")
    if st.button("← Back to Home"):
        st.session_state.page = "Home"
        st.rerun()
    your_skills = st.text_area("Your Current Skills:")
    target_job = st.text_input("Target Job Role:")
    target_company = st.text_input("Target Company (optional):")
    if st.button("🔍 Analyze Gap", type="primary"):
        if your_skills and target_job:
            with st.spinner("Analyzing..."):
                prompt = f"""Skills Gap Analysis:
                Student Skills: {your_skills}
                Target Role: {target_job}
                Target Company: {target_company if target_company else 'Top IT companies'}
                Provide matching skills, missing skills, free resources, time needed, readiness score out of 100."""
                st.markdown(get_ai_response(prompt))

elif page == "Jobs":
    st.header("💡 AI Job Role Suggester")
    if st.button("← Back to Home"):
        st.session_state.page = "Home"
        st.rerun()
    skills = st.text_area("Your Skills & Interests:")
    education = st.text_input("Your Education:", placeholder="e.g. B.E. Computer Science")
    preference = st.selectbox("Work Preference:", [
        "Product Companies", "Service Companies",
        "Startups", "Government/PSU", "Any"
    ])
    if st.button("💡 Suggest Roles", type="primary"):
        if skills:
            with st.spinner("Finding best roles..."):
                prompt = f"""Suggest top 8 job roles for:
                Skills: {skills}
                Education: {education}
                Preference: {preference}
                For each: title, why suits, fresher salary India, top companies, skills needed, 5yr growth."""
                st.markdown(get_ai_response(prompt))

st.markdown("---")
st.markdown("<div style='text-align:center;color:gray;'>🚀 ElevateAI — SDG 4: Quality Education | Free AI career guidance for every student</div>", unsafe_allow_html=True)