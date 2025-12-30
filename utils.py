from openai import OpenAI
from config import OLLAMA_MODEL, OLLAMA_BASE_URL

# Create OpenAI-compatible client for Ollama (local)
client = OpenAI(
    base_url=OLLAMA_BASE_URL,
    api_key="ollama"  # Required but ignored by Ollama
)

def generate_roadmap(skills: str, role: str, level: str, hours: int) -> str:
    """
    Calls the local Ollama model to generate the personalized career roadmap.
    """
    from prompts import get_career_roadmap_prompt
    
    prompt = get_career_roadmap_prompt(skills, role, level, hours)
    
    try:
        response = client.chat.completions.create(
            model=OLLAMA_MODEL,
            messages=[
                {"role": "system", "content": "You are a helpful and expert career mentor."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=3000
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error generating roadmap: {str(e)}\n\nPlease ensure Ollama is running with: `ollama serve` in a separate terminal."