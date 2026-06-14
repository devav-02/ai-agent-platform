from google import genai
from RAG.retriver import retrieve # IMORT THE LIBIRRAY OF THE RAG FOR RETIRVATION

from Config.settings import (
    GEMINI_API_KEY
)

client = genai.Client(  # GET THE GEMMNNI API KEY FORM .ENV
    api_key=GEMINI_API_KEY
)


# THIS IS THE PREDEFINE MESSG FOR THE BOT
def get_ai_response(user_message: str): 
    context = retrieve(user_message)
    print(context)

    prompt = f"""
    You are FTI-LIFE Gym AI Assistant.

       You MUST answer ONLY from the provided knowledge.

       If the answer exists in the knowledge, use it exactly.

       Do NOT make assumptions.
       Do NOT recommend websites.
       Do NOT invent information.

KNOWLEDGE:

{context}


QUESTION:
{user_message}
    
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash", # HERE IAM USING GEMMNI 2.5 FLASH  FOR CONVERSATION
        contents=prompt,
    )

    return response.text



# HERE IAM CONNECTIN THE RAG + GEMMINI FOR EXTRACING THE KNOLEDGW IN THAT FILE


def gen_ai_response(user_message: str):
    
    context = retrieve(user_message)
    
    
    prompt = f"""You are FTI-LIFE Gym AI Assistant.

    Answer ONLY using the provided gym knowledge.

    Gym Knowledge:
    {context}

    User Question:s
    {user_message}
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",  # gemmni model for the conversation
        contents=prompt,
    )

    return response.text