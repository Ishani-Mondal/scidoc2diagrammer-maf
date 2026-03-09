from src.parser.scipdf_parser import SciPDFParser
from src.retrieval.retriever import Retriever
from src.planning.diagram_planner import build_diagram_plan
from src.generation.diagram_generator import generate_diagram_code
from src.refinement.maf_refiner import refine_with_maf


def run(pdf, intent):

    parser = SciPDFParser()

    doc = parser.parse(pdf)

    sections = doc["sections"]

    retriever = Retriever(sections)

    plan = build_diagram_plan(intent, retriever)

    code = generate_diagram_code(intent, plan)

    final_diagram = refine_with_maf(intent, "\n".join(sections), code)

    return final_diagram


if __name__ == "__main__":

    pdf = "SciDoc2DiagramGeneration-Paper.pdf"

    intent = """
Create a bar chart comparing precision of NASH
with the three best baselines on the Reuters dataset.
"""

    run(pdf, intent)