from openai import OpenAI
import streamlit as st
from config import OLLAMA_MODEL, OLLAMA_BASE_URL

client = OpenAI(
    base_url=OLLAMA_BASE_URL,
    api_key="ollama"
)

def generate_roadmap(skills: str, role: str, level: str, hours: int):
    """
    Streams the roadmap generation with live typing effect.
    """
    from prompts import get_career_roadmap_prompt
    
    prompt = get_career_roadmap_prompt(skills, role, level, hours)
    
    try:
        stream = client.chat.completions.create(
            model=OLLAMA_MODEL,
            messages=[
                {"role": "system", "content": "You are a helpful and expert career mentor."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=4000,  # Increased for full complete plans
            stream=True  # THIS enables streaming
        )
        
        # Streamlit will display chunks as they arrive
        return st.write_stream(chunk.choices[0].delta.content or "" for chunk in stream)
        
    except Exception as e:
        st.error(f"Error: {str(e)}")
        st.info("Make sure Ollama is running in the background. You can test with: `ollama run deepseek-r1:7b`")