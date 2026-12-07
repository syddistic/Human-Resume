#!/usr/bin/env python3
"""
Build a print-ready resume/CV PDF (and an editable DOCX) from a resume JSON file,
then verify the PDF.

Usage:
  python3 build_resume.py resume.json --out-dir OUT [--preview] [--no-docx] [--theme NAME]
                                       [--allow-shrink] [--target-pages N] [--engine auto|chromium|libreoffice]

PDF engine order: Playwright Chromium -> Chrome/Chromium CLI -> DOCX via LibreOffice.
Prints a JSON report (files, pages, fonts, checks, warnings) on stdout.
Exit code 0 = built and all hard checks passed; 1 = built with failed checks; 2 = could not build.
Schema: see references/schema.md
"""
import argparse, html, json, math, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

PAPER = {  # css width, css height, points w, points h
    "letter": ("8.5in", "11in", 612.0, 792.0),
    "a4": ("210mm", "297mm", 595.28, 841.89),
}
FONT_PRESETS = {  # static fonts first: variable/CFF fonts get embedded as Type 3, which some print shops reject
    "classic": ["Calibri", "Carlito", "Arial", "Liberation Sans", "Helvetica"],
    "modern": ["Fira Sans", "Arial", "Liberation Sans", "Helvetica"],
    "serif": ["Georgia", "Cambria", "Caladea", "Liberation Serif", "Times New Roman"],
    "book": ["Garamond", "EB Garamond", "Crimson Text", "Cardo", "Liberation Serif", "Times New Roman"],
}
GENERIC = {"classic": "sans-serif", "modern": "sans-serif", "serif": "serif", "book": "serif"}
DOCX_FONT = {"classic": "Calibri", "modern": "Arial", "serif": "Cambria", "book": "Garamond"}
DASHES = "\u2014"  # em dash; en dash (\u2013) is allowed in date ranges

DEFAULTS = {
    "theme": "classic",
    "paper": "letter", "font": "classic", "heading_font": None, "font_files": None, "heading_font_files": None,
    "body_pt": 10.5, "name_pt": 17, "heading_pt": 11, "margin_in": 0.7, "line_height": 1.25,
    "accent": "#000000", "name_color": "black", "link_color": "text",
    "header_align": "center", "header_rule": False, "name_case": "normal", "name_letter_spacing": 0,
    "heading_case": "upper", "heading_style": "rule", "heading_letter_spacing": 0.5,
    "bullet": "\u2022", "section_gap": 1.0,
    "entry_style": "title-first", "target_pages": None,
    "language": "en", "title": None, "filename": None, "photo": None,
}
# Themes only set defaults; any key in meta overrides them.
THEMES = {
    "classic": {},
    "modern": {"font": "modern", "header_align": "left", "heading_case": "title", "heading_style": "bar",
               "name_color": "accent", "accent": "#24466F", "heading_letter_spacing": 0.2},
    "minimal": {"header_align": "left", "heading_case": "smallcaps", "heading_style": "plain", "name_pt": 20,
                "section_gap": 1.15, "bullet": "\u2013", "heading_letter_spacing": 0.5},
    "executive": {"font": "serif", "heading_case": "smallcaps", "heading_style": "double", "accent": "#1A1A1A",
                  "name_case": "upper", "name_letter_spacing": 1.0, "name_pt": 18},
    "compact": {"body_pt": 10, "name_pt": 15, "heading_pt": 10.5, "margin_in": 0.55, "line_height": 1.17,
                "section_gap": 0.75, "header_align": "left", "header_rule": True},
}
CHOICES = {
    "header_align": {"center", "left"}, "heading_case": {"upper", "title", "smallcaps"},
    "heading_style": {"rule", "bar", "plain", "double"}, "name_case": {"normal", "upper"},
    "name_color": {"black", "accent"}, "link_color": {"text", "accent"}, "entry_style": {"title-first", "org-first"},
}
MIN_BODY_PT, MIN_MARGIN_IN = 10.0, 0.5


# ----------------------------------------------------------------- helpers
def esc(s):
    return html.escape(str(s), quote=True)


def href_for(item):
    s = item.strip()
    if re.fullmatch(r"[^@\s]+@[^@\s]+\.[A-Za-z]{2,}", s):
        return "mailto:" + s
    if re.fullmatch(r"\+?[\d\s().-]{7,}", s):
        return "tel:" + re.sub(r"[^\d+]", "", s)
    if s.startswith(("http://", "https://")):
        return s
    if re.fullmatch(r"(www\.)?[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+(/\S*)?", s):
        return "https://" + s
    return None


def installed_families():
    try:
        out = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True, timeout=20).stdout
    except Exception:
        return set()
    fams = set()
    for line in out.splitlines():
        for f in line.split(","):
            fams.add(f.strip().lower())
    return fams


def walk_text(data):
    """Yield every string in the resume content (for dash checks)."""
    if isinstance(data, str):
        yield data
    elif isinstance(data, dict):
        for k, v in data.items():
            if k != "meta":
                yield from walk_text(v)
    elif isinstance(data, list):
        for v in data:
            yield from walk_text(v)


