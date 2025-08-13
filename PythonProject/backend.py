from langchain_google_genai import ChatGoogleGenerativeAI
from config import GEMINI_API_KEY

# Gemini LLM with LangSmith tracing automatically enabled via env vars
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=GEMINI_API_KEY,
    temperature=0.7
)

def analyze_intent(user_characters: str) -> str:
    """Recognize what the user wants from their character description."""
    prompt = f"You are an intent recognizer. User characters: {user_characters}. Explain in one sentence what they want."
    response = llm.invoke(prompt)
    return str(response.content) if hasattr(response, "content") else str(response)

def generate_thinking_steps(user_characters: str) -> list:
    """Simulate thinking steps in human-readable form."""
    steps_prompt = f"""
    You are a creative assistant. Break down in 4-5 short bullet points how you would create a story
    based on these characters: {user_characters}.
    Do NOT write the story yet — only list the thought steps.
    """
    response = llm.invoke(steps_prompt)
    text = str(response.content) if hasattr(response, "content") else str(response)
    return [line.strip("✅ ").strip() for line in text.split("\n") if line.strip()]

def create_story(user_characters: str) -> str:
    """Generate the final creative story."""
    story_prompt = f"Write a creative, engaging short story based on these characters: {user_characters}."
    response = llm.invoke(story_prompt)
    return str(response.content) if hasattr(response, "content") else str(response)
