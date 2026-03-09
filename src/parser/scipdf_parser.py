import scipdf

MODEL = "gpt-4o"

MAX_ITER = 5
TARGET_SCORE = 4.5

GROBID_URL = "http://127.0.0.1:8070"

EMBED_MODEL = "all-MiniLM-L6-v2"


class SciPDFParser:

    def parse(self, pdf_path):

        parsed = scipdf.parse_pdf_to_dict(
            pdf_path,
            grobid_url=GROBID_URL
        )

        if parsed is None:
            raise RuntimeError("SciPDF parsing failed.")

        sections = []
        figures = []
        tables = []

        for sec in parsed.get("sections", []):
            text = sec.get("text")
            if text:
                sections.append(text)

        for fig in parsed.get("figures", []):
            caption = fig.get("caption") or fig.get("content")
            if caption:
                figures.append(caption)

        for tab in parsed.get("tables", []):
            caption = tab.get("caption") or tab.get("content")
            if caption:
                tables.append(caption)

        return {
            "sections": sections,
            "figures": figures,
            "tables": tables
        }