# ----------------------------------------------------------------- fonts and colour
FACE_SLOTS = {"regular": ("400", "normal"), "bold": ("700", "normal"), "italic": ("400", "italic"), "bold_italic": ("700", "italic")}


def font_face_css(files, family, base_dir):
    out = []
    for slot, (weight, style) in FACE_SLOTS.items():
        f = (files or {}).get(slot)
        if not f:
            continue
        path = Path(f)
        if not path.is_absolute():
            path = (Path(base_dir) / path).resolve()
        if not path.exists():
            raise FileNotFoundError(f"font file not found: {path}")
        out.append(f'@font-face {{ font-family: "{family}"; src: url("{path.as_uri()}"); font-weight: {weight}; font-style: {style}; }}')
    return "\n".join(out)


def font_stack(value, files, custom_family):
    """CSS font-family list for a preset name, any installed family name, or supplied font files."""
    fallback = ", ".join(f'"{f}"' for f in FONT_PRESETS["classic"]) + ", sans-serif"
    if files:
        return f'"{custom_family}", ' + fallback
    if value in FONT_PRESETS:
        return ", ".join(f'"{f}"' for f in FONT_PRESETS[value]) + ", " + GENERIC[value]
    return f'"{value}", ' + fallback


def wanted_fonts(value, files):
    if files:
        return []  # can't know the internal name; skip the check
    if value in FONT_PRESETS:
        return FONT_PRESETS[value]
    return [value]


def docx_font_name(value, files):
    if files:
        return (files or {}).get("family") or "Calibri"
    if value in FONT_PRESETS:
        return DOCX_FONT[value]
    return value


MAX_TRACKING_EM = 0.06  # wider letter spacing makes PDF text extract as "S U M M A R Y", which ATS parsers misread


def safe_spacing(m):
    hsize = m["heading_pt"] * (0.9 if m["heading_case"] == "smallcaps" else 1)
    h = min(float(m["heading_letter_spacing"]), MAX_TRACKING_EM * hsize)
    n = min(float(m["name_letter_spacing"]), MAX_TRACKING_EM * m["name_pt"])
    return h, n


def contrast_vs_white(hexcol):
    h = hexcol.lstrip("#")
    if not re.fullmatch(r"[0-9A-Fa-f]{6}", h):
        return 21.0
    def lin(c):
        c = int(c, 16) / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    L = 0.2126 * lin(h[0:2]) + 0.7152 * lin(h[2:4]) + 0.0722 * lin(h[4:6])
    return 1.05 / (L + 0.05)


# ----------------------------------------------------------------- HTML
def entry_html(e, style):
    parts = ['<div class="entry">']
    title, org = e.get("title"), e.get("org")
    loc, dates = e.get("location"), e.get("dates")
    roles = e.get("roles")

    def row(left, right, cls=""):
        r = f'<span class="right">{esc(right)}</span>' if right else ""
        return f'<div class="row {cls}"><span class="left">{left}</span>{r}</div>'

    if roles:  # one employer, several titles
        left = f'<span class="org-strong">{esc(org)}</span>' if org else ""
        parts.append(row(left, loc, "head"))
        if e.get("context"):
            parts.append(f'<div class="context">{esc(e["context"])}</div>')
        for r in roles:
            parts.append('<div class="role">')
            parts.append(row(f'<span class="title">{esc(r.get("title", ""))}</span>', r.get("dates"), "head"))
            parts.append(bullets_html(r.get("bullets")))
            if r.get("tools"):
                parts.append(f'<div class="tools"><span class="lbl">Tools:</span> {esc(r["tools"])}</div>')
            parts.append("</div>")
    else:
        if style == "org-first" and org:
            parts.append(row(f'<span class="org-strong">{esc(org)}</span>', loc, "head"))
            if title or dates:
                parts.append(row(f'<span class="title-em">{esc(title or "")}</span>', dates, "sub"))
        else:
            parts.append(row(f'<span class="title">{esc(title or org or "")}</span>', dates, "head"))
            sub = ", ".join(x for x in ([org] if title and org else []) + ([loc] if loc else []) if x)
            if sub:
                parts.append(f'<div class="row sub"><span class="left org">{esc(sub)}</span></div>')
        if e.get("context"):
            parts.append(f'<div class="context">{esc(e["context"])}</div>')
        parts.append(bullets_html(e.get("bullets")))
        if e.get("tools"):
            parts.append(f'<div class="tools"><span class="lbl">Tools:</span> {esc(e["tools"])}</div>')
    parts.append("</div>")
    return "\n".join(parts)


def bullets_html(bullets):
    if not bullets:
        return ""
    return "<ul>" + "".join(f"<li>{esc(b)}</li>" for b in bullets) + "</ul>"


