"""Generate public HTML and XML site maps from the assembled deployment."""
from pathlib import Path
from urllib.parse import quote
from html import escape
import sys
import xml.etree.ElementTree as ET

root = Path(sys.argv[1])
base = "https://jeffstallard.github.io/Digital-Asset-Management/"
site = root / "portfolio-site"
pages = [("Repository Explorer", ""), ("Professional Portfolio", "portfolio-site/"),
         ("About", "portfolio-site/about/"), ("Portfolio", "portfolio-site/portfolio/"),
         ("Blog", "portfolio-site/blog/"), ("Site Map", "site-map.html")]
for title, path in pages:
    assert (root / path).exists() or path == "site-map.html", path

# Use actual built blog routes, excluding archive, tag and pagination indexes.
posts = []
for file in sorted((site / "blog").rglob("index.html")):
    parts = file.parent.relative_to(site / "blog").parts
    if not parts or parts[0] in {"tags", "archive", "page", "authors"} or parts[0].isdigit() and len(parts) == 1:
        continue
    path = file.parent.relative_to(root).as_posix() + "/"
    posts.append((" / ".join(p.replace("-", " ") for p in parts), path))
pdfs = [(p.stem, p.relative_to(root).as_posix()) for p in sorted((root / "Portfolio").rglob("*.pdf"))]
resumes = [(p.stem, p.relative_to(root).as_posix()) for p in sorted((root / "resume").glob("*.pdf"))]
external = [("Source repository", "https://github.com/JeffStallard/Digital-Asset-Management"),
            ("Publishing pipeline", "https://github.com/JeffStallard/Digital-Asset-Management/blob/main/Documentation/Pipeline.md")]
def url(path):
    return path if path.startswith("https://") else base + quote(path, safe="/")
def section(title, entries):
    return "<section><h2>" + escape(title) + "</h2><ul>" + "".join(
        '<li><a href="' + escape(url(path), quote=True) + '">' + escape(label) + "</a></li>"
        for label, path in entries) + "</ul></section>"
body = "".join(section(title, entries) for title, entries in [
    ("Websites and pages", pages), ("Resume", resumes), ("Blog posts", posts),
    ("Writing samples and certificates", pdfs), ("Project resources", external)])
(root / "site-map.html").write_text(
    '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Site Map | Jeffrey M Stallard</title><style>body{font:16px/1.6 system-ui,sans-serif;max-width:850px;margin:2rem auto;padding:0 1.2rem;color:#243447}a{color:#244a73}h2{border-bottom:1px solid #dce2e8}li{margin:.3rem 0}header{border-bottom:2px solid #244a73}</style></head><body><header><h1>Site Map</h1><p>Jeffrey M Stallard | Portfolio and Repository Explorer</p></header><main>'
    + body + '</main><footer><p><a href="./">Repository Explorer</a> · <a href="./portfolio-site/">Professional Portfolio</a></p></footer></body></html>', encoding="utf-8")
ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", ns)
xml = ET.Element("{"+ns+"}urlset")
urls = {url(path) for _, path in pages + posts + pdfs + resumes}
# Include Docusaurus canonical routes from its native sitemap when available.
native = site / "sitemap.xml"
if native.exists():
    for loc in ET.parse(native).iter("{"+ns+"}loc"):
        if loc.text and loc.text.startswith(base) and loc.text.rstrip("/") != base+"portfolio-site/resume":
            urls.add(loc.text)
for address in sorted(urls):
    entry = ET.SubElement(xml, "{"+ns+"}url")
    ET.SubElement(entry, "{"+ns+"}loc").text = address
ET.ElementTree(xml).write(root / "sitemap.xml", encoding="utf-8", xml_declaration=True)
print(f"Generated site maps with {len(urls)} URLs.")
