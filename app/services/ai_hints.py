import os
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def build_hint_prompt(exercise, latest_attempt=None, hint_level=1):
    latest_code = latest_attempt.submitted_code if latest_attempt else "No previous attempt yet."

    return f"""
You are CodeGuide, an AI-assisted Python debugging tutor for novice learners.

Your task is to give a Socratic debugging hint.
Do not provide the corrected code.
Do not reveal the full answer.
Do not directly tell the learner exactly what to change.
Guide the learner with a question or a small observation.

Exercise title:
{exercise.title}

Exercise description:
{exercise.description}

Expected behaviour:
{exercise.expected_behaviour}

Starter code:
{exercise.starter_code}

Learner's latest submitted code:
{latest_code}

Hint level:
{hint_level}

Hint level rules:
- Level 1: give a broad conceptual question.
- Level 2: point the learner toward the relevant area of the code.
- Level 3: give a more specific hint, but still do not give the full solution.

Return only the hint text.
"""

def generate_ai_hint(exercise, latest_attempt=None, hint_level=1):
    prompt = build_hint_prompt(exercise, latest_attempt, hint_level)

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt,
        temperature=0.4,
        max_output_tokens=120,
    )
    return response.output_text.strip()