def section_html(sec, style):
    t = sec.get("type", "entries")
    out = [f'<section><h2>{esc(sec["title"])}</h2>']
    if t == "text":
        out.append(f'<p class="text">{esc(sec.get("text", ""))}</p>')
    elif t == "entries":
        out += [entry_html(e, style) for e in sec.get("items", [])]
    elif t == "lines":
        for it in sec.get("items", []):
            if isinstance(it, dict):
                lbl = f'<span class="lbl">{esc(it["label"])}:</span> ' if it.get("label") else ""
                out.append(f'<p class="line">{lbl}{esc(it.get("text", ""))}</p>')
            else:
                out.append(f'<p class="line">{esc(it)}</p>')
    elif t == "list":
        out.append(bullets_html(sec.get("items", [])))
    elif t == "inline":
        out.append('<p class="line">' + ' <span class="dot">\u00b7</span> '.join(esc(i) for i in sec.get("items", [])) + "</p>")
    else:
        raise ValueError(f"Unknown section type: {t}")
    out.append("</section>")
    return "\n".join(out)


def build_html(data, m, scale, body_pt, margin_in, line_height, contact_split=None):
    w, h, _, _ = PAPER[m["paper"]]
    base_dir = m.get("_base_dir", ".")
    faces = font_face_css(m.get("font_files"), "ResumeBody", base_dir)
    faces += "\n" + font_face_css(m.get("heading_font_files"), "ResumeHeading", base_dir)
    body_stack = font_stack(m["font"], m.get("font_files"), "ResumeBody")
    if m.get("heading_font") or m.get("heading_font_files"):
        head_stack = font_stack(m.get("heading_font"), m.get("heading_font_files"), "ResumeHeading")
    else:
        head_stack = body_stack
    accent = m["accent"]
    align = "center" if m["header_align"] == "center" else "left"
    s = lambda v: f"{v * scale:.2f}pt"
    g = lambda v: f"{v * scale * m['section_gap']:.2f}pt"
    contact = data.get("contact", [])
    items = []
    for c in contact:
        hrf = href_for(c)
        inner = f'<a href="{esc(hrf)}">{esc(c)}</a>' if hrf else esc(c)
        items.append(f'<span class="ci">{inner}</span>')
    sep = ' <span class="sep">|</span> '
    if contact_split:
        contact_html = sep.join(items[:contact_split]) + '<br>' + sep.join(items[contact_split:])
    else:
        contact_html = sep.join(items)
    headline = f'<div class="headline">{esc(data["headline"])}</div>' if data.get("headline") else ""
    photo = ""
    if m.get("photo"):
        p = Path(m["photo"])
        if not p.is_absolute():
            p = (Path(base_dir) / p)
        photo = f'<img class="photo" src="{p.resolve().as_uri()}" alt="">'
    head_cls = "header has-photo" if photo else "header"
    secs = "\n".join(section_html(sc, m["entry_style"]) for sc in data.get("sections", []))
    # "smallcaps" is drawn as slightly smaller capitals: synthetic small caps split words in the PDF text layer
    hsize = m["heading_pt"] * (0.9 if m["heading_case"] == "smallcaps" else 1)
    hcase = {"upper": "text-transform: uppercase;", "title": "text-transform: none;",
             "smallcaps": "text-transform: uppercase;"}[m["heading_case"]]
    h_ls, n_ls = safe_spacing(m)
    hstyle = {
        "rule": f"border-bottom: 0.75pt solid {accent}; padding-bottom: 1.5pt;",
        "double": f"border-bottom: 2.25pt double {accent}; padding-bottom: 2pt;",
        "bar": f"border-left: 3pt solid {accent}; padding-left: 6pt; line-height: 1.15;",
        "plain": "",
    }[m["heading_style"]]
    name_col = accent if m["name_color"] == "accent" else "#000"
    link_col = accent if m["link_color"] == "accent" else "inherit"
    name_tt = "uppercase" if m["name_case"] == "upper" else "none"
    header_rule = f"border-bottom: 0.75pt solid {accent}; padding-bottom: {s(6)};" if m.get("header_rule") else ""
    bullet = esc(m["bullet"]).replace('"', "")
    title = m.get("title") or f'{data.get("name", "")} Resume'
    return f"""<!DOCTYPE html><html lang="{esc(m['language'])}"><head><meta charset="utf-8">
<title>{esc(title)}</title>
<style>
{faces}
@page {{ size: {w} {h}; margin: {margin_in}in; }}
* {{ box-sizing: border-box; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ margin: 0; font-family: {body_stack}; font-size: {body_pt}pt; line-height: {line_height};
       color: #000; font-kerning: normal; text-rendering: optimizeLegibility; }}
a {{ color: {link_col}; text-decoration: none; }}
.header {{ text-align: {align}; {header_rule} }}
.header.has-photo {{ display: flex; justify-content: space-between; align-items: flex-start; text-align: left; gap: 12pt; }}
.photo {{ width: 3cm; height: 4cm; object-fit: cover; }}
.name {{ font-family: {head_stack}; font-size: {m['name_pt']}pt; font-weight: 700; line-height: 1.1; margin: 0;
         color: {name_col}; text-transform: {name_tt}; letter-spacing: {n_ls:.2f}pt; }}
.headline {{ font-size: {body_pt + 0.5}pt; margin-top: {s(2)}; }}
.contact {{ margin-top: {s(3)}; text-wrap: balance; }}
.ci {{ white-space: nowrap; }}
.sep {{ color: #666; padding: 0 3pt; }}
h2 {{ font-family: {head_stack}; font-size: {hsize:.2f}pt; font-weight: 700; {hcase}
      letter-spacing: {h_ls:.2f}pt; color: {accent}; {hstyle}
      margin: {g(11)} 0 {g(4)} 0; break-after: avoid; page-break-after: avoid; }}
.entry {{ margin-top: {g(6)}; }}
section > .entry:first-of-type {{ margin-top: 0; }}
.role {{ margin-top: {s(3)}; }}
.row {{ display: flex; justify-content: space-between; align-items: baseline; gap: 10pt; }}
.row.head, .row.sub, .context {{ break-after: avoid; page-break-after: avoid; }}
.right {{ white-space: nowrap; flex-shrink: 0; }}
.title, .org-strong {{ font-weight: 700; }}
.title-em {{ font-style: italic; }}
.org {{ font-style: italic; }}
.context {{ font-style: italic; color: #222; }}
ul {{ margin: {s(2)} 0 0 0; padding-left: 13pt; }}
li {{ margin: 0 0 {s(1.5)} 0; padding-left: 1pt; break-inside: avoid; page-break-inside: avoid; }}
li::marker {{ content: "{bullet}  "; font-size: 0.9em; }}
.tools {{ font-size: {body_pt - 0.5}pt; color: #222; margin-top: {s(1)}; }}
.lbl {{ font-weight: 700; }}
p {{ margin: 0; }}
p.line {{ margin-bottom: {s(1.5)}; }}
.dot {{ color: #555; }}
</style></head><body>
<header class="{head_cls}"><div class="head-text">
<h1 class="name">{esc(data.get('name', ''))}</h1>{headline}
<div class="contact">{contact_html}</div></div>{photo}</header>
{secs}
</body></html>"""


