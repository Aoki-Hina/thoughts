from pathlib import Path
from docx import Document
import html

input_file = Path("文章1.docx")
output_file = Path("article-3-body.html")

doc = Document(input_file)

html_paragraphs = []

def convert_run(run):
    text = html.escape(run.text)

    # Word 里的 Shift+Enter 通常会在 run.text 中表现为 \n
    text = text.replace("\n", "<br>\n")

    if run.bold:
        text = f"<strong>{text}</strong>"

    if run.italic:
        text = f"<em>{text}</em>"

    return text

for para in doc.paragraphs:
    parts = []

    for run in para.runs:
        parts.append(convert_run(run))

    content = "".join(parts).strip()

    if content:
        html_paragraphs.append(f"<p>{content}</p>")

output_file.write_text("\n\n".join(html_paragraphs), encoding="utf-8")

print(f"已生成：{output_file}")