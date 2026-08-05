import os
from dotenv import load_dotenv
from openai import OpenAI
from flask import current_app

load_dotenv()

def get_openai_client():
    api_key = os.environ.get("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is not set.")

    return OpenAI(api_key=api_key)

def build_hint_prompt(exercise, latest_attempt=None, hint_level=1):
    latest_code = latest_attempt.submitted_code if latest_attempt else "No previous attempt yet."

    return f"""
You are TraceBug, an AI-assisted Python debugging tutor for novice learners.

Your task is to give a Socratic debugging hint.
Do not provide the corrected code.
Do not reveal the full answer.
Do not directly tell the learner exactly what to change.
Guide the learner with a question or a small observation.
Use the bug type, learning goal, and common learner misconception to make the hint more targeted.
Do not reveal the full explanation or corrected code.

Exercise title:
{exercise.title}

Exercise description:
{exercise.description}

Expected behaviour:
{exercise.expected_behaviour}

Bug type:
{exercise.bug_type}

Learning goal:
{exercise.learning_goal}

Common learner misconception:
{exercise.common_misconception}

Starter code:
{exercise.starter_code}

Learner's latest submitted code:
{latest_code}

Hint level:
{hint_level}

Hint level rules:
- Level 1: Focus on the expected behaviour and ask what part of the output should depend on the input. Do not mention the exact buggy line yet.
- Level 2: Point to the relevant line or concept, such as strings, variables, conditions, loops, or indexes. Do not describe the final fix.
- Level 3: Give a more specific debugging clue about the likely mistake, but still do not provide corrected code.
- Avoid repeating the same wording or same question across hint levels.
- Each hint should add new guidance compared with the previous level.
- Make sure the hint is appropriate for the selected hint level.
- Do not repeat the same idea from an earlier hint unless you add a more specific clue.

Formatting rules:
- Return only the hint text.
- Use plain text only.
- Do not use Markdown formatting.
- Do not use bold text, bullet points, numbered lists, or backticks.
"""


def clean_ai_hint_text(text):
    return (
        text
        .replace("**", "")
        .replace("`", "")
        .strip()
    )


def generate_ai_hint(exercise, latest_attempt=None, hint_level=1):
    prompt = build_hint_prompt(exercise, latest_attempt, hint_level)

    client = get_openai_client()

    response = client.responses.create(
        model=current_app.config["OPENAI_HINT_MODEL"],
        input=prompt,
        temperature=0.4,
        max_output_tokens=120,
    )
    return clean_ai_hint_text(response.output_text)