# ----------------------------------------------------------------- PDF engines
LAYOUT = {}


def find_browser():
    for name in ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge"]:
        p = shutil.which(name)
        if p:
            return p
    for p in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe"]:
        if os.path.exists(p):
            return p
    return None


def render_pdf(html_text, pdf_path, workdir, content_w_px=700):
    html_file = Path(workdir) / "resume.html"
    html_file.write_text(html_text, encoding="utf-8")
    errors = []
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            try:
                b = p.chromium.launch()
            except Exception:
                exe = find_browser()
                if not exe:
                    raise
                b = p.chromium.launch(executable_path=exe)
            pg = b.new_page(viewport={"width": math.ceil(content_w_px), "height": 1000})
            pg.goto(html_file.as_uri(), wait_until="load")
            pg.evaluate("document.fonts.ready")
            pg.emulate_media(media="print")
            pg.pdf(path=str(pdf_path), prefer_css_page_size=True, print_background=True,
                   display_header_footer=False, tagged=True, outline=False)
            b.close()
        return "playwright-chromium"
    except Exception as e:
        errors.append(f"playwright: {str(e)[:200]}")
    exe = find_browser()
    if exe:
        cmd = [exe, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
               "--generate-pdf-document-outline", f"--print-to-pdf={pdf_path}", html_file.as_uri()]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if r.returncode == 0 and Path(pdf_path).exists():
            return "chrome-cli"
        errors.append(f"chrome-cli: {r.stderr[:200]}")
    raise RuntimeError("; ".join(errors) or "no browser engine")


def contact_wraps(pdf, data):
    c = data.get("contact") or []
    if len(c) < 2 or not shutil.which("pdftotext"):
        return False
    lines = subprocess.run(["pdftotext", "-layout", "-f", "1", "-l", "1", str(pdf), "-"], capture_output=True, text=True).stdout.splitlines()
    def where(item):
        key = item[:14]
        return next((i for i, l in enumerate(lines) if key in l), None)
    i, j = where(c[0]), where(c[-1])
    return i is not None and j is not None and i != j


def balanced_split(contact):
    lens = [len(x) + 3 for x in contact]
    total, best, acc = sum(lens), 1, 0
    for k in range(1, len(contact)):
        acc += lens[k - 1]
        if abs(total - 2 * acc) < abs(total - 2 * sum(lens[:best])):
            best = k
    return best


def page_count(pdf):
    from pypdf import PdfReader
    return len(PdfReader(str(pdf)).pages)


def set_metadata(pdf, title, author, subject):
    try:
        from pypdf import PdfReader, PdfWriter
        w = PdfWriter(clone_from=PdfReader(str(pdf)))
        w.add_metadata({"/Title": title, "/Author": author, "/Subject": subject, "/Creator": "resume-pdf-export"})
        tmp = str(pdf) + ".tmp"
        with open(tmp, "wb") as f:
            w.write(f)
        os.replace(tmp, pdf)
    except Exception:
        pass


