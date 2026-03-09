import json
import subprocess
from src.utils.llm import call_llm


def generate_diagram_code(intent, plan):

    template = open("prompts/diagram_generation.txt").read()

    prompt = template.format(
        intent=intent,
        plan=json.dumps(plan, indent=2)
    )

    return call_llm(prompt)


def render_diagram(code):

    with open("diagram_script.py", "w") as f:
        f.write(code)

    subprocess.run(["python", "diagram_script.py"])

    return "diagram.png"