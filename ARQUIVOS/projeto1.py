import PyPDF2
import os

merger = PyPDF2.PdfMerger()

lista_arquivos = os.listdir("arquivos")
lista_arquivos.sort()

print(lista_arquivos)

for arquivo in lista_arquivos:
    if arquivo.lower().endswith(".pdf"):
        merger.append(os.path.join("arquivos", arquivo))

merger.write("PDF final.pdf")
merger.close()