# ----------------------------------------------------------------- DOCX
def build_docx(data, m, path):
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Pt, Inches, Mm, RGBColor

    doc = Document()
    sec = doc.sections[0]
    if m["paper"] == "a4":
        sec.page_width, sec.page_height = Mm(210), Mm(297)
    else:
        sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    mar = Inches(m["margin_in"])
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = mar
    text_w = sec.page_width - 2 * mar
    font = docx_font_name(m["font"], m.get("font_files"))
    head_font = docx_font_name(m.get("heading_font") or m["font"], m.get("heading_font_files") or (None if m.get("heading_font") else m.get("font_files")))
    body = m["body_pt"]

    st = doc.styles["Normal"]
    st.font.name, st.font.size = font, Pt(body)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), font)
    st.paragraph_format.space_after = Pt(0)
    st.paragraph_format.space_before = Pt(0)
    st.paragraph_format.line_spacing = 1.07
    accent = RGBColor.from_string(m["accent"].lstrip("#").upper()[:6]) if re.fullmatch(r"#?[0-9A-Fa-f]{6}", m["accent"]) else RGBColor(0, 0, 0)

    def para(text="", bold=False, italic=False, size=None, align=None, before=0, after=0, keep_next=False):
        p = doc.add_paragraph()
        if text:
            r = p.add_run(text)
            r.bold, r.italic = bold, italic
            if size:
                r.font.size = Pt(size)
        if align == "center":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(before), Pt(after)
        p.paragraph_format.keep_with_next = keep_next
        return p

    def hyperlink(p, text, url):
        rid = p.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
        h = OxmlElement("w:hyperlink")
        h.set(qn("r:id"), rid)
        r = OxmlElement("w:r")
        rpr = OxmlElement("w:rPr")
        r.append(rpr)
        t = OxmlElement("w:t")
        t.text = text
        t.set(qn("xml:space"), "preserve")
        r.append(t)
        h.append(r)
        p._p.append(h)

    def row(p, left, right, left_bold=False, left_italic=False):
        p.paragraph_format.tab_stops.add_tab_stop(text_w, WD_TAB_ALIGNMENT.RIGHT)
        r = p.add_run(left)
        r.bold, r.italic = left_bold, left_italic
        if right:
            p.add_run("\t" + right)

    def bullets(items):
        for b in items or []:
            p = doc.add_paragraph(style="List Bullet")
            p.add_run(b)
            pf = p.paragraph_format
            pf.left_indent, pf.first_line_indent = Inches(0.2), Inches(-0.14)
            pf.space_after = Pt(1.5)
            pf.keep_together = True

    center = m["header_align"] == "center"
    np_ = para(data.get("name", "").upper() if m["name_case"] == "upper" else data.get("name", ""), bold=True, size=m["name_pt"], align="center" if center else None)
    np_.runs[0].font.name = head_font
    if m["name_color"] == "accent":
        np_.runs[0].font.color.rgb = accent
    if data.get("headline"):
        para(data["headline"], size=body + 0.5, align="center" if center else None, before=2)
    p = para(align="center" if center else None, before=3)
    for i, c in enumerate(data.get("contact", [])):
        if i:
            p.add_run("  |  ")
        url = href_for(c)
        hyperlink(p, c, url) if url else p.add_run(c)

    for sc in data.get("sections", []):
        title = sc["title"].upper() if m["heading_case"] == "upper" else sc["title"]
        border = {"rule": ("single", "6"), "double": ("double", "6"), "bar": ("single", "6"), "plain": None}[m["heading_style"]]
        h = para(title, bold=True, size=m["heading_pt"], before=11, after=4, keep_next=True)
        h.runs[0].font.color.rgb = accent
        h.runs[0].font.name = head_font
        if m["heading_case"] == "smallcaps":
            h.runs[0].font.small_caps = True
        pPr = h._p.get_or_add_pPr()
        if border:
            bdr = OxmlElement("w:pBdr")
            side = OxmlElement("w:left" if m["heading_style"] == "bar" else "w:bottom")
            val, sz = border
            if m["heading_style"] == "bar":
                sz = "24"
            for k, v in {"w:val": val, "w:sz": sz, "w:space": "4" if m["heading_style"] == "bar" else "1",
                         "w:color": m["accent"].lstrip("#")[:6] or "000000"}.items():
                side.set(qn(k), v)
            bdr.append(side)
            pPr.append(bdr)
        t = sc.get("type", "entries")
        if t == "text":
            para(sc.get("text", ""))
        elif t == "lines":
            for it in sc.get("items", []):
                q = para(after=1.5)
                if isinstance(it, dict) and it.get("label"):
                    q.add_run(it["label"] + ": ").bold = True
                q.add_run(it.get("text", "") if isinstance(it, dict) else it)
        elif t == "list":
            bullets(sc.get("items"))
        elif t == "inline":
            para("  \u00b7  ".join(sc.get("items", [])))
        else:
            for k, e in enumerate(sc.get("items", [])):
                gap = 0 if k == 0 else 6
                if e.get("roles"):
                    q = para(before=gap, keep_next=True)
                    row(q, e.get("org", ""), e.get("location"), left_bold=True)
                    if e.get("context"):
                        para(e["context"], italic=True, keep_next=True)
                    for r in e["roles"]:
                        q = para(before=3, keep_next=True)
                        row(q, r.get("title", ""), r.get("dates"), left_bold=True)
                        bullets(r.get("bullets"))
                        if r.get("tools"):
                            q = para(size=body - 0.5)
                            q.add_run("Tools: ").bold = True
                            q.add_run(r["tools"])
                    continue
                if m["entry_style"] == "org-first" and e.get("org"):
                    q = para(before=gap, keep_next=True)
                    row(q, e["org"], e.get("location"), left_bold=True)
                    if e.get("title") or e.get("dates"):
                        q = para(keep_next=True)
                        row(q, e.get("title", ""), e.get("dates"), left_italic=True)
                else:
                    q = para(before=gap, keep_next=True)
                    row(q, e.get("title") or e.get("org", ""), e.get("dates"), left_bold=True)
                    sub = ", ".join(x for x in ([e.get("org")] if e.get("title") and e.get("org") else []) + ([e.get("location")] if e.get("location") else []) if x)
                    if sub:
                        para(sub, italic=True, keep_next=True)
                if e.get("context"):
                    para(e["context"], italic=True, keep_next=True)
                bullets(e.get("bullets"))
                if e.get("tools"):
                    q = para(size=body - 0.5)
                    q.add_run("Tools: ").bold = True
                    q.add_run(e["tools"])
    cp = doc.core_properties
    cp.title = m.get("title") or f'{data.get("name", "")} Resume'
    cp.author = data.get("name", "")
    doc.save(path)


