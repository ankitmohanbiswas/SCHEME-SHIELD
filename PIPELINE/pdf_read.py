from pypdf import PdfReader
def load_pdf(path):
    a=PdfReader(path)
    t=""
    for page in a.pages:
        t+=page.extract_text()+"\n"
    return t
