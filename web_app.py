from flask import Flask, request, render_template_string
from app import extract_html

app = Flask(__name__)
PAGE = """<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><title>HTML Text Extractor</title><style>body{font:16px Arial;max-width:900px;margin:40px auto;padding:0 18px;background:#f4f6fa;color:#1f2937}.card{background:white;padding:24px;border-radius:12px;box-shadow:0 2px 12px #0001}textarea{width:100%;min-height:180px;padding:10px;box-sizing:border-box}button{padding:10px 18px;background:#2056a5;color:white;border:0;border-radius:6px}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f0f3f8;padding:14px;border-radius:8px}</style></head><body><div class="card"><h1>Web and Document Scraping</h1><p>Paste HTML source below to extract readable text. This hosted demo processes pasted content only; it does not fetch arbitrary URLs.</p><form method="post"><textarea name="html" required placeholder="Paste HTML source here...">{{html_input}}</textarea><p><button>Extract text</button></p></form>{% if output is not none %}<h2>Extracted text</h2><pre>{{output}}</pre>{% endif %}<p><small>For local URL and HTML/TXT file extraction, see the Python CLI in the GitHub repository. Respect website terms and robots policies.</small></p></div></body></html>"""
@app.get("/health")
def health(): return "ok", 200
@app.route("/", methods=["GET", "POST"])
def index():
    source = request.form.get("html", "")
    output = extract_html(source) if request.method == "POST" else None
    return render_template_string(PAGE, html_input=source, output=output)
