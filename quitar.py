import pikepdf
with pikepdf.open("hoja3.pdf", password="ta16ver") as pdf:
    pdf.save("hoja3_b.pdf")
    