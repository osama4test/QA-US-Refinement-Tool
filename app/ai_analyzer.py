import json
from openai import OpenAI
from app.utils import clean_ai_output


def analyze_story(user_story, openai_key):
    client = OpenAI(api_key=openai_key)

    structured_prompt = f"""
You are a Senior QA Lead participating in a refinement meeting.

Analyze the following user story:

\"\"\"{user_story}\"\"\"

Return ONLY valid JSON:

{{
  "missing_acceptance_criteria": [],
  "questions_for_product_owner": []
}}

Focus on:
- Functional clarity
- Edge cases
- Error handling
- Integration risks
- Validation gaps
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=structured_prompt
    )

    cleaned = clean_ai_output(response.output_text)
    return json.loads(cleaned)
