import os
from modules.pdf_creator import create_invoice_pdf

def generate_invoices(df, tax_rate):
    """Generates individual PDF invoices from DataFrame."""
    output_folder = "output/invoices"
    os.makedirs(output_folder, exist_ok=True)

    for customer, group in df.groupby("Customer Name"):
        subtotal = (group["Quantity"] * group["Unit Price"]).sum()
        tax = subtotal * (tax_rate / 100)
        total = subtotal + tax
        invoice_data = {
            "customer": customer,
            "items": group.to_dict("records"),
            "subtotal": subtotal,
            "tax": tax,
            "total": total
        }
        create_invoice_pdf(invoice_data, output_folder)
