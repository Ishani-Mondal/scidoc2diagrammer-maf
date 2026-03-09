import json
from src.utils.llm import call_llm


def evaluate(intent):

    template = open("prompts/completeness_critic.txt").read()

    prompt = template.format(intent=intent)

    out = call_llm(prompt)

    try:
        return json.loads(out)
    except:
        return {"score": 3, "feedback": out}