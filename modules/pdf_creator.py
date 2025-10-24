from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
import os

def create_invoice_pdf(data, output_folder):
    """Creates a simple PDF invoice."""
    customer = data['customer']
    pdf_path = os.path.join(output_folder, f"{customer.replace(' ', '_')}_invoice.pdf")
    c = canvas.Canvas(pdf_path, pagesize=A4)

    c.setFont("Helvetica-Bold", 14)
    c.drawString(30*mm, 270*mm, "INVOICE")
    c.setFont("Helvetica", 12)
    c.drawString(30*mm, 260*mm, f"Customer: {customer}")

    y = 245
    for item in data["items"]:
        c.drawString(30*mm, y*mm, f"{item['Item']} x{item['Quantity']} @ {item['Unit Price']} JD")
        y -= 7

    c.setFont("Helvetica-Bold", 12)
    c.drawString(30*mm, (y-5)*mm, f"Subtotal: {data['subtotal']:.2f} JD")
    c.drawString(30*mm, (y-12)*mm, f"Tax: {data['tax']:.2f} JD")
    c.drawString(30*mm, (y-19)*mm, f"Total: {data['total']:.2f} JD")

    c.showPage()
    c.save()