def docx_to_pdf(docx_path, out_dir):
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if not exe:
        raise RuntimeError("LibreOffice not found")
    r = subprocess.run([exe, "--headless", "--convert-to", "pdf", "--outdir", str(out_dir), str(docx_path)],
                       capture_output=True, text=True, timeout=180)
    pdf = Path(out_dir) / (Path(docx_path).stem + ".pdf")
    if not pdf.exists():
        raise RuntimeError("LibreOffice conversion failed: " + r.stderr[:200])
    return pdf


# ----------------------------------------------------------------- verification
def verify(pdf, data, m, target):
    rep = {"checks": {}, "warnings": []}
    from pypdf import PdfReader
    rd = PdfReader(str(pdf))
    n = len(rd.pages)
    rep["pages"] = n
    _, _, pw, ph = PAPER[m["paper"]]
    mb = rd.pages[0].mediabox
    w, h = float(mb.width), float(mb.height)
    rep["page_size_pt"] = [round(w, 1), round(h, 1)]
    rep["checks"]["page_size_matches_" + m["paper"]] = abs(w - pw) < 2 and abs(h - ph) < 2
    sizes_ok = all(abs(float(p.mediabox.width) - w) < 1 and abs(float(p.mediabox.height) - h) < 1 for p in rd.pages)
    rep["checks"]["all_pages_same_size"] = sizes_ok

    # fonts embedded
    if shutil.which("pdffonts"):
        out = subprocess.run(["pdffonts", str(pdf)], capture_output=True, text=True).stdout.splitlines()[2:]
        fonts, emb_all = [], True
        for line in out:
            cols = line.split()
            if len(cols) >= 5:
                # columns: name type [encoding] emb sub uni object ID
                yn = [c for c in cols if c in ("yes", "no")]
                emb = yn[0] == "yes" if yn else False
                ftype = "Type 3" if "Type 3" in line else ("TrueType" if "TrueType" in line else " ".join(cols[1:3]))
                fonts.append({"name": cols[0], "type": ftype, "embedded": emb})
                emb_all &= emb
        dedup = {}
        for f in fonts:
            dedup.setdefault(f["name"], f)
        fonts = list(dedup.values())
        rep["fonts"] = fonts
        if any(f["type"] == "Type 3" for f in fonts):
            rep["warnings"].append("Some fonts are embedded as Type 3 (usually variable or synthetic-bold fonts). Fine for screens, office printers and ATS, "
                                   "but commercial print shops may reject it. For professional printing, rebuild with the 'classic' preset.")
        rep["checks"]["fonts_embedded"] = emb_all
        used = [f["name"].split("+")[-1].lower() for f in fonts]
        for label, val, files in (("font", m["font"], m.get("font_files")),
                                  ("heading_font", m.get("heading_font"), m.get("heading_font_files"))):
            wanted = [f.lower().replace(" ", "") for f in wanted_fonts(val, files)] if val else []
            if used and wanted and not any(any(u.startswith(wn) for wn in wanted) for u in used):
                rep["warnings"].append(f"{label} '{val}' isn't installed, so a fallback font was used (got {sorted(set(used))}). "
                                       "Install it, supply font files, or pick a preset.")
    else:
        rep["warnings"].append("pdffonts not available; font embedding not verified.")

    # text layer and reading order
    text = ""
    if shutil.which("pdftotext"):
        text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
    else:
        text = "\n".join((p.extract_text() or "") for p in rd.pages)
    flat = re.sub(r"\s+", " ", text)
    first = next((l.strip() for l in text.splitlines() if l.strip()), "")
    name = data.get("name", "")
    rep["checks"]["text_extractable"] = len(flat) > 200
    rep["checks"]["name_first"] = bool(name) and name.split()[0].lower() in first.lower()
    pos, ok = -1, True
    low = flat.lower()
    for sc in data.get("sections", []):
        i = low.find(sc["title"].lower(), pos + 1)
        if i < 0:
            ok = False
            break
        pos = i
    rep["checks"]["sections_in_order"] = ok
    dash_hits = sum(s.count(DASHES) for s in walk_text(data)) + sum(len(re.findall(r"\s--\s", s)) for s in walk_text(data))
    rep["checks"]["no_em_dashes"] = dash_hits == 0
    gaps = re.findall(r"\[[^\]]{1,40}\?\]", " ".join(walk_text(data)))
    rep["checks"]["no_unfilled_gaps"] = not gaps
    if gaps:
        rep["warnings"].append(f"Unfilled gap markers left: {gaps[:5]}")

    # links
    links = 0
    for p in rd.pages:
        for a in p.get("/Annots") or []:
            try:
                if a.get_object().get("/Subtype") == "/Link":
                    links += 1
            except Exception:
                pass
    rep["link_annotations"] = links
    expected_links = sum(1 for c in data.get("contact", []) if href_for(c))
    if expected_links and links < expected_links:
        rep["warnings"].append(f"Expected {expected_links} clickable contact links, found {links}.")

    # last-page fill
    if n > 1 and shutil.which("pdftotext"):
        bb = subprocess.run(["pdftotext", "-bbox", "-f", str(n), "-l", str(n), str(pdf), "-"],
                            capture_output=True, text=True).stdout
        ys = [float(y) for y in re.findall(r'yMax="([\d.]+)"', bb)]
        if ys:
            margin_pt = m["_margin_in_used"] * 72
            fill = (max(ys) - margin_pt) / (h - 2 * margin_pt)
            rep["last_page_fill"] = round(max(0.0, min(1.0, fill)), 2)
            if fill < 0.4:
                rep["warnings"].append(f"Last page is only ~{int(fill * 100)}% full. Cut content to drop a page or add relevant detail.")

    if target and n > target:
        rep["checks"]["fits_target_pages"] = False
        rep["warnings"].append(f"{n} pages, target {target}. Cut words (oldest roles, weakest bullets) rather than shrinking type.")
    elif target:
        rep["checks"]["fits_target_pages"] = True
    rep["file_size_kb"] = round(Path(pdf).stat().st_size / 1024, 1)
    return rep


