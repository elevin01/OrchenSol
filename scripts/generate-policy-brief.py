#!/usr/bin/env python3
"""Regenerate the downloadable brief from its HTML source (requires reportlab)."""
from datetime import datetime, timezone
import os
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "resources/ai-policy-brief/index.html"
OUTPUT = ROOT / "assets/orchen-ai-policy-brief.pdf"


class Node:
    def __init__(self, tag="", attrs=()):
        self.tag, self.attrs, self.children = tag, dict(attrs), []

    def find(self, selector):
        return [n for n in self.walk() if selector in n.attrs.get("class", "").split()]

    def walk(self):
        for child in self.children:
            if isinstance(child, Node):
                yield child
                yield from child.walk()

    def markup(self):
        content = "".join(c.markup() if isinstance(c, Node) else escape(c) for c in self.children)
        if self.tag == "br":
            return "<br/>"
        if self.tag in ("strong", "b"):
            return f"<b>{content}</b>"
        if self.tag == "a":
            url = self.attrs.get("href", "")
            if url.startswith("/"):
                url = "https://orchen.ai" + url
            link = f'<link href="{escape(url, quote=True)}" color="#256552"><u>{content}</u></link>'
            if self.attrs.get("class") == "research-cite":
                return f'<br/><font size="9">{link}</font>'
            return link
        if self.tag == "span" and self.attrs.get("class") == "sub":
            return f'<br/><font color="#5B6560" size="9.5">{content}</font>'
        return content


class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node()
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in {"meta", "link", "br", "hr", "img", "input", "source", "wbr"}:
            self.stack.append(node)

    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def clean(text):
    text = re.sub(r"\s+", " ", text).strip()
    return text.replace("–", "-").replace("—", "-").replace("−", "-").replace("↗", "").replace("’", "'")


def main():
    font_dir = Path('/usr/share/fonts/truetype/dejavu')
    for name, filename in [('Brief', 'DejaVuSans.ttf'), ('BriefBold', 'DejaVuSans-Bold.ttf'), ('BriefDisplay', 'DejaVuSerif-Bold.ttf')]:
        pdfmetrics.registerFont(TTFont(name, str(font_dir / filename)))
    pdfmetrics.registerFontFamily('Brief', normal='Brief', bold='BriefBold', italic='Brief', boldItalic='BriefBold')
    parser = Parser()
    parser.feed(SOURCE.read_text())
    root = parser.root
    edition = root.find("brief-date")[0]
    date_text = edition.markup()
    issued = datetime.fromisoformat(edition.attrs["datetime"]).replace(tzinfo=timezone.utc, hour=12)
    # Give repeated builds of an edition the same metadata and document ID.
    os.environ.setdefault("SOURCE_DATE_EPOCH", str(int(issued.timestamp())))
    version = issued.strftime("%Y%m%d")
    downloads = [n.attrs["href"] for n in root.walk()
                 if n.tag == "a" and n.attrs.get("href", "").startswith("/assets/orchen-ai-policy-brief.pdf")]
    if not downloads or set(downloads) != {f"/assets/orchen-ai-policy-brief.pdf?v={version}"}:
        raise ValueError("Update the PDF download URLs to match the brief edition date.")
    headings = root.find("sec-h2")
    leads = root.find("ed-head__lead")
    ink, green = colors.HexColor("#233B2E"), colors.HexColor("#256552")
    styles = {
        "title": ParagraphStyle("title", fontName="BriefDisplay", fontSize=26, leading=30, textColor=ink, spaceAfter=12),
        "section": ParagraphStyle("section", fontName="BriefDisplay", fontSize=23, leading=28, textColor=ink, spaceAfter=14),
        "head": ParagraphStyle("head", fontName="BriefBold", fontSize=10.5, leading=14, textColor=green, spaceAfter=5),
        "body": ParagraphStyle("body", fontName="Brief", fontSize=10, leading=14.5, textColor=ink, spaceAfter=11),
        "policy": ParagraphStyle("policy", fontName="Brief", fontSize=11, leading=17, textColor=ink, spaceAfter=14),
        "check": ParagraphStyle("check", fontName="Brief", fontSize=10.5, leading=16, textColor=ink, spaceAfter=13),
        "small": ParagraphStyle("small", fontName="Brief", fontSize=8.5, leading=12, textColor=colors.HexColor("#5B6560"), spaceAfter=10),
    }
    def p(text, style="body"):
        return Paragraph(clean(text), styles[style])
    def footer(canvas, doc):
        if doc.page > 3:
            raise ValueError("The brief overflowed its three-page layout.")
        canvas.setStrokeColor(colors.HexColor("#D9DED7"))
        canvas.line(48, 43, 547, 43)
        canvas.setFont("Brief", 8)
        canvas.setFillColor(green)
        canvas.drawString(48, 29, f"ORCHEN  |  {date_text}  |  orchen.ai")
        canvas.drawRightString(547, 29, str(doc.page))

    doc = SimpleDocTemplate(str(OUTPUT), pagesize=(595.28, 841.89), rightMargin=48, leftMargin=48,
                           topMargin=43, bottomMargin=58, title="The AI Policy Brief for School Leaders",
                           author="Orchen", creator="Orchen", subject=f"School AI policy guide and checklist, {date_text}",
                           lang="en-US", invariant=True)
    story = [p(f"ORCHEN / FOR SCHOOL LEADERSHIP / {date_text.upper()}", "small"),
             p(root.find("hero-h1")[0].markup().replace(" for School", "<br/>for School"), "title"),
             p("01 / " + headings[0].markup(), "head"),
             p(leads[0].markup())]
    cards = root.find("feature-cell")
    assert len(cards) == 6, "Expected six evidence cards"
    for card in cards:
        figure = card.find("brief-figure")[0].markup()
        head = card.find("feature-cell__head")[0].markup()
        body = card.find("feature-cell__body")[0].markup()
        story.append(KeepTogether([p(figure + "  |  " + head, "head"), p(body)]))
    story.append(p(root.find("brief-scope")[0].markup(), "small"))
    story.extend([PageBreak(), p("02 / The decision framework", "head"),
                  p(headings[1].markup(), "section"),
                  p(root.find("sidenote")[0].markup(), "policy"), Spacer(1, 10)])
    options = root.find("row")
    assert len(options) == 3, "Expected three policy options"
    for row in options:
        story.extend([p(row.find("row-eyebrow")[0].markup(), "small"),
                      p(row.find("row-head")[0].markup(), "head"),
                      p(row.find("row-body")[0].markup(), "policy"), Spacer(1, 12)])
    story.append(p(root.find("legal-note")[0].markup(), "small"))
    story.extend([PageBreak(), p("03 / The policy checklist", "head"),
                  p(headings[2].markup(), "section"), p(leads[1].markup())])
    questions = root.find("check-text")
    assert len(questions) == 12, "Expected twelve policy questions"
    for index, question in enumerate(questions, 1):
        story.append(KeepTogether([p(f"<b>{index:02d}.</b>  " + question.markup(), "check")]))
    story.extend([Spacer(1, 8), p(root.find("brief-followup")[0].markup(), "small")])
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(OUTPUT)


if __name__ == "__main__":
    main()
