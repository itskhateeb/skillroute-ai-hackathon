import streamlit as st
from utils import generate_roadmap
from config import APP_TITLE, APP_SUBTITLE, APP_DESCRIPTION

# Page configuration
st.set_page_config(
    page_title="SkillRoute AI",
    page_icon="🛤️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Header with logo
col1, col2 = st.columns([1, 5])
with col1:
    try:
        st.image("assets/logo.png", width=130)
    except:
        st.markdown("# 🛤️")
with col2:
    st.title(APP_TITLE)
    st.markdown(f"### {APP_SUBTITLE}")

st.markdown(APP_DESCRIPTION)
st.markdown("*Built for **Missing Amps Winter Classic 2025** 🏆*")

st.divider()

# Quick demo presets
st.info("👇 **Quick Demos** – Click to auto-fill and see the magic!")
col_p1, col_p2, col_p3 = st.columns(3)
with col_p1:
    if st.button("Beginner → Data Scientist", use_container_width=True):
        st.session_state.preset = ("Python basics", "Data Scientist", "Beginner", 3)
with col_p2:
    if st.button("Intermediate → AI Engineer", use_container_width=True):
        st.session_state.preset = ("Python, Pandas, Machine Learning basics", "AI Engineer", "Intermediate", 4)
with col_p3:
    if st.button("Beginner → Web Developer", use_container_width=True):
        st.session_state.preset = ("HTML, CSS", "Frontend Developer", "Beginner", 2)

# Default values from preset or empty
if 'preset' in st.session_state:
    default_skills, default_role, default_level, default_hours = st.session_state.preset
    # Clear preset after use so user can edit freely
    del st.session_state.preset
else:
    default_skills = ""
    default_role = ""
    default_level = "Beginner"
    default_hours = 3

# Input form
with st.form("user_input", clear_on_submit=False):
    st.markdown("### 📋 Tell me about your career goals")
    
    col1, col2 = st.columns(2)
    with col1:
        skills = st.text_input(
            "Current Skills (comma-separated)",
            value=default_skills,
            placeholder="e.g., Python, Git, Excel, JavaScript",
            help="List everything you know, even basics!"
        )
        role = st.text_input(
            "Target Role",
            value=default_role,
            placeholder="e.g., Data Analyst, Fullstack Developer, AI Engineer"
        )
    
    with col2:
        level = st.selectbox(
            "Experience Level",
            options=["Beginner", "Intermediate", "Advanced"],
            index=["Beginner", "Intermediate", "Advanced"].index(default_level)
        )
        hours = st.slider(
            "Daily Study Hours Available",
            min_value=1,
            max_value=8,
            value=default_hours,
            help="Be realistic – consistency beats intensity!"
        )
    
    submitted = st.form_submit_button("🚀 Generate My Personalized Roadmap", use_container_width=True, type="primary")

# Generate roadmap with streaming
if submitted:
    if not skills.strip() or not role.strip():
        st.error("⚠️ Please fill in your current skills and target role.")
    else:
        st.markdown("## 📝 Your Personalized Career Roadmap")
        st.markdown("*Your AI mentor is thinking and writing just for you...*")
        
        with st.spinner("Crafting your custom plan..."):
            generate_roadmap(skills.strip(), role.strip(), level, hours)
        
        st.success("✅ Roadmap Complete! Screenshot or save this page 🎉")
        st.balloons()

# Footer
st.markdown("---")
st.caption(
    "🔒 Powered by **local AI** (Ollama + DeepSeek-R1:7b) • 100% Free • No data leaves your computer • "
    "Made with ❤️ by [@itskhateeb](https://github.com/itskhateeb)"
)