"""Typeset the theorem section and add running heads and page numbers."""
from io import BytesIO
from pathlib import Path
import os
import subprocess
import tempfile

from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "output/pdf/13bc.pdf"
TITLE = "Cyclotomic carries and signed reconstruction"
TOPICS = ["Extraction", "Precision", "Reconstruction", "Primitive values",
          "Arithmetic input", "Application to E34"]


def furniture(width, height, number, topic):
    data = BytesIO()
    pen = Canvas(data, pagesize=(width, height), invariant=1)
    margin = 28 * 72 / 25.4
    pen.setFillColorRGB(.08, .18, .27)
    pen.setFont("Helvetica-Bold", 9)
    pen.drawString(margin, height - 45, "WITT CARRY ATLAS")
    pen.setFont("Helvetica", 9)
    pen.drawRightString(width - margin, height - 45, "CHAPTER 13     /     " + topic.upper())
    pen.setStrokeColorRGB(.69, .77, .79)
    pen.setLineWidth(.55)
    for y in (height - 55, 53):
        pen.line(margin, y, width - margin, y)
    pen.drawString(margin, 37, TITLE)
    pen.setFont("Helvetica-Bold", 9)
    pen.drawRightString(width - margin, 37, f"{number}    /    {len(TOPICS)}")
    pen.save()
    return PdfReader(data).pages[0]


def main():
    with tempfile.TemporaryDirectory() as tmp:
        result = subprocess.run(
            ["pdflatex", "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode",
             f"-output-directory={tmp}", "13bc.tex"], cwd=HERE, text=True,
            env=dict(os.environ, SOURCE_DATE_EPOCH="1704067200", FORCE_SOURCE_DATE="1"),
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if result.returncode or "Overfull" in result.stdout or "Missing character" in result.stdout:
            raise SystemExit(result.stdout)
        doc = PdfReader(Path(tmp) / "13bc.pdf")
        if len(doc.pages) != len(TOPICS):
            raise SystemExit("Page breaks have changed. Review the section layout.")
        writer = PdfWriter()
        writer.add_metadata({"/Title": TITLE, "/Author": "Witt Carry Atlas"})
        for i, (page, topic) in enumerate(zip(doc.pages, TOPICS), 1):
            page.merge_page(furniture(float(page.mediabox.width), float(page.mediabox.height), i, topic))
            writer.add_page(page)
            writer.add_outline_item(topic, i-1)
        OUT.parent.mkdir(parents=True, exist_ok=True)
        writer.write(OUT)
        for i, page in enumerate(PdfReader(OUT).pages, 1):
            text = page.extract_text()
            if "WITT CARRY ATLAS" not in text or len(text) < 900:
                raise SystemExit(f"Missing text on page {i}")
        print(f"Typeset {len(doc.pages)} pages in {OUT}")


if __name__ == "__main__":
    main()
