MODEL = "gpt-4o"

MAX_ITER = 5
TARGET_SCORE = 4.5

GROBID_URL = "http://127.0.0.1:8070"

EMBED_MODEL = "all-MiniLM-L6-v2"
from src.critics import completeness, faithfulness, layout
from src.generation.diagram_generator import render_diagram
from src.utils.llm import call_llm


def refine_with_maf(intent, document, code):

    for step in range(MAX_ITER):

        diagram = render_diagram(code)

        c = completeness.evaluate(intent)
        f = faithfulness.evaluate(document)
        l = layout.evaluate()

        if min(c["score"], f["score"], l["score"]) >= TARGET_SCORE:
            break

        feedback = {
            "completeness": c["feedback"],
            "faithfulness": f["feedback"],
            "layout": l["feedback"]
        }

        prompt = f"""
Improve diagram code.

Original code:
{code}

Feedback:
{feedback}
"""

        code = call_llm(prompt)

    return diagram