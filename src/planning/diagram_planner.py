import json
from src.utils.llm import call_llm


def generate_questions(intent):

    prompt = open("prompts/question_generation.txt").read()

    prompt = prompt.format(intent=intent)

    out = call_llm(prompt)

    try:
        return json.loads(out)
    except:
        return [x.strip() for x in out.split("\n") if x.strip()]


def build_diagram_plan(intent, retriever):

    questions = generate_questions(intent)

    plan = {}

    for q in questions:

        passages = retriever.search(q)

        answer_prompt = f"""
Question:
{q}

Passages:
{passages}

Return concise answer.
"""

        ans = call_llm(answer_prompt)

        plan[q] = ans

    return plan