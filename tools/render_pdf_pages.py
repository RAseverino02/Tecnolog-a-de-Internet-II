from pathlib import Path
import math

from PIL import Image, ImageDraw
import pypdfium2 as pdfium


pdf_path = Path("Guia_Defensa_Sistema_Empleados.pdf")
out_dir = Path("rendered_pdf_guia")
out_dir.mkdir(exist_ok=True)

pdf = pdfium.PdfDocument(str(pdf_path))
page_paths = []
for index, page in enumerate(pdf):
    bitmap = page.render(scale=1.5)
    image = bitmap.to_pil()
    path = out_dir / f"page-{index + 1:02d}.png"
    image.save(path)
    page_paths.append(path)

thumbs = []
for path in page_paths:
    img = Image.open(path).convert("RGB")
    img.thumbnail((360, 470))
    canvas = Image.new("RGB", (380, 500), "white")
    x = (380 - img.width) // 2
    canvas.paste(img, (x, 10))
    draw = ImageDraw.Draw(canvas)
    draw.text((12, 475), path.stem.replace("page-", "Pagina "), fill="black")
    thumbs.append(canvas)

cols = 2
rows = math.ceil(len(thumbs) / cols)
sheet = Image.new("RGB", (cols * 380, rows * 500), "white")
for i, thumb in enumerate(thumbs):
    sheet.paste(thumb, ((i % cols) * 380, (i // cols) * 500))

sheet_path = out_dir / "contact-sheet.png"
sheet.save(sheet_path)
print(f"pages={len(page_paths)}")
print(sheet_path)
