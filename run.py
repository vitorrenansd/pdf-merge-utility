from pypdf import PdfReader, PdfWriter
import tkinter as tk
from tkinter import filedialog, messagebox

def unificar_pdfs():
    arquivos = filedialog.askopenfilenames(
        title="Selecione os PDFs a serem unificados",
        filetypes=[("PDF files", "*.pdf")]
    )
    if not arquivos:
        return

    destino = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")]
    )
    if not destino:
        return

    writer = PdfWriter()

    try:
        for pdf in arquivos:
            reader = PdfReader(pdf)
            for page in reader.pages:
                writer.add_page(page)
        with open(destino, "wb") as f:
            writer.write(f)
        messagebox.showinfo("Concluido", f"Pdfs unificados, arquivo pronto em {destino}")
    except Exception as e:
        messagebox.showerror("Erro", str(e))


print("\nPDF MERGE UTILITY - Please wait...")
unificar_pdfs()
