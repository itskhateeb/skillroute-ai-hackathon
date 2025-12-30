import streamlit as st
from utils import generate_roadmap
from config import APP_TITLE, APP_SUBTITLE, APP_DESCRIPTION

# Page config
st.set_page_config(page_title="SkillRoute AI", page_icon="🛤️", layout="centered")

# Header
st.title(APP_TITLE)
st.markdown(f"### {APP_SUBTITLE}")
st.markdown(APP_DESCRIPTION)

st.divider()

# Input form
with st.form("user_input"):
    col1, col2 = st.columns(2)
    with col1:
        skills = st.text_input(
            "Current Skills",
            placeholder="e.g., Python, HTML, Git, Excel",
            help="List your skills separated by commas"
        )
        role = st.text_input(
            "Target Role",
            placeholder="e.g., Data Scientist, Frontend Developer, AI Engineer"
        )
    
    with col2:
        level = st.selectbox(
            "Experience Level",
            options=["Beginner", "Intermediate", "Advanced"]
        )
        hours = st.slider(
            "Daily Study Hours Available",
            min_value=1,
            max_value=8,
            value=3,
            help="How many hours can you dedicate each day?"
        )
    
    submitted = st.form_submit_button("🚀 Generate My Personalized Roadmap")

if submitted:
    if not skills.strip() or not role.strip():
        st.error("Please fill in your current skills and target role.")
    else:
        with st.spinner("🤖 Your AI Career Mentor is crafting your roadmap... (this may take 20-60 seconds)"):
            roadmap = generate_roadmap(skills, role, level, hours)
        
        st.success("Your Personalized Roadmap is Ready! 🎉")
        st.markdown(roadmap)

# Footer
st.markdown("---")
st.caption("Powered by local AI (Ollama + DeepSeek-R1:7b) • 100% Free & Private • Built for Missing Amps Winter Classic 2025")