import asyncio
import nbformat
from nbconvert import WebPDFExporter

# повертаємо цикл подій, що вміє запускати підпроцеси (потрібно Playwright)
asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

nb = nbformat.read('Lab9/ЛР9_Яцишин_Роман_варіант_19.ipynb', as_version=4)
pdf_bytes, _ = WebPDFExporter().from_notebook_node(nb)

with open('Lab9/ЛР9_Яцишин_Роман_варіант_19.pdf', 'wb') as f:
    f.write(pdf_bytes)
print('Готово: Lab9/ЛР9_Яцишин_Роман_варіант_19.pdf')