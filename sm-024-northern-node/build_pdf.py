#!/usr/bin/env python3
"""Build SM-024.pdf from SM-024.md (memo layout, A4, embedded DejaVu fonts).

Requires: pip install markdown xhtml2pdf
Usage: python3 build_pdf.py
"""

import os
import re

import markdown
from xhtml2pdf import pisa

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "SM-024.md")
OUT = os.path.join(HERE, "SM-024.pdf")
FONTS = os.path.join(HERE, "build", "fonts")

with open(SRC, encoding="utf-8") as f:
    text = f.read()

body = markdown.markdown(text, extensions=["tables"])

body = body.replace("<table>", '<table class="memo-table">')

HTML = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
@font-face { font-family: DejaVu; src: url('build/fonts/DejaVuSans.ttf'); }
@font-face { font-family: DejaVu; src: url('build/fonts/DejaVuSans-Bold.ttf'); font-weight: bold; }
@font-face { font-family: DejaVu; src: url('build/fonts/DejaVuSans-Oblique.ttf'); font-style: italic; }
@font-face { font-family: DejaVu; src: url('build/fonts/DejaVuSans-BoldOblique.ttf'); font-weight: bold; font-style: italic; }

@page {
    size: a4 portrait;
    margin: 2.3cm 2.1cm 2.4cm 2.1cm;
    @frame footer_frame {
        -pdf-frame-content: footer_content;
        left: 2.1cm; width: 17cm; top: 26.2cm; height: 1cm;
    }
}

body { font-family: DejaVu; font-size: 9.5pt; line-height: 1.45; color: #1a1a1a; }

h1 { font-size: 15pt; margin: 14pt 0 6pt 0; }
h2 { font-size: 11.5pt; margin: 14pt 0 5pt 0; padding-bottom: 2pt; border-bottom: 0.6pt solid #999999; }
h3 { font-size: 10.5pt; margin: 10pt 0 4pt 0; }

p { margin: 4pt 0 7pt 0; text-align: justify; }
ul { margin: 2pt 0 7pt 0; }
li { margin: 0 0 3pt 0; }

table.memo-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 8.3pt;
    margin: 6pt 0 9pt 0;
    -pdf-keep-in-frame-mode: shrink;
}
table.memo-table th {
    background-color: #ececec;
    border: 0.5pt solid #8a8a8a;
    padding: 3pt 4pt;
    text-align: left;
    font-weight: bold;
}
table.memo-table td {
    border: 0.5pt solid #8a8a8a;
    padding: 3pt 4pt;
    vertical-align: top;
}

#footer_content { font-size: 8pt; color: #555555; text-align: center; }
</style>
</head>
<body>
__BODY__
<div id="footer_content">
SM-024 · The Northern Node · Working Draft v0.3 · 2026-11-30 — page <pdf:pagenumber> / <pdf:pagecount>
</div>
</body>
</html>
"""

html = HTML.replace("__BODY__", body)

with open(OUT, "wb") as f:
    status = pisa.CreatePDF(html, dest=f, encoding="utf-8", path=HERE)

print("errors:", status.err)
raise SystemExit(1 if status.err else 0)
