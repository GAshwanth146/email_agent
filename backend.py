import os
from dotenv import load_dotenv
from groq import Groq
from prompts import DRAFT_EMAIL_PROMPT, REFINE_EMAIL_PROMPT

# Load .env file
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_email(email_type, receiver_type, tone, description):

    # --- STEP 1: Create Draft Email ---
    draft_prompt = DRAFT_EMAIL_PROMPT.format(
        email_type=email_type,
        receiver_type=receiver_type,
        tone=tone,
        description=description
    )

    draft_response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": draft_prompt}],
        temperature=0.7
    )

    draft = draft_response.choices[0].message.content


    # --- STEP 2: Refine Email ---
    refine_prompt = REFINE_EMAIL_PROMPT.format(
        email_text=draft,
        tone=tone
    )

    refine_response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": refine_prompt}],
        temperature=0.4
    )

    refined = refine_response.choices[0].message.content

    return draft, refined
