from pypdf import PdfReader

def extract_text(file):
    if file.name.lower().endswith(".txt"):
        return file.getvalue().decode("utf-8", errors="ignore")

    reader = PdfReader(file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text
