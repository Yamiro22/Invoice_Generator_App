# 🧾 Invoice Generator App

### **📌 Overview**

The **Invoice Generator App** is a desktop tool that automatically converts Excel or CSV order files into **branded PDF invoices** — complete with itemized details, tax calculations, and totals.

It’s designed for **freelancers, small businesses, and accountants** who want to quickly generate professional invoices without manual formatting.

Built using **Python, ReportLab, OpenPyXL, and PySimpleGUI** , this app combines automation, design, and ease of use.

---

## 🚀 Features

✅ Import Excel or CSV order files

✅ Generate individual PDF invoices per customer

✅ Apply custom tax rates

✅ Automatic folder organization for generated invoices

✅ Built-in logging for error tracking

✅ User-friendly GUI interface

---

## 🧱 Folder Structure

```
Invoice_Generator_App/
│
├── data/                 # Input Excel/CSV files
│   └── sample_orders.xlsx
│
├── output/               # Generated invoices
│   └── invoices/
│
├── logs/                 # Log files
│   └── app.log
│
├── modules/              # Core logic modules
│   ├── data_loader.py
│   ├── invoice_generator.py
│   └── pdf_creator.py
│
├── main.py               # Application entry point
├── requirements.txt      # Python dependencies
├── .gitignore            # Ignore unwanted files
├── LICENSE.txt           # MIT License
└── README.md             # Project documentation
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/Invoice_Generator_App.git
cd Invoice_Generator_App
```

### 2️⃣ Create a Virtual Environment

```bash
py -3.12 -m venv .venv
.venv\Scripts\activate   # (Windows)
# source .venv/bin/activate  (Linux/Mac)
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the App

```bash
python main.py
```

---

## 🧩 Example Input (sample_orders.xlsx)

| Customer Name | Item         | Quantity | Unit Price |
| ------------- | ------------ | -------- | ---------- |
| Ahmed Ali     | Solar Kit    | 2        | 25         |
| Ahmed Ali     | Battery Pack | 1        | 15         |
| Lina Youssef  | Robot Kit    | 3        | 30         |
| Lina Youssef  | Tools Set    | 1        | 10         |

---

## 🧾 Generated Output

Each invoice is created as a **PDF file** in the `/output/invoices` folder.

Example:

```
Ahmed_Ali_invoice.pdf
Lina_Youssef_invoice.pdf
```

Each PDF includes:

- Customer Name
- List of Items
- Quantity & Unit Price
- Subtotal + Tax + Total

---

## 🧰 Tech Stack

| Component            | Technology            |
| -------------------- | --------------------- |
| Programming Language | Python 3.12           |
| GUI                  | PySimpleGUI           |
| PDF Generation       | ReportLab             |
| Excel Handling       | OpenPyXL / Pandas     |
| Logging              | Python logging module |

---

## 🧠 Future Enhancements

- Add **company logo** to invoice header
- Support **multiple currencies**
- Add **email sending feature** (SMTP integration)
- Create **invoice summary dashboard** using Streamlit

---

## 👤 Author

**Mohammed Yamin**

📍 Amman, Jordan

💼 Talent Acquisition Specialist & Python Developer

📧 [moyamingo1234@gmail.com](mailto:moyamingo1234@gmail.com)

---

## 📜 License

This project is licensed under the **MIT License** — see [LICENSE.txt](https://chatgpt.com/c/LICENSE.txt) for details.
