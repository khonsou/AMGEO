"""Static reading pages for the four planning guides used by the workflow."""
from html import escape
from itertools import groupby
from pathlib import PurePosixPath
import posixpath
import re
from urllib.parse import quote, urlsplit

from .workflow import PLANNING_GUIDES


GUIDE_FILES = {PurePosixPath(path).stem + ".html": path for _, path in PLANNING_GUIDES.values()}
TITLES = {PurePosixPath(path).stem + ".html": title for title, path in PLANNING_GUIDES.values()}
REPOSITORY = "https://github.com/khonsou/AMGEO"
INLINE = re.compile(r"\*\*(.+?)\*\*|`([^`]+)`|\[([^\]]+)\]\(([^)]+)\)")


def link_target(raw, source, revision, tracked_paths):
    if raw in {"http://127.0.0.1:8787/#todo", "http://127.0.0.1:8787/#questions"}:
        return "../#" + raw.split("#")[1]
    url = urlsplit(raw)
    if url.scheme or url.netloc:
        return raw if url.scheme == "https" and url.hostname and not url.username and not url.password else None
    if not url.path:
        return "#" + quote(url.fragment) if url.fragment else None
    relative = posixpath.normpath(posixpath.join(posixpath.dirname(source), url.path))
    suffix = "#" + quote(url.fragment) if url.fragment else ""
    for filename, path in GUIDE_FILES.items():
        if relative == path:
            return filename + suffix
    if relative in tracked_paths:
        kind = "blob"
    elif any(path.startswith(relative + "/") for path in tracked_paths):
        kind = "tree"
    else:
        return None
    return f"{REPOSITORY}/{kind}/{quote(revision, safe='')}/{quote(relative)}{suffix}"


def inline(line, target):
    chunks = []
    start = 0
    for match in INLINE.finditer(line):
        chunks.append(escape(line[start:match.start()]))
        bold, code, label, raw = match.groups()
        if bold is not None:
            chunks.append("<strong>" + escape(bold) + "</strong>")
        elif code is not None:
            chunks.append("<code>" + escape(code) + "</code>")
        else:
            href = target(raw)
            chunks.append(f'<a href="{escape(href)}">{escape(label)}</a>' if href else escape(label))
        start = match.end()
    chunks.append(escape(line[start:]))
    return "".join(chunks)


def block_type(line):
    if line.startswith("|"):
        return "table"
    if re.match(r"^\d+\. ", line):
        return "ol"
    if line.startswith("- "):
        return "ul"
    return "text"


def render_table(lines, format_text):
    rows = [[cell.strip() for cell in row.strip("|").split("|")] for row in lines]
    headers = rows[0]
    columns = "".join(f'<th scope="col">{format_text(label)}</th>' for label in headers)
    body = []
    for cells in rows[2:]:
        if len(cells) != len(headers):
            raise ValueError("Guide table has inconsistent columns")
        values = [f'<th scope="row">{format_text(cells[0])}</th>']
        values.extend(f'<td data-label="{escape(label)}">{format_text(cell)}</td>'
                      for label, cell in zip(headers[1:], cells[1:]))
        body.append("<tr>" + "".join(values) + "</tr>")
    return f"<table><thead><tr>{columns}</tr></thead><tbody>{''.join(body)}</tbody></table>"


def render_guide(filename, markdown, *, revision="main", tracked_paths):
    source = GUIDE_FILES[filename]

    def format_text(line):
        return inline(line, lambda raw: link_target(raw, source, revision, tracked_paths))

    sections = []
    for kind, group in groupby(markdown.splitlines(), key=block_type):
        lines = list(group)
        if kind == "table":
            sections.append(render_table(lines, format_text))
        elif kind in {"ol", "ul"}:
            start = f' start="{int(lines[0].split(".")[0])}"' if kind == "ol" else ""
            items = [f'<li>{format_text(line.split(" ", 1)[1])}</li>' for line in lines]
            sections.append(f"<{kind}{start}>{''.join(items)}</{kind}>")
        else:
            for line in lines:
                if line.startswith("## "):
                    sections.append("<h2>" + format_text(line[3:]) + "</h2>")
                elif line.startswith("# "):
                    sections.append("<h1>" + format_text(line[2:]) + "</h1>")
                elif re.fullmatch(r'<a id="b\d{2}"></a>', line):
                    sections.append(line)
                elif line.strip():
                    sections.append("<p>" + format_text(line) + "</p>")
    links = []
    for page, title in TITLES.items():
        current = ' aria-current="page"' if filename == page else ""
        links.append(f'<a href="{page}"{current}>{escape(title)}</a>')
    return f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(TITLES[filename])} · Angry Miao GEO 方法论</title><link rel="stylesheet" href="framework.css"></head>
<body><a class="skip" href="#article">跳到正文</a><div class="frame">
<header><a href="../#todo">← 返回 AM SEO / GEO 工作台</a></header>
<main id="article" tabindex="-1">{chr(10).join(sections)}</main>
<nav aria-label="四层方法论">{''.join(links)}</nav></div></body></html>
"""
