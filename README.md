# Web and Document Scraping

**Live demo:** https://web-document-scraping-demo.onrender.com

Extracts visible text from public HTML pages and local HTML/TXT documents. The hosted demo processes pasted HTML source only; it does not fetch arbitrary URLs. Respect site terms and robots policies. No PDF/DOCX or JavaScript rendering.

## Windows setup

```powershell
py -m venv .venv
.venv\\Scripts\\python.exe -m pip install -r requirements.txt
.venv\\Scripts\\python.exe app.py
```

## Tests

```powershell
.venv\\Scripts\\python.exe -m pip install -r requirements-dev.txt
.venv\\Scripts\\python.exe -m pytest
```

Reconstructed learning project. Review, customize and understand the code before presenting it in interviews.
