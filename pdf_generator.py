from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_complaint_pdf(complaint):
    file_name = f"complaint_{complaint[0]}.pdf"
    c = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4

    text = c.beginText(40, height - 50)
    text.setFont("Helvetica", 11)

    labels = [
    ("Complaint ID", complaint[0]),
    ("Issue", complaint[1]),
    ("Category", complaint[2]),
    ("Department", complaint[3]),
    ("Priority", complaint[4]),
    ("Resolution Time", complaint[5]),
    ("Status", complaint[6])
]


    for label, value in labels:
        text.textLine(f"{label}: {value}")
        text.textLine("")

    c.drawText(text)
    c.showPage()
    c.save()

    return file_name
