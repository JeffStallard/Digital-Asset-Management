"""Keep legacy portfolio routes under the current Explorer site functional."""
from pathlib import Path
from html import escape
from json import dumps
import sys

root = Path(sys.argv[1])
old = "/Doc-Engineering/portfolio-site/"
new = "https://jeffstallard.github.io/Portfolio/"
paths = ["","about/","blog/","blog/Rules/","blog/Taxonomy/","blog/Thrift/","blog/about-this-blog/","blog/archive/","blog/branches/","blog/github-repo-explorer/","blog/mistakes/","blog/old-answer-to-new-question/","portfolio/"]
for path in paths:
    url = new + path
    out = root / "portfolio-site" / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Portfolio moved</title><link rel="canonical" href="' + escape(url, quote=True) + '">'
        '<meta http-equiv="refresh" content="0;url=' + escape(url, quote=True) + '">'
        '<script>location.replace(' + dumps(url) + '+location.search+location.hash);</script>'
        '</head><body><p>The professional portfolio has moved. <a href="' + escape(url, quote=True)
        + '">Continue to the portfolio.</a></p></body></html>', encoding="utf-8")
# Preserve additional legacy page or asset routes without redirecting unrelated Documentation Engineering 404s.
(root / "404.html").write_text(
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found</title>'
    '<script>const prefix=' + dumps(old) + ';if(location.pathname.startsWith(prefix))'
    '{location.replace(' + dumps(new) + '+location.pathname.slice(prefix.length)+location.search+location.hash);}'
    '</script></head><body><h1>Page not found</h1><p><a href="/Doc-Engineering/">Repository Explorer</a>'
    ' · <a href="' + new + '">Professional portfolio</a></p></body></html>', encoding="utf-8")
print(f"Created {len(paths)} legacy portfolio redirects.")
