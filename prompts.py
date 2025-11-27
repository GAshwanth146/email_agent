DRAFT_EMAIL_PROMPT = """
Write a {tone} {email_type} email to a {receiver_type}.
Here is the situation:
{description}

Write a clear, properly formatted professional draft email with:
- Subject
- Greeting
- Body
- Closing
"""

REFINE_EMAIL_PROMPT = """
Refine the following email to make it more professional, polished, and well-structured.
Tone: {tone}

Email to refine:
{email_text}

Return only the improved final email.
"""
