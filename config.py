import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # The words come from Groq if there is a Groq key, otherwise from the Aria address of the hackathon
    GROQ_API_KEY=os.environ.get('GROQ_API_KEY')
    ARIA_BASE_URL='https://api.groq.com/openai/v1' if GROQ_API_KEY else os.environ.get('ARIA_BASE_URL')
    ARIA_API_KEY=GROQ_API_KEY or os.environ.get('ARIA_API_KEY') or 'missing'
    ARIA_MODEL='openai/gpt-oss-120b' if GROQ_API_KEY else 'aria'
    AI_OFF='The AI is not available right now. Everything else in this app still works.'
    ALLEGRO_API_KEY=os.environ.get('ALLEGRO_API_KEY')
    OPENAI_API_KEY=os.environ.get('OPENAI_API_KEY')
