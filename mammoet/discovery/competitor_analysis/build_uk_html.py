"""Build the internal Ukrainian HTML page from boards_uk/*.uk.md.

Run from anywhere:  python3 -I discovery/competitor_analysis/build_uk_html.py
Output: discovery/competitor_analysis/competitor_boards_uk.html
"""
import html
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "boards_uk"
OUT = HERE / "competitor_boards_uk.html"

ORDER = [
    "sarens", "ceva_fagioli", "guay", "barnhart", "felbermayr", "bigge",
    "ainscough", "denzai", "wagenborg_nedlift", "al_faris", "al_jaber", "bms",
]
SUPPORT = {
    "well supported": "ok", "poorly supported": "warn",
    "not supported": "bad", "not checked": "na",
}


def inline(text):
    t = html.escape(text, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
               r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    t = re.sub(r"(?<![\"'>=])(https?://[^\s<)]+)",
               r'<a href="\1" target="_blank" rel="noopener">\1</a>', t)
    for term, cls in SUPPORT.items():
        t = re.sub(r"\b" + term + r"\b",
                   f'<span class="tag {cls}">{term}</span>', t)
    return t


def md_to_html(md, anchor):
    out, table, para, items = [], [], [], []

    def flush_para():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    def flush_list():
        if items:
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
            items.clear()

    def flush_table():
        if not table:
            return
        rows = [r for r in table if not re.match(r"^\|[\s:|-]+\|$", r)]
        cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
        head, body = cells[0], cells[1:]
        h = "".join(f"<th>{inline(c)}</th>" for c in head)
        b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
        out.append(f'<div class="tbl"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')
        table.clear()

    for line in md.splitlines():
        if line.startswith("|"):
            flush_para(); flush_list(); table.append(line); continue
        flush_table()
        if not line.strip():
            flush_para(); flush_list(); continue
        m = re.match(r"^(#{1,3})\s+(.*)", line)
        if m:
            flush_para(); flush_list()
            level = len(m.group(1)) + 1
            ident = f' id="{anchor}"' if level == 2 else ""
            out.append(f"<h{level}{ident}>{inline(m.group(2))}</h{level}>")
            continue
        if re.match(r"^\s*[-*]\s+", line):
            flush_para(); items.append(re.sub(r"^\s*[-*]\s+", "", line)); continue
        para.append(line.strip())
    flush_table(); flush_para(); flush_list()
    return "\n".join(out)


def title_of(md):
    m = re.search(r"^#\s+(.*)", md, re.M)
    return re.sub(r"\s+-\s+.*$", "", m.group(1)) if m else "?"


def main():
    sections, nav = [], []
    synth = sorted(SRC.glob("competitor_synthesis_*.uk.md"))
    if synth:
        md = synth[-1].read_text(encoding="utf8")
        sections.append(f'<section class="synth">{md_to_html(md, "synthesis")}</section>')
        nav.append('<a href="#synthesis">Зведення</a>')
    missing = []
    for key in ORDER:
        f = SRC / f"{key}_board.uk.md"
        if not f.exists():
            missing.append(key); continue
        md = f.read_text(encoding="utf8")
        nav.append(f'<a href="#{key}">{html.escape(title_of(md))}</a>')
        sections.append(f'<section class="board">{md_to_html(md, key)}</section>')

    page = TEMPLATE.replace("{{NAV}}", "\n".join(nav)).replace("{{BODY}}", "\n".join(sections))
    OUT.write_text(page, encoding="utf8")
    print(f"wrote {OUT} ({len(sections)} sections); missing: {missing or 'none'}")


TEMPLATE = """<!doctype html>
<html lang="uk"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mammoet: конкуренти</title>
<style>
:root{--bg:#f7f6f2;--surface:#fff;--ink:#1c1c1a;--muted:#6b6a64;--line:#e3e1d9;--accent:#b5301f;
--ok:#1f7a4d;--ok-bg:#e3f3ea;--warn:#8a5a00;--warn-bg:#fbefd5;--bad:#a12a1c;--bad-bg:#f9e1dd;--na:#5d5c57;--na-bg:#ecebe6}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#161614;--surface:#1f1f1c;--ink:#ecebe6;--muted:#a3a29b;--line:#34332f;--accent:#e2604c;
--ok:#7fd3a6;--ok-bg:#1d3a2b;--warn:#f0c46a;--warn-bg:#3d3018;--bad:#f19a8c;--bad-bg:#45231e;--na:#c4c3bc;--na-bg:#2c2c29}}
:root[data-theme="dark"]{--bg:#161614;--surface:#1f1f1c;--ink:#ecebe6;--muted:#a3a29b;--line:#34332f;--accent:#e2604c;
--ok:#7fd3a6;--ok-bg:#1d3a2b;--warn:#f0c46a;--warn-bg:#3d3018;--bad:#f19a8c;--bad-bg:#45231e;--na:#c4c3bc;--na-bg:#2c2c29}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,sans-serif}
.wrap{display:grid;grid-template-columns:230px minmax(0,1fr);max-width:1400px;margin:0 auto}
nav{position:sticky;top:0;height:100vh;overflow:auto;padding:24px 16px;border-right:1px solid var(--line)}
nav .brand{font-weight:700;margin-bottom:4px}nav .sub{color:var(--muted);font-size:13px;margin-bottom:16px}
nav a{display:block;padding:6px 10px;border-radius:6px;color:var(--ink);text-decoration:none;font-size:14px}
nav a:hover{background:var(--surface)}
main{padding:24px 32px 80px;min-width:0}
section{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:20px 24px;margin:0 0 28px}
section.synth{border-left:4px solid var(--accent)}
h2{font-size:24px;margin:0 0 12px;scroll-margin-top:16px}h3{font-size:17px;margin:26px 0 8px}h4{font-size:15px;margin:18px 0 6px}
p{margin:6px 0 10px}a{color:var(--accent)}code{font-size:13px;background:var(--bg);padding:1px 4px;border-radius:4px}
.tbl{overflow-x:auto;margin:8px 0 14px}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
th{background:var(--bg);font-weight:600}td:first-child{font-weight:500;min-width:140px}
.tag{display:inline-block;font-size:12px;font-weight:600;padding:1px 7px;border-radius:999px;white-space:nowrap}
.tag.ok{color:var(--ok);background:var(--ok-bg)}.tag.warn{color:var(--warn);background:var(--warn-bg)}
.tag.bad{color:var(--bad);background:var(--bad-bg)}.tag.na{color:var(--na);background:var(--na-bg)}
@media (max-width:860px){.wrap{display:block}nav{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line);
display:flex;flex-wrap:wrap;gap:4px;padding:16px}nav .brand,nav .sub{width:100%}main{padding:16px}section{padding:16px}}
</style></head><body><div class="wrap">
<nav><div class="brand">Mammoet: конкуренти</div><div class="sub">Внутрішня версія для команди Habitat. Дані на 20.10.2026</div>
{{NAV}}</nav>
<main>{{BODY}}</main></div></body></html>
"""

if __name__ == "__main__":
    main()
