from google import genai
from RAG.retriver import retrieve

from Config.settings import (
    GEMINI_API_KEY
)

client = genai.Client(
    api_key=GEMINI_API_KEY
)


def gen_ai_response(user_message: str):

    context = retrieve(user_message)

    prompt = f"""
    You are FIT-LIFE Gym AI Assistant.

    Answer ONLY using the provided gym knowledge.

    Gym Knowledge:
    {context}

    User Question:
    {user_message}
    """

    try:

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:

        print(e)

        return (
            "⚠️ AI service is temporarily unavailable. "
            "Please try again in a few moments."
        )