# ----------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("json")
    ap.add_argument("--out-dir", default="out")
    ap.add_argument("--preview", action="store_true", help="also write PNG previews of each page")
    ap.add_argument("--no-docx", action="store_true")
    ap.add_argument("--allow-shrink", action="store_true", help="allow body text down to 10pt to fit target pages")
    ap.add_argument("--target-pages", type=int)
    ap.add_argument("--theme", choices=list(THEMES), help="apply a theme's look on top of meta (for comparing looks)")
    ap.add_argument("--engine", choices=["auto", "chromium", "libreoffice"], default="auto",
                    help="PDF engine; auto tries Chromium first, then LibreOffice")
    a = ap.parse_args()

    data = json.loads(Path(a.json).read_text(encoding="utf-8"))
    meta = data.get("meta") or {}
    theme = a.theme or meta.get("theme") or "classic"
    if theme not in THEMES:
        sys.exit(f"theme must be one of {list(THEMES)}")
    m = {**DEFAULTS, **THEMES[theme], **meta, "theme": theme}
    if a.theme:  # a theme chosen on the command line wins over style keys in meta, but not over content settings
        m.update(THEMES[a.theme])
    m["_base_dir"] = str(Path(a.json).resolve().parent)
    m["paper"] = m["paper"].lower()
    if m["paper"] not in PAPER:
        sys.exit(f"meta.paper must be one of {list(PAPER)}")
    for k, allowed in CHOICES.items():
        if m.get(k) not in allowed:
            sys.exit(f"meta.{k} must be one of {sorted(allowed)}")
    if not m.get("font"):
        sys.exit("meta.font must be a preset name or an installed font family")
    if DASHES in str(m["bullet"]) or len(str(m["bullet"])) > 3:
        sys.exit("meta.bullet must be a short marker such as \u2022, \u2013 or \u25aa (no em dash)")
    target = a.target_pages or m.get("target_pages")
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    base = m.get("filename") or (re.sub(r"[^A-Za-z0-9]+", "-", data.get("name", "Resume")).strip("-") + "-Resume")
    pdf = out / f"{base}.pdf"
    report = {"engine": None, "files": {}, "settings": {}, "warnings": []}

    fams = installed_families()
    report["settings"]["theme"] = theme
    for label, val, files in (("font_resolved", m["font"], m.get("font_files")),
                              ("heading_font_resolved", m.get("heading_font"), m.get("heading_font_files"))):
        if files:
            report["settings"][label] = "custom font files"
        elif val and fams:
            avail = [f for f in wanted_fonts(val, None) if f.lower() in fams]
            report["settings"][label] = avail[0] if avail else "fallback (not installed)"
    h_ls, n_ls = safe_spacing(m)
    if h_ls < float(m["heading_letter_spacing"]) or n_ls < float(m["name_letter_spacing"]):
        report["warnings"].append(f"Letter spacing reduced to {h_ls:.2f}pt (headings) / {n_ls:.2f}pt (name): wider spacing breaks words apart in the PDF text, which ATS software misreads.")
    for label in ("accent",):
        c = contrast_vs_white(m[label])
        if c < 4.5:
            report["warnings"].append(f"Accent colour {m[label]} is too light for print and grayscale (contrast {c:.1f}:1, need 4.5:1). Pick a darker shade.")
    if (m.get("font_files") or m.get("heading_font_files")) and not a.no_docx:
        report["warnings"].append("Custom font files are embedded in the PDF only. The .docx names the font; it needs to be installed to edit it with the same look.")

    # fit loop: tighten spacing first, then margins, then (only if allowed) type size
    steps = [(1.0, m["body_pt"], m["margin_in"], m["line_height"])]
    if target:
        steps += [(0.85, m["body_pt"], m["margin_in"], m["line_height"]),
                  (0.7, m["body_pt"], max(MIN_MARGIN_IN, m["margin_in"] - 0.1), max(1.15, m["line_height"] - 0.07)),
                  (0.6, m["body_pt"], MIN_MARGIN_IN + 0.05, 1.15)]
        if a.allow_shrink:
            b = m["body_pt"]
            while b - 0.5 >= MIN_BODY_PT:
                b -= 0.5
                steps.append((0.6, b, MIN_MARGIN_IN + 0.05, 1.15))
    built = False
    with tempfile.TemporaryDirectory() as td:
        for scale, body, margin, lh in (steps if a.engine != "libreoffice" else []):
            html_text = build_html(data, m, scale, body, margin, lh)
            try:
                cw = (PAPER[m["paper"]][2] / 72 - 2 * margin) * 96
                report["engine"] = render_pdf(html_text, pdf, td, cw)
            except Exception as e:
                report["warnings"].append(f"Browser engine unavailable ({str(e)[:160]}); using DOCX via LibreOffice.")
                break
            built = True
            m["_margin_in_used"] = margin
            report["settings"].update({"spacing_scale": scale, "body_pt": body, "margin_in": margin, "line_height": lh})
            if not target or page_count(pdf) <= target:
                break
        contact_wrapped = built and contact_wraps(pdf, data)
        if contact_wrapped:
            html_text = build_html(data, m, scale, body, margin, lh, contact_split=balanced_split(data["contact"]))
            cw = (PAPER[m["paper"]][2] / 72 - 2 * margin) * 96
            render_pdf(html_text, pdf, td, cw)
        if built and a.preview:
            (out / f"{base}.html").write_text(html_text, encoding="utf-8")

    if not a.no_docx or not built:
        docx = out / f"{base}.docx"
        mm = {**m, "body_pt": report["settings"].get("body_pt", m["body_pt"]),
              "margin_in": report["settings"].get("margin_in", m["margin_in"])}
        build_docx(data, mm, docx)
        report["files"]["docx"] = str(docx)
        if not built:
            try:
                made = docx_to_pdf(docx, out)
                if made != pdf:
                    os.replace(made, pdf)
                report["engine"] = "libreoffice-docx"
                m["_margin_in_used"] = mm["margin_in"]
                built = True
            except Exception as e:
                report["warnings"].append(str(e))
    if not built:
        print(json.dumps(report, indent=2))
        sys.exit(2)

    set_metadata(pdf, m.get("title") or f'{data.get("name", "")} Resume', data.get("name", ""), data.get("headline", "") or "Resume")
    report["files"]["pdf"] = str(pdf)
    v = verify(pdf, data, m, target)
    report["warnings"] += v.pop("warnings")
    report.update(v)
    if built and report["engine"] != "libreoffice-docx" and contact_wrapped:
        report["warnings"].append("Contact line didn't fit on one line, so it was split into two balanced lines. For a cleaner header, shorten it (drop the phone or a link, shorten the location).")
    if report["settings"].get("spacing_scale", 1) < 1:
        report["warnings"].append("Spacing was tightened to fit the target page count. Look at the preview; if it feels cramped, cut content instead.")
    if a.preview and shutil.which("pdftoppm"):
        subprocess.run(["pdftoppm", "-r", "70", "-png", str(pdf), str(out / f"{base}-preview")], check=False)
        report["files"]["previews"] = sorted(str(p) for p in out.glob(f"{base}-preview*.png"))
    if not report["engine"]:
        report["engine"] = "unknown"
    print(json.dumps(report, indent=2))
    sys.exit(0 if all(report["checks"].values()) else 1)


if __name__ == "__main__":
    main()
