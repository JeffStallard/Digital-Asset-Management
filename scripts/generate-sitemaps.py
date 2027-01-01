"""Generate maps for the independently published DAM Explorer."""
from pathlib import Path
from urllib.parse import quote
from html import escape
import sys
import xml.etree.ElementTree as ET

root = Path(sys.argv[1])
base = "https://jeffstallard.github.io/Digital-Asset-Management/"
portfolio = "https://jeffstallard.github.io/Portfolio/"
pages = [("Repository Explorer", ""), ("Site Map", "site-map.html")]
external = [("Professional portfolio", portfolio), ("Portfolio site map", portfolio + "site-map.html"),
            ("Project source", "https://github.com/JeffStallard/Digital-Asset-Management"),
            ("Publishing pipeline", "https://github.com/JeffStallard/Digital-Asset-Management/blob/main/Documentation/Pipeline.md")]
pdfs = [(p.stem, p.relative_to(root).as_posix()) for p in sorted((root / "Portfolio").rglob("*.pdf"))]
resumes = [(p.stem, p.relative_to(root).as_posix()) for p in sorted((root / "resume").glob("*.pdf"))]

def url(path):
    return path if path.startswith("https://") else base + quote(path, safe="/")

def section(title, entries):
    return "<section><h2>" + escape(title) + "</h2><ul>" + "".join(
        '<li><a href="' + escape(url(path), quote=True) + '">' + escape(label) + "</a></li>"
        for label, path in entries) + "</ul></section>"

body = "".join(section(title, entries) for title, entries in [
    ("Explorer pages", pages), ("Project resources and portfolio", external),
    ("Archived writing samples and certificates", pdfs), ("Archived resume", resumes)])
(root / "site-map.html").write_text(
    '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>Site Map | Digital Asset Management</title><style>body{font:16px/1.6 system-ui,sans-serif;max-width:850px;margin:2rem auto;padding:0 1.2rem;color:#243447}a{color:#244a73}h2{border-bottom:1px solid #dce2e8}li{margin:.3rem 0}</style>'
    '</head><body><h1>Digital Asset Management Site Map</h1><main>' + body + '</main></body></html>', encoding="utf-8")
ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", ns)
xml = ET.Element("{" + ns + "}urlset")
for _, path in pages:
    entry = ET.SubElement(xml, "{" + ns + "}url")
    ET.SubElement(entry, "{" + ns + "}loc").text = url(path)
ET.ElementTree(xml).write(root / "sitemap.xml", encoding="utf-8", xml_declaration=True)
print("Generated DAM Explorer site maps.")
