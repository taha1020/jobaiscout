from groq import Groq
import json

from app.core.config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)


async def analyze_cv(cv_text: str):

    prompt = f"""
    
    You are an expert AI career analyst.

    Analyze this CV deeply.

    Extract:
    - Full Name
    - Skills
    - Experience Level
    - Years of Experience
    - Strengths
    - Weaknesses
    - Best Job Roles
    - Career Summary

    Return ONLY valid JSON.

    CV:
    {cv_text}

    """

    try:

        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3
        )

        response_text = completion.choices[0].message.content

        cleaned = response_text.replace(
            "```json", ""
        ).replace(
            "```", ""
        )

        return json.loads(cleaned)

    except Exception as e:

        return {
            "error": str(e)
        }