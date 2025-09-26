from newspaper import Article
import fitz
import docx

def extract_article_text(url):
    article = Article(url)
    article.download()
    article.parse()
    return article.text

def extract_pdf_text(file_path):
    text = ""
    with fitz.open(file_path) as doc:
        for page in doc:
            text += page.get_text()
    return text

def extract_docx_text(file_path):
    doc = docx.Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])
