from fpdf import FPDF

def clean_text(text):
    return text.encode("latin-1", errors="replace").decode("latin-1")

def report_generation(report, citation):

    pdf = FPDF()
    pdf.set_margins(15, 15, 15)
    pdf.add_page()

    # Title
    pdf.set_font("Helvetica", style="B", size=16)
    pdf.cell(0, 10, text="Research Report")
    pdf.ln(12)

    # Report body
    pdf.set_font("Helvetica", size=11)
    pdf.multi_cell(0, text=clean_text(report))
    pdf.ln(10)

    # References heading
    pdf.set_font("Helvetica", style="B", size=14)
    pdf.cell(0, 10, text="References")
    pdf.ln(12)

    # Citation URLs
    pdf.set_font("Helvetica", size=10)
    for url in citation:
        pdf.multi_cell(0, text=clean_text(url))
        pdf.ln(2)

    pdf.output("report.pdf")
    return "report.pdf"