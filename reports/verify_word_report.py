from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent / ".pydeps"))
from docx import Document
from zipfile import ZipFile

path = Path(__file__).parent / "Lab6_Report_Updated.docx"
doc = Document(path)
body_text = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
images = [n for n in ZipFile(path).namelist() if n.startswith("word/media/")]
rels = ZipFile(path).read("word/_rels/document.xml.rels").decode("utf-8")
print("opens_with_python_docx=True")
print("page=A4", doc.sections[0].page_width.cm, "x", doc.sections[0].page_height.cm)
print("images=", len(images), "tables=", len(doc.tables), "external_links=", rels.count("TargetMode="))
print("cover_has_university=", any("Луцький національний технічний університет" in p for p in body_text))
print("cover_has_department=", any("Кафедра інженерії програмного забезпечення" in p for p in body_text))
print("last_body_paragraph=", body_text[-1])
print("file_bytes=", path.stat().st_size)
