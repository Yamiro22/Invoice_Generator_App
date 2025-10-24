import logging
import PySimpleGUI as sg
from modules.data_loader import load_order_data
from modules.invoice_generator import generate_invoices

# Setup logging
logging.basicConfig(filename='logs/app.log',
                    level=logging.INFO,
                    format='%(asctime)s | %(levelname)s | %(message)s')

def main():
    sg.theme('LightBlue2')
    layout = [
        [sg.Text('Select Order File:'), sg.Input(), sg.FileBrowse(file_types=(("Excel Files", "*.xlsx"), ("CSV Files", "*.csv")))],
        [sg.Text('Tax (%)'), sg.InputText('10', size=(5, 1))],
        [sg.Button('Generate Invoices'), sg.Exit()]
    ]
    
    window = sg.Window('Invoice Generator', layout)

    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, 'Exit'):
            break
        if event == 'Generate Invoices':
            file_path = values[0]
            tax_rate = float(values[1]) if values[1] else 0
            logging.info(f"Processing file: {file_path}")
            try:
                df = load_order_data(file_path)
                generate_invoices(df, tax_rate)
                sg.popup('✅ Invoices generated successfully!')
            except Exception as e:
                logging.error(f"Error: {e}")
                sg.popup_error(f"Error: {e}")

    window.close()

if __name__ == "__main__":
    main()
