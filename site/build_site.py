#!/usr/bin/env python3
"""Render the game website from the templates/ folder next to this file.

The only network use is the read of the download counts from GitHub. Without them, the pages show no count.

Usage:
  build_site.py            write staging/site/ from approved content only
  build_site.py --preview  write staging/site-preview/ from drafts; never push this folder

Real mode takes the games at level "intro" or "public" that have a release that is not
withdrawn. Text and pictures come from games/<slug>/published/. A "public" game also needs
the web zip of that release in staging/<slug>/<version>/assets/. The release of an "intro" game
has no assets. A "public" game in port status "porting" offers the browser version only; its
release holds no install package. A "public" game with status "done" also offers the packages.

Category names, port status, game languages and donation channels come from games/registry.json.
The site has four languages. A translated document must agree with its source (translations.py).

Preview mode takes every registered game. Text comes from games/<slug>/, pictures from
staging/<slug>/<version>/preview/, the browser version from staging/<slug>/<version>/raw/web/.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import shutil
import struct
import sys
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = Path(__file__).resolve().parent / "templates"
LANGS = ("zh", "zh-Hant", "en", "ja", "fr", "es", "ru")  # "zh" is Simplified Chinese
FIELDS = {"zh": ("title", "genre"), "zh-Hant": ("title_hant", "genre_hant"),
          "en": ("title_en", "genre_en"), "fr": ("title_fr", "genre_fr"),
          "ja": ("title_ja", "genre_ja"), "es": ("title_es", "genre_es"),
          "ru": ("title_ru", "genre_ru")}  # registry fields by language
# translated language: suffix of the source documents
SOURCES = {"zh-Hant": "", "ja": ".en", "fr": ".en", "es": ".en", "ru": ".en"}
STATUSES = ("done", "porting")  # registry field "status", also the CSS class of the badge
MODES = ("auto", "light", "dark")  # theme menu, read by lang.js
COLORS = ("red", "blue", "green", "purple")  # accent colours, defined in style.css
CHANGES = ("added", "improved", "fixed", "changed", "removed", "same", "missing")  # comparison of original and port
PLATFORMS = {"windows": "Windows", "macos": "macOS", "linux": "Linux x64", "linux_arm64": "Linux ARM64",
             "android": "Android"}
PLAY_ON = {"windows": "Windows", "macos": "macOS", "linux": "Linux", "android": "Android"}  # filter "Where to play"
DOWNLOADS_SHOWN_FROM = 50  # a game page shows the download count from this number on
COUNTS_SHOWN_FROM = 50  # plays and visits are shown from this number on
SORTS = ("default", "number", "updated", "name", "progress")  # sort menu of the home page, read by site.js
MORE_GAMES = "<!-- more games -->"
# The shortcut buttons of the play page: (code, key) of the keyboard event.
TOOLS = {"saves": ("F6", "F6"), "save": ("F5", "F5"), "settings": ("F10", "F10"), "speed": ("Tab", "Tab"),
         "menu": ("KeyM", "m")}


def stop(message: str) -> None:
    sys.exit(f"STOP: {message}")


def fill(name: str, values: dict[str, str]) -> str:
    def value(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in values:
            stop(f"{name}: placeholder has no value: {key}")
        return values[key]

    return re.sub(r"\{\{([a-z_]+)\}\}", value, (TEMPLATES / name).read_text(encoding="utf-8"))


def anchor(text: str) -> str:
    """The id of a heading, as GitHub makes it."""
    return re.sub(r"[^\w\- ]", "", text.lower()).strip().replace(" ", "-")


def inline(text: str) -> str:
    """Bold, code and links. A link to a section of the README stays on the page."""
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)

    def link(match: re.Match[str]) -> str:
        label, target = match.group(1), match.group(2)
        if target.startswith(("https://", "http://")):
            return f'<a href="{target.replace(chr(34), "%22")}">{label}</a>'
        section = re.match(r"(?:(?:README|INTRO|COMPARE)(?:\.(?:en|fr|ja|es|ru|zh-Hant))?\.md)?#(.+)", target)
        if section:
            return f'<a href="#{html.escape(anchor(urllib.parse.unquote(section.group(1))))}">{label}</a>'
        return label

    return re.sub(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)", link, out)


def plain(text: str) -> str:
    return re.sub(r"\[([^\]]+)\]\([^)]*\)|\*\*|`", lambda m: m.group(1) or "", text)


def blocks(text: str, source: Path) -> tuple[str, list[tuple]]:
    """Read the Markdown that the game templates use. Return (title, blocks)."""
    title, found = "", []
    lines = text.splitlines()
    index = 0
    local_links = re.compile(r"(\[[^\]]+\]\([^):]+\.md\)(\s*·\s*)?)+")
    special = re.compile(r"(#{1,3} |\||- |\d+\. |!\[)")
    while index < len(lines):
        line = lines[index].rstrip()
        if not line or local_links.fullmatch(line):
            index += 1
            continue
        if line.startswith(("```", "<", ">", "    ", "\t", "  - ")):
            stop(f"{source.name} line {index + 1}: this Markdown is not supported: {line[:40]}")
        heading = re.match(r"(#{1,3}) (.+)", line)
        if heading:
            level = len(heading.group(1))
            if level == 1 and not title:
                title = heading.group(2)
            else:
                found.append(("h", level, heading.group(2)))
            index += 1
        elif line.startswith("!["):
            found.append(("image",))  # the gallery shows the pictures
            index += 1
        elif line.startswith("|"):
            rows = []
            while index < len(lines) and lines[index].startswith("|"):
                cells = [c.strip() for c in lines[index].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                index += 1
            found.append(("table", rows))
        elif re.match(r"(- |\d+\. )", line):
            tag = "ul" if line.startswith("- ") else "ol"
            marker = r"- " if tag == "ul" else r"\d+\. "
            items = []
            while index < len(lines) and re.match(marker, lines[index]):
                items.append(re.sub("^" + marker, "", lines[index]))
                index += 1
            found.append((tag, items))
        else:
            paragraph = []
            while index < len(lines) and lines[index].strip() and not special.match(lines[index]):
                paragraph.append(lines[index].strip())
                index += 1
            found.append(("p", paragraph))
    return title, found


def page_body(documents: list[list[tuple]], words: dict, game: dict | None = None) -> tuple[str, str, str]:
    """Join the documents of one game. Return (body, table of contents, intro paragraphs).

    The "about" section is the intro. The card and the top of the game page show it in full,
    so the body and the table of contents do not repeat it.
    """
    body, contents, used, intro = [], [], set(), []
    for number, document in enumerate(documents):
        heading_now, skip = "", False  # the lines before the first section of each document
        folded, versions = False, 0  # each version of the changelog folds, only the newest starts open
        for block in document:
            kind = block[0]
            if folded and kind == "h":
                body.append("</details>")
                folded = False
            if kind == "h" and block[1] == 2:
                heading_now, skip = block[2], block[2] == words["screenshots_section"]
            if skip or kind == "image":
                continue
            if heading_now == words["about"]:
                if kind == "p":
                    intro.append(block[1])
                elif not (kind == "h" and block[1] == 2):
                    stop(f"the section \"{heading_now}\" must have paragraphs only")
                continue
            if kind == "h":
                key = base = anchor(block[2])
                count = 1
                while key in used:
                    count += 1
                    key = f"{base}-{count}"
                used.add(key)
                number_of = re.match(r"[0-9.]+", block[2])
                logged = block[1] == 3 and heading_now == words["changelog_section"] and number_of
                badge_of = " " + stage_badge(game, number_of.group(), words) if logged else ""
                title = f'<h{block[1]} id="{html.escape(key)}">{inline(block[2])}{badge_of}</h{block[1]}>'
                if block[1] == 3 and heading_now == words["changelog_section"]:
                    versions += 1
                    folded = True
                    title = f'<details class="log"{" open" if versions == 1 else ""}>\n<summary>{title}</summary>'
                body.append(title)
                if block[1] == 2 and block[2] == words["changelog_section"]:
                    body.append(f'<p class="small text-body-secondary">{words["stage_legend"]}</p>')
                if block[1] == 2:
                    contents.append(f'<li class="nav-item"><a class="nav-link py-1 px-2" href="#{html.escape(key)}">'
                                    f'{inline(block[2])}</a></li>')
            elif kind == "p":
                first = block[1][0]
                # The top of the page already shows these two lines.
                if not heading_now and (first.startswith((words["version_line"], words["status_line"], words["unofficial_prefix"]))):
                    continue
                body.append("<p>" + "<br>\n".join(inline(t) for t in block[1]) + "</p>")
            elif kind == "table":
                head, *rows = block[1]
                if head == words["facts_header"] and number == 0:
                    facts = [
                        f'<div class="list-group-item"><div class="row gx-3"><dt class="col-12 col-sm-4 col-xl-3 fw-normal '
                        f'text-body-secondary">{inline(r[0])}</dt><dd class="col-12 col-sm-8 col-xl-9 mb-0">{inline(r[1])}</dd>'
                        f'</div></div>'
                        for r in rows
                    ]
                    body.append('<dl class="facts list-group mb-3">\n' + "\n".join(facts) + "\n</dl>")
                else:
                    table = ["<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead>"]
                    # A phone shows a table of three or more columns as blocks. Each value then needs its column name.
                    labels = [""] + [f' data-label="{html.escape(plain(c))}"' for c in head[1:]]
                    table += ["<tr>" + "".join(f"<td{label}>{inline(c)}</td>" for label, c in zip(labels, r)) + "</tr>"
                              for r in rows]
                    stack = " stack" if len(head) > 2 else ""
                    body.append(f'<div class="table-responsive border rounded-3 mb-3{stack}">'
                                '<table class="table table-hover align-top small mb-0">\n'
                                + "\n".join(table) + "\n</table></div>")
            else:
                items = "\n".join(f"<li>{inline(item)}</li>" for item in block[1])
                body.append(f"<{kind}>\n{items}\n</{kind}>")
        if folded:
            body.append("</details>")
    return "\n".join(body), "\n".join(contents), intro


def request_tile(words: dict, repo_url: str) -> str:
    """The last tile of the game list: it asks the reader which game to port next."""
    return ('<li class="col card-request"><div class="h-100 rounded-4 p-4 d-flex flex-column justify-content-center '
            f'text-center">\n<h2 class="h6">{words["request_title"]}</h2>\n'
            f'<p class="small text-body-secondary">{words["request_text"]}</p>\n'
            f'<p class="mb-0"><a class="btn btn-sm btn-outline-secondary rounded-pill" '
            f'href="{html.escape(repo_url)}/issues/new?template=request.yml">{words["request_button"]}</a></p>\n'
            '</div></li>')


def first_sentence(text: str) -> str:
    match = re.match(r".+?(。|[.!?](?=\s|$))", text)
    return match.group(0) if match else text


def comparison(found: list[tuple], words: dict, source: Path) -> tuple[str, str, list[tuple]]:
    """Take the first section of a comparison document. Return (card, contents entry, other blocks).

    That section holds the table "original against port". Its last column is one of the change words.
    The card shows the aspects grouped by change; the table itself is folded.
    """
    starts = [i for i, block in enumerate(found) if block[0] == "h" and block[1] == 2]
    if not starts:
        stop(f"{source.name} has no section")
    end = starts[1] if len(starts) > 1 else len(found)
    heading, section, rest = found[starts[0]][2], found[starts[0] + 1:end], found[end:]
    tables = [block[1] for block in section if block[0] == "table"]
    if len(tables) != 1 or tables[0][0] != words["compare_header"] or any(b[0] not in ("p", "table") for b in section):
        stop(f"{source.name}: the first section needs one table with the header {words['compare_header']}")
    kinds = {words[f"change_{kind}"]: kind for kind in CHANGES}
    rows, aspects = [], {kind: [] for kind in CHANGES}
    for row in tables[0][1:]:
        if len(row) != 4 or row[3] not in kinds:
            stop(f"{source.name}: the last column must be one of {', '.join(kinds)}: {row}")
        kind = kinds[row[3]]
        aspects[kind].append(f"<span>{inline(row[0])}</span>")
        rows.append(f'<tr><th scope="row">{inline(row[0])}</th>'
                    f'<td data-label="{html.escape(words["compare_header"][1])}">{inline(row[1])}</td>'
                    f'<td data-label="{html.escape(words["compare_header"][2])}">{inline(row[2])}</td>'
                    f'<td class="change-cell"><span class="change kind-{kind}">{html.escape(row[3])}</span></td></tr>')
    total = len(rows)
    used = {kind: names for kind, names in aspects.items() if names}
    bar = "".join(
        f'<div class="progress" role="progressbar" aria-label="{html.escape(words[f"change_{k}"])}" aria-valuenow="{len(n)}" '
        f'aria-valuemin="0" aria-valuemax="{total}" style="width: {100 * len(n) / total:.2f}%">'
        f'<div class="progress-bar kind-{k}"></div></div>' for k, n in used.items())
    groups = "\n".join(
        f'<div class="change-group"><dt><span class="change kind-{k}">{html.escape(words[f"change_{k}"])} {len(n)}</span></dt>'
        f'<dd>{" · ".join(n)}</dd></div>' for k, n in used.items())
    head = "".join(f'<th scope="col">{html.escape(c)}</th>' for c in words["compare_header"])
    notes = "".join("<p class=\"small text-body-secondary mt-3 mb-0\">" + "<br>\n".join(inline(t) for t in block[1])
                    + "</p>" for block in section if block[0] == "p")
    key = html.escape(anchor(heading))
    card = (f'<section class="compare card border-0 shadow-sm mt-4" aria-labelledby="{key}">\n'
            f'<div class="card-body p-3 p-md-4">\n<h2 class="h4" id="{key}">{inline(heading)}</h2>\n'
            f'<div class="progress-stacked my-3">{bar}</div>\n<dl class="change-groups small">\n{groups}\n</dl>\n'
            f'<details class="compare-full">\n<summary class="btn btn-sm btn-outline-secondary">'
            f'<span class="when-closed">{html.escape(words["compare_show"].replace("{count}", str(total)))}</span>'
            f'<span class="when-open">{html.escape(words["compare_hide"])}</span></summary>\n'
            f'<table class="table align-top small mt-3 mb-0">\n<thead><tr>{head}</tr></thead>\n<tbody>\n'
            + "\n".join(rows) + f"\n</tbody>\n</table>\n{notes}\n</details>\n</div>\n</section>")
    entry = f'<li class="nav-item"><a class="nav-link py-1 px-2" href="#{key}">{inline(heading)}</a></li>'
    return card, entry, rest


def added_content(source: Path, words: dict, lang: str) -> tuple[str, str]:
    """The list of the content that a game adds, one folded table for each pack. Return (card, contents entry)."""
    if not source.is_file():
        return "", ""
    packs = json.loads(source.read_text(encoding="utf-8"))["packs"]

    def text(cell: dict) -> str:
        if not cell.get(lang):
            stop(f"{source.relative_to(ROOT)}: a text without \"{lang}\": {cell}")
        return html.escape(cell[lang])

    folds = []
    for pack in packs:
        head = "".join(f'<th scope="col">{text(column)}</th>' for column in pack["columns"])
        rows = "\n".join(
            f'<tr><th scope="row">{text(row[0])}</th>'
            + "".join(f'<td data-label="{text(column)}">{text(cell)}</td>'
                      for column, cell in zip(pack["columns"][1:], row[1:], strict=True))
            + "</tr>" for row in pack["rows"])
        table = (f'<table class="table align-top small mt-2 mb-0">\n<thead><tr>{head}</tr></thead>\n'
                 f'<tbody>\n{rows}\n</tbody>\n</table>\n') if pack["rows"] else ""
        count = f' <span class="badge rounded-pill text-bg-secondary">{len(pack["rows"])}</span>' if pack["rows"] else ""
        folds.append(f'<details class="pack border-top py-2">\n<summary><span class="fw-semibold">{text(pack["title"])}</span>'
                     f'{count}</summary>\n<p class="small text-body-secondary mt-2 mb-0">{text(pack["about"])}</p>\n'
                     f'{table}</details>')
    card = (f'<section class="extras card border-0 shadow-sm mt-4" aria-labelledby="added-content">\n'
            f'<div class="card-body p-3 p-md-4">\n<h2 class="h4" id="added-content">{words["extras_heading"]}</h2>\n'
            f'<p class="small">{words["extras_intro"]}</p>\n' + "\n".join(folds) + "\n</div>\n</section>")
    entry = f'<li class="nav-item"><a class="nav-link py-1 px-2" href="#added-content">{words["extras_heading"]}</a></li>'
    return card, entry


def progress_of(game: dict, version: str) -> tuple[int, int, int]:
    """(done, total, open) of the required items of the shown version. It must agree with the port status.

    "done_by_user" is the date on which the user declared the port complete while the porting
    project still had required items open. The counts stay as the porting project gives them.
    """
    found = game.get("progress") or {}
    done, total = found.get("done"), found.get("total")
    if not (isinstance(done, int) and isinstance(total, int) and 0 <= done <= total and total):
        stop(f"{game['slug']}: registry field \"progress\" needs done and total; see scan.py")
    required = total - done
    if found.get("version") != version:
        stop(f"{game['slug']}: registry \"progress\" is for version {found.get('version')}, the page shows {version}")
    declared = game["status"] == "done" and game.get("done_by_user")
    if (game["status"] == "done") != (required == 0) and not declared:
        stop(f"{game['slug']}: registry \"status\" {game['status']} does not agree with {required} required items open")
    return done, total, required


def progress_blocks(done: int, total: int, required: int, words: dict) -> tuple[str, str]:
    """The progress of a card and of a game page. A finished port shows none."""
    if required == 0:
        return "", ""
    name = html.escape(words["progress_label"])
    values = {
        "progress_label": words["progress_label"], "card_progress": words["card_progress"],
        "progress_note": html.escape(words["progress_note"]), "progress_count": f"{done} / {total}",
        "progress_bar": (f'<div class="progress" role="progressbar" aria-label="{name}" aria-valuenow="{done}" '
                         f'aria-valuemin="0" aria-valuemax="{total}"><div class="progress-bar bg-warning" '
                         f'style="width: {100 * done / total:.2f}%"></div></div>'),
    }
    return fill("card-progress.html", values), fill("game-progress.html", values)


def tags(keys: dict, config: dict, strings: dict, lang: str, href: str | None) -> str:
    """The category tags of one game: links to the filtered list, or plain tags for a card."""
    out = []
    for group, values in keys.items():
        if group in ("language", "status", "platform"):
            continue
        extra = " tag-port" if group == "port" else ""
        for key in values:
            text = html.escape(label(config, strings, group, key, lang))
            if href:
                out.append(f'<a class="badge rounded-pill border text-body fw-normal text-decoration-none{extra}" '
                           f'href="{href}?{group}={key}">{text}</a>')
            else:
                out.append(f'<span class="badge rounded-pill border text-body-secondary fw-normal{extra}">{text}</span>')
    return "\n".join(out)


def counter_code(registry: dict) -> str:
    """The GoatCounter code of the site, or "" while the site counts nothing."""
    code = registry["site"].get("goatcounter", "")
    if code and not re.fullmatch(r"[a-z0-9-]+", code):
        stop("registry field \"goatcounter\" is the code in https://CODE.goatcounter.com: a-z, 0-9 and -")
    return code


def counter_script(code: str) -> str:
    if not code:
        return ""
    # A numbered version with its hash: the browser refuses a changed file. The pair is in
    # https://www.goatcounter.com/help/countjs-versions
    return (f'<script data-goatcounter="https://{code}.goatcounter.com/count" async '
            f'src="https://gc.zgo.at/count.v5.js" crossorigin="anonymous" '
            f'integrity="sha384-atnOLvQb9t+jTSipvd75X2yginT4PjVbqDdlJAmxMm+wYElFmeR6EmLP5bYeoRVQ"></script>\n')


def counter(code: str, key: str, text: str, classes: str, tag: str = "span") -> str:
    """A number that site.js reads from the counter. It stays hidden while it is small."""
    if not code:
        return ""
    return (f'<{tag} class="{classes}" data-counter="https://{code}.goatcounter.com/counter/{key}.json" '
            f'data-text="{html.escape(text)}" data-from="{COUNTS_SHOWN_FROM}" hidden></{tag}>')


def donate_progress(entries: list[dict], words: dict, page_suffix: str) -> str:
    """One row for each shown game: what the porting work is now."""
    rows = []
    for entry in entries:
        bar = ""
        if entry["status"] == "done":
            state, share, colour = words["donate_done"], 100, "bg-success"
        elif entry["early"]:
            state, share, colour = words["donate_early"], 0, ""
        else:
            state = words["donate_porting"].replace("{done}", str(entry["done"])).replace("{total}", str(entry["total"]))
            share, colour = 100 * entry["done"] / entry["total"], "bg-warning"
        if colour:
            bar = (f'<div class="progress mt-2" aria-hidden="true"><div class="progress-bar {colour}" '
                   f'style="width: {share:.2f}%"></div></div>')
        rows.append(f'<li class="list-group-item">\n<div class="d-flex justify-content-between align-items-baseline gap-3">'
                    f'<a href="{entry["slug"]}/index{page_suffix}.html">{html.escape(entry["name"])}</a>'
                    f'<span class="small text-body-secondary text-end">{state}</span></div>\n{bar}</li>')
    return "\n".join(rows)


def donate_help(words: dict, targets: dict[str, str]) -> str:
    """The ways to help without money. "targets": the address of each kind of card."""
    cards = []
    for title, text, button, kind in words["donate_cards"]:
        if kind == "share":
            action = (f'<button type="button" class="share btn btn-outline-secondary btn-sm mt-auto align-self-start" '
                      f'data-title="{html.escape(words["site_name"])}" data-url="{html.escape(targets[kind])}" '
                      f'data-done="{html.escape(words["share_done"])}" hidden>{button}</button>')
        else:
            action = (f'<a class="btn btn-outline-secondary btn-sm mt-auto align-self-start" '
                      f'href="{html.escape(targets[kind])}" rel="noopener">{button}</a>')
        cards.append(f'<div class="col"><div class="card border-0 shadow-sm h-100"><div class="card-body d-flex flex-column">'
                     f'\n<h3 class="h6">{title}</h3>\n<p class="small text-body-secondary">{text}</p>\n{action}\n'
                     f'</div></div></div>')
    return "\n".join(cards)


def dashboard(entries: list[dict], words: dict) -> str:
    """The totals of all shown ports."""
    if not entries:
        return ""
    totals = [
        (words["stat_games"], len(entries)),
        (words["status_done"], sum(e["status"] == "done" for e in entries)),
        (words["stat_fixes"], sum(e["fixes"] for e in entries)),
        (words["stat_better"], sum(e["better"] for e in entries)),
        (words["stat_content"], sum(e["content"] for e in entries)),
    ]
    stats = "\n".join(f'<div class="stat"><dt>{html.escape(name)}</dt><dd>{number}</dd></div>' for name, number in totals)
    return fill("dashboard.html", {
        "heading": words["dashboard_heading"], "stats": stats,
    })


def warn_missing_glyphs() -> None:
    """The pixel fonts are subsets. A new character in a name or a heading shows in another font."""
    known = set((TEMPLATES / "fonts" / "chars.txt").read_text(encoding="utf-8"))
    texts = [TEMPLATES / "strings.json", ROOT / "games" / "registry.json"]
    used = "".join(path.read_text(encoding="utf-8") for path in texts)
    for document in ROOT.glob("games/*/published/*.md"):
        used += "".join(line for line in document.read_text(encoding="utf-8").splitlines() if line.startswith("#"))
    missing = sorted(set(used) - known - {"\n"})
    if missing:
        print(f"WARNING: the pixel fonts miss {len(missing)} characters, run fonts.py: {''.join(missing[:40])}")


def stage(game: dict, version: str) -> str:
    """"complete" for the version that completed the port, "optimized" after it. Before it,
    "preview" from half of the required items, "dev" below half.
    """
    def numbers(v: str) -> list[int]:
        return [int(n) for n in re.findall(r"\d+", v)]

    mine, done = numbers(version), game.get("done_version")
    if done and mine >= numbers(done):
        return "complete" if mine == numbers(done) else "optimized"
    # A version without a record takes the next recorded one: progress only goes up.
    for release in game["releases"]:
        if release.get("progress") and numbers(release["version"]) >= mine:
            have, total = release["progress"]
            return "dev" if have * 2 < total else "preview"
    return "preview"


def stage_badge(game: dict, version: str, words: dict) -> str:
    kind = stage(game, version)
    return f'<span class="stage stage-{kind}">{words[f"stage_{kind}"]}</span>'


def latest_release(game: dict) -> dict | None:
    live = [r for r in game["releases"] if not r.get("withdrawn")]
    return live[-1] if live else None


def preview_version(slug: str) -> str:
    base = ROOT / "staging" / slug
    found = [p.parent.name for p in base.glob("*/snapshot.json")]
    if not found:
        stop(f"{slug}: no snapshot; run snapshot.py {slug}")
    return max(found, key=lambda v: [int(n) for n in re.findall(r"\d+", v)])


def unpack(archive: Path, expected: str, target: Path) -> None:
    if not archive.is_file():
        stop(f"missing {archive.relative_to(ROOT)}; get it with gh release download")
    if hashlib.sha256(archive.read_bytes()).hexdigest() != expected:
        stop(f"sha256 of {archive.name} differs from the registry")
    with zipfile.ZipFile(archive) as zipped:
        zipped.extractall(target)
    if not (target / "index.html").is_file():
        stop(f"{archive.name} has no index.html at its top level")


def pictures(source: Path, target: Path, languages: list[str], slug: str) -> tuple[list[str], dict[str, str]]:
    """Copy the screenshots. Return the file names and the folder of each game language.

    The folder of the first game language is the root. Each other language has a sub-folder with the
    same file names: the same name means the same scene.
    """
    names = sorted(p.name for p in source.glob("*.png")) if source.is_dir() else []
    folders = {code: "" if code == languages[0] else f"{code}/" for code in languages}
    for code, folder in folders.items():
        found = sorted(p.name for p in (source / folder).glob("*.png"))
        if found != names:
            stop(f"{slug}: the screenshots for {code} must have the same file names as the others: {names}")
        if names:
            (target / folder).mkdir(parents=True, exist_ok=True)
            for name in names:
                shutil.copyfile(source / folder / name, target / folder / name)
    return names, folders


def picture_language(languages: list[str], site_lang: str) -> str:
    """The game language of the screenshots on a page in one site language."""
    if site_lang.startswith("zh"):
        choices = ["zh-Hant" if site_lang == "zh-Hant" else "zh-Hans", "zh-Hans", "zh-Hant"]
    else:
        choices = [site_lang, "en"]
    return next((code for code in choices if code in languages), languages[0])


def download_counts(repo: str) -> dict[str, int]:
    """Package downloads of each release tag, as GitHub counts them. Empty if GitHub does not answer.

    The web zip is not counted: the site workflow downloads it at every build.
    """
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "site-build"}
    if os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f'Bearer {os.environ["GH_TOKEN"]}'
    request = urllib.request.Request(f"https://api.github.com/repos/{repo}/releases?per_page=100", headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:
            releases = json.load(answer)
    except (OSError, ValueError) as error:
        print(f"download counts left out: {error}")
        return {}
    counts = {}
    for release in releases:
        files = {asset["name"]: asset["download_count"] for asset in release["assets"]}
        counts[release["tag_name"]] = sum(files[name] for _, _, name in packages(list(files)))
    return counts


def section(document: list[tuple], heading: str) -> list[tuple]:
    """The blocks of one level-2 section, without its heading."""
    if ("h", 2, heading) not in document:
        return []
    rest = document[document.index(("h", 2, heading)) + 1:]
    end = next((i for i, block in enumerate(rest) if block[0] == "h" and block[1] == 2), len(rest))
    return rest[:end]


def latest_changes(readme: list[tuple], version: str, words: dict, game: dict) -> str:
    """The changelog entry of the shown version, for the top of the game page. Empty without one."""
    entries = section(readme, words["changelog_section"])
    if not (entries and entries[0][0] == "h" and entries[0][2].startswith(version)):
        return ""
    items = []
    for block in entries[1:]:
        if block[0] == "h":
            break
        if block[0] in ("ul", "ol"):
            items += [f"<li>{inline(item)}</li>" for item in block[1]]
    if not items:
        return ""
    shown, folded = items[:4], items[4:]
    more = (f'<details class="latest-more"><summary>{words["latest_more"].replace("{count}", str(len(folded)))}'
            f'</summary>\n<ul>\n' + "\n".join(folded) + "\n</ul></details>\n") if folded else ""
    return ('<section class="latest card border-0 shadow-sm mt-3" id="latest">\n<div class="card-body p-3 p-md-4">\n'
            f'<h2 class="h5">{words["latest_heading"]} <span class="text-body-secondary fw-normal fs-6">'
            f'{inline(entries[0][2])}</span> {stage_badge(game, version, words)}</h2>\n<ul class="mb-1">\n' + "\n".join(shown) + "\n</ul>\n" + more
            + f'<a class="small" href="#{html.escape(anchor(words["changelog_section"]))}">{words["latest_all"]}</a>\n'
            "</div>\n</section>")


def changelog_items(readme: list[tuple], version: str, words: dict) -> list[str]:
    """The changes of one version as plain text. Empty if the changelog has no entry for it."""
    items, found = [], False
    for block in section(readme, words["changelog_section"]):
        if block[0] == "h":
            number = re.match(r"[0-9.]+", block[2])
            found = bool(number) and number.group() == version
        elif found and block[0] in ("ul", "ol"):
            items += [plain(item) for item in block[1]]
    return items


def feed(updates: list[tuple], words: dict, address: str, home: str) -> str:
    """The Atom feed of one language: the newest releases. "updates" holds (date, title, link, items)."""
    newest = sorted(updates, key=lambda update: update[0], reverse=True)[:30]
    entries = []
    for date, title, link, items in newest:
        listed = "".join(f"<li>{html.escape(item)}</li>" for item in items)
        entries.append(f'<entry><title>{html.escape(title)}</title><id>{html.escape(link)}</id>'
                       f'<link href="{html.escape(link)}"/><updated>{date}T00:00:00Z</updated>'
                       f'<content type="html">{html.escape(f"<ul>{listed}</ul>")}</content></entry>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
            f'<title>{html.escape(words["feed_title"])}</title><id>{html.escape(address)}</id>\n'
            f'<link rel="self" href="{html.escape(address)}"/><link href="{html.escape(home)}"/>\n'
            f'<updated>{newest[0][0]}T00:00:00Z</updated><author><name>{html.escape(words["site_name"])}</name></author>\n'
            + "\n".join(entries) + "\n</feed>\n")


RSS_ICON = ('<svg class="rss" width="{size}" height="{size}" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true">'
            '<circle cx="3" cy="13" r="2"/><path d="M1 6.5v2.2A6.3 6.3 0 0 1 7.3 15h2.2A8.5 8.5 0 0 0 1 6.5z"/>'
            '<path d="M1 1v2.2A11.8 11.8 0 0 1 12.8 15H15A14 14 0 0 0 1 1z"/></svg>')


def release_list(updates: list[tuple], words: dict) -> str:
    """The releases of the updates page, newest first. "updates" is the same list as the feed's."""
    def changes(items: list[str]) -> str:
        return '<ul class="small mb-0">' + "".join(f"<li>{html.escape(item)}</li>" for item in items) + "</ul>"

    def more(items: list[str]) -> str:
        if not items:
            return ""
        summary = words["latest_more"].replace("{count}", str(len(items)))
        return f'<details class="latest-more small"><summary>{summary}</summary>{changes(items)}</details>'

    return "\n".join(
        f'<li><h2 class="h6 mb-0"><a href="{html.escape(link)}">{html.escape(title)}</a></h2>\n'
        f'<p class="small text-body-secondary mb-1"><time datetime="{date}">{date}</time></p>\n'
        f'{changes(items[:4])}{more(items[4:])}</li>'
        for date, title, link, items in sorted(updates, key=lambda update: update[0], reverse=True))


def game_data(values: dict) -> str:
    """The description of a game for search engines (schema.org)."""
    data = {"@context": "https://schema.org", "@type": "VideoGame", "applicationCategory": "Game",
            "isAccessibleForFree": True} | {key: value for key, value in values.items() if value}
    # "</" would end the script element.
    text = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{text}</script>'


def game_list(games: list[tuple], site_url: str) -> str:
    """The games of the home page for search engines (schema.org). "games" holds (name, address)."""
    items = [{"@type": "ListItem", "position": i, "name": name, "url": site_url + address}
             for i, (name, address) in enumerate(games, 1)]
    data = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": items}
    # "</" would end the script element.
    text = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{text}</script>'


def app_manifest(name: str, start: str, language: str) -> str:
    """The description that lets a phone put one game on its home screen. The folder is the play folder."""
    icons = [{"src": f"../../assets/icons/icon-{size}.png", "sizes": f"{size}x{size}", "type": "image/png",
              "purpose": "any maskable"} for size in (192, 512)]
    return json.dumps({"name": name, "short_name": name, "lang": language, "start_url": start, "scope": "./",
                       "display": "standalone", "background_color": "#000000", "theme_color": "#a8332a",
                       "icons": icons}, ensure_ascii=False) + "\n"


def not_found(strings: dict, site_url: str) -> str:
    """The page GitHub Pages shows for a missing address. It is served at any depth: links are full."""
    entries = "\n".join(
        f'<li class="mb-4" lang="{strings[c]["html_lang"]}">\n<p class="mb-2">{strings[c]["not_found"]}</p>\n'
        f'<a class="btn btn-outline-secondary rounded-pill" '
        f'href="{html.escape(site_url)}index{strings[c]["page_suffix"]}.html">{strings[c]["not_found_home"]}</a>\n</li>'
        for c in LANGS)
    return fill("404.html", {"site_url": html.escape(site_url), "asset_version": asset_version(), "entries": entries})


def project_name(pck: Path) -> str:
    """The Godot project name of a web package. The browser game keeps its saves under this name."""
    key = b"application/config/name"
    data = pck.read_bytes()
    # project.binary holds: key length, key, value length, value type (4 is a string), string length, string.
    at = data.find(struct.pack("<I", len(key)) + key)
    if at < 0:
        sys.exit(f"STOP: no project name in {pck}")
    start = at + 4 + len(key)
    _, kind, size = struct.unpack_from("<III", data, start)
    if kind != 4:
        sys.exit(f"STOP: the project name in {pck} is not a string")
    return data[start + 12:start + 12 + size].decode("utf-8")


def more_games(slug: str, games: list[dict], words: dict) -> str:
    """Up to four other games, the ones that share the most type and theme first."""
    this = next(game for game in games if game["slug"] == slug)
    rest = sorted((game for game in games if game is not this), key=lambda game: -len(game["kinds"] & this["kinds"]))
    if not rest:
        return ""
    items = "\n".join(
        f'<li><a href="../{game["slug"]}/index{words["page_suffix"]}.html">'
        f'<div class="ratio cover-ratio">{game["cover"]}</div>'
        f'<strong>{html.escape(game["name"])}</strong><small>{html.escape(game["genre"])}</small></a></li>'
        for game in rest[:4]
    )
    return (f'<section class="more-games mt-4" aria-labelledby="more-games">\n'
            f'<h2 class="h5 mb-3" id="more-games">{words["more_games"]}</h2>\n<ul>\n{items}\n</ul>\n</section>')


def picture_size(picture: Path) -> str:
    """The width and height of a PNG file, so that the page keeps its place while the picture loads."""
    width, height = struct.unpack(">II", picture.read_bytes()[16:24])
    return f'width="{width}" height="{height}"'


def key_button(code: str, key: str, inside: str, attributes: str) -> str:
    """A button of the play page that sends one key to the game."""
    return f'<button type="button" data-code="{code}" data-key="{key}" {attributes}>{inside}</button>'


def play_tools(names: list[str], words: dict) -> str:
    """The shortcut buttons beside the game. The registry names those that the game has."""
    return "\n".join(
        key_button(*TOOLS[name], f'{words["tool_" + name]} <small class="opacity-75">{TOOLS[name][1].upper()}</small>',
                   'class="btn btn-sm btn-outline-secondary"')
        for name in names
    )


def play_pad(skills: dict, words: dict) -> str:
    """The buttons on the screen: the phone keys 2 4 6 8 5, the skill keys of the game, and back."""
    def button(area: str, code: str, key: str, face: str, label: str) -> str:
        return key_button(code, key, face, f'data-pad="{area}" aria-label="{html.escape(label)}"')

    move = [button(area, f"Digit{key}", key, face, words["pad_" + area])
            for area, key, face in (("up", "2", "&#9650;"), ("left", "4", "&#9664;"), ("right", "6", "&#9654;"),
                                    ("down", "8", "&#9660;"))]
    act = [button("skill", f"Digit{key}", key, f'{key}<small>{words["pad_" + skill]}</small>', words["pad_" + skill])
           for key, skill in skills.items()]
    back = button("back", "Escape", "Escape", f'&#8617;<small>{words["pad_back"]}</small>', words["pad_back"])
    ok = button("ok", "Digit5", "5", f'OK<small>{words["pad_ok"]}</small>', words["pad_ok"])
    # Three columns: the back button ends the first row and the confirm button ends the second.
    act = [*act[:2], back, *act[2:], ok]
    return ('<div class="pad pad-move">\n' + "\n".join(move) + '\n</div>\n'
            '<div class="pad pad-act">\n' + "\n".join(act) + '\n</div>\n')


def play_keys(controls: list[tuple], words: dict) -> str:
    """The keyboard keys beside the game, and the whole controls section of the README, folded."""
    if not controls:
        return ""
    table = next((block[1] for block in controls if block[0] == "table"), [])
    rows = "\n".join(f'<tr><th scope="row" class="fw-normal">{inline(row[0])}</th><td>{inline(row[1])}</td></tr>'
                     for row in table[1:])
    whole = page_body([[("h", 2, words["controls_section"]), *controls]], words)[0]
    return (f'<div class="keyboard-only">\n<h2>{words["table_heading"]}</h2>\n'
            f'<table class="table table-sm">\n<tbody>\n{rows}\n</tbody>\n</table>\n</div>\n'
            f'<details><summary>{words["all_controls"]}</summary>\n{whole}\n</details>')


def play_page(strings: dict, lang: str, preview: bool, *, entry: bool, name: str, game: dict, controls: list[tuple],
              save: str, repo_url: str, site_url: str, folder: str, code: str, version: str) -> str:
    """The page around the browser game of one language. The game files are in play/<version>/.

    A new folder for each version: a browser cannot mix or keep the files of an older one.
    """
    words = strings[lang]
    pad = game.get("needs_keyboard", False)
    pad_button = (f'<button type="button" class="play-pad-toggle btn btn-sm btn-outline-secondary rounded-pill '
                  f'text-nowrap" aria-pressed="false" aria-label="{words["pad_button"]}" title="{words["pad_button"]}">'
                  f'<span class="d-sm-none" aria-hidden="true">&#9000;&#65038;</span>'
                  f'<span class="d-none d-sm-inline">{words["pad_button"]}</span></button>\n' if pad else "")
    return fill("play.html", {
        "lang": words["html_lang"], "auto": "true" if entry else "false",
        "title": html.escape(words["title_play_page"].replace("{name}", name)),
        "description": html.escape(words["title_play_page"].replace("{name}", name).split(" | ")[0]
                                   + (" " if lang in ("en", "fr", "es", "ru") else "。") + words["about_web"]),
        "alternates": alternates(strings, site_url, folder, "index", "" if entry else f'index{words["page_suffix"]}.html'),
        "root": "../../", "asset_version": asset_version(),
        "version": html.escape(version), "version_word": words["version_word"], "build": build_id(),
        "new_version": words["new_version"], "reload_now": words["reload_now"],
        "check_update": words["check_update"], "up_to_date": words["up_to_date"],
        "save_found": html.escape(words["save_found"]), "game_updated": html.escape(words["game_updated"]),
        "banner": f'<div class="preview">{words["preview_banner"]}</div>\n' if preview else "",
        "back_href": f'../index{words["page_suffix"]}.html', "back_label": words["back_label"],
        "name": html.escape(name), "fullscreen_label": words["fullscreen_label"],
        "save": html.escape(save), "safari_note": words["safari_save_note"], "dismiss_label": words["close_label"],
        "pad_button": pad_button, "pad": play_pad(game.get("pad_skills", {}), words) if pad else "",
        # A game with its own direction, confirm and back buttons gets only the skill keys on a touch screen.
        "own_keys": " own-keys" if pad and game.get("own_touch_keys") else "",
        "tools": play_tools(game.get("play_tools", []), words), "keys": play_keys(controls, words),
        "help_label": words["help_button"], "tools_heading": words["tools_heading"], "tools_note": words["tools_note"],
        "tips_heading": words["tips_heading"], "tip_focus": words["tip_focus"], "tip_save": words["tip_save"],
        "tip_install": words["tip_install"], "manifest": f'manifest{words["page_suffix"]}.webmanifest',
        "reload_label": words["reload_button"], "reload_confirm": html.escape(words["reload_confirm"]),
        "report_label": words["report_label"], "report_href": html.escape(report_url(game, version, repo_url)),
        "counter_script": counter_script(code), "count_play": f'play-{game["slug"]}' if code else "",
    })


def play_notes(porting: bool, pad_note: str, web_size: int, words: dict) -> str:
    """The lines under the play button. "pad_note": the string about the keys of the page, or nothing."""
    notes = [words[pad_note]] if pad_note else []
    if porting:
        notes.append(words["preview_play_note"])
    size = words["load_size"].replace("{size}", f"{web_size / 1e6:.0f}") if web_size else ""
    gap = "" if size.endswith("。") or not size else " "
    notes.append(size + gap + words["save_note"])
    return "\n".join(f'<p class="small text-body-secondary mt-1 mb-2">{note}</p>' for note in notes)


def actions(release: dict | None, offered: list[tuple], sizes: dict, preview: bool, has_play: bool,
            notes: str, saved: str, install: str, downloads: int, plays: str, report: str, words: dict) -> str:
    """The box "download or play" of a game page. "offered" holds (order, platform key, file name)."""
    if not (has_play or offered):
        return f'<p class="alert alert-secondary d-inline-block py-2 px-3 mb-0">{words["no_download"]}</p>'
    parts = [f'<h2 class="h6 mb-2">{words["get_heading" if offered else "web_heading"]}</h2>']
    if has_play:
        target = f'play/index{words["page_suffix"]}.html'
        parts.append(f'<a class="btn btn-primary btn-lg" href="{target}"{saved}>&#9654; {words["play"]}</a>\n' + notes)
    if offered:
        parts.append(platform_choice(release, offered, sizes, preview, install, words))
    if offered and downloads >= DOWNLOADS_SHOWN_FROM:
        count = words["downloads"].replace("{count}", str(downloads))
        parts.append(f'<p class="downloads small text-body-secondary mt-2 mb-0">{count}</p>')
    if has_play and plays:
        parts.append(plays)
    parts.append(report)
    return '<div class="get border rounded-3 p-3">\n' + "\n".join(parts) + "\n</div>"


def platform_choice(release: dict | None, offered: list[tuple], sizes: dict, preview: bool, install: str,
                    words: dict) -> str:
    """One panel for each package. site.js shows the chosen one; without JavaScript all are listed."""
    base = "" if preview else f'https://github.com/{release["repo"]}/releases/download/{release["tag"]}'
    tabs, panels = [], []
    for _, key, name in sorted(offered):
        platform = PLATFORMS[key]
        size = f' <small class="opacity-75">{sizes[name] / 1e6:.0f} {words["size_unit"]}</small>' if name in sizes else ""
        text = "&#8595; " + words["download_for"].replace("{platform}", platform) + size
        button = (f'<span class="btn btn-primary disabled">{text}</span>' if preview
                  else f'<a class="btn btn-primary" href="{base}/{name}">{text}</a>')
        tabs.append(f'<button type="button" class="btn btn-sm btn-outline-secondary rounded-pill" '
                    f'data-platform="{key}" aria-pressed="false">{platform}</button>')
        panels.append(f'<div class="platform" data-platform="{key}">\n{button}\n'
                      f'<p class="small text-body-secondary mt-1 mb-2">{words[f"install_{key}"]}</p>\n</div>')
    links = []
    if install:
        links.append(f'<a href="#{html.escape(install)}">{words["install_link"]}</a>')
    if not preview and "SHA256SUMS.txt" in release["assets"]:
        links.append(f'<a href="{base}/SHA256SUMS.txt">{words["checksums"]}</a>')
    if not preview:
        # One repository holds the releases of all games: the search keeps those of this game.
        slug = release["tag"].rsplit("-v", 1)[0]
        links.append(f'<a href="https://github.com/{release["repo"]}/releases?q={slug}&amp;expanded=true">'
                     f'{words["all_versions"]}</a>')
    note = f'<p class="small text-body-secondary mb-1">{words["download_note"]}</p>\n' if preview else ""
    return ('<div class="platform-choice">\n'
            f'<h3 class="h6 mt-3 mb-2">{words["choose_platform"]}</h3>\n{note}'
            f'<div class="platform-tabs d-flex flex-wrap gap-2 mb-2" role="group" '
            f'aria-label="{html.escape(words["choose_platform"])}" data-current="{html.escape(words["your_device"])}" hidden>\n'
            + "\n".join(tabs) + "\n</div>\n"
            f'<p class="ios-note small mb-2" hidden>{words["ios_note"]}</p>\n'
            + "\n".join(panels) + f'\n<p class="small mb-0">{" · ".join(links)}</p>\n</div>')


def packages(assets: list[str]) -> list[tuple]:
    """The install packages among the release files: (order, platform key, file name)."""
    found = []
    for name in assets:
        platform = name.rsplit("-", 1)[-1].split(".")[0]
        if platform in PLATFORMS:
            found.append((list(PLATFORMS).index(platform), platform, name))
    return found


def game_keys(game: dict, config: dict) -> dict[str, list[str]]:
    """The categories of one game by group, in the order of the registry."""
    chosen = game.get("categories") or []
    unknown = [key for key in chosen if key not in config["categories"]]
    if unknown or not chosen:
        stop(f"{game['slug']}: registry field \"categories\" is empty or has unknown keys {unknown}")
    keys: dict[str, list[str]] = {group: [] for group in config["groups"]}
    for key, category in config["categories"].items():
        if key in chosen:
            keys[category["group"]].append(key)
    spoken = game.get("game_languages") or []
    if not spoken or any(code not in config["languages"] for code in spoken):
        stop(f"{game['slug']}: registry field \"game_languages\" is empty or has unknown codes {spoken}")
    keys["language"] = spoken
    keys["status"] = [game["status"]]
    return keys


def category_config(registry: dict) -> dict:
    """Category, group and game language names. Each one needs a name in every site language."""
    config = {"groups": registry["category_groups"], "categories": registry["categories"],
              "languages": registry["languages"]}
    for kind, entries in config.items():
        for key, entry in entries.items():
            missing = [lang for lang in LANGS if not entry.get(lang)]
            if missing:
                stop(f"registry {kind} \"{key}\" has no name for: {', '.join(missing)}")
    for group in ("language", "status"):
        if group not in config["groups"]:
            stop(f"registry category_groups has no \"{group}\" group")
    return config


def label(config: dict, strings: dict, group: str, key: str, lang: str) -> str:
    """The name of one filter value in one site language."""
    if group == "status":
        return strings[lang][f"status_{key}"]
    if group == "platform":
        return strings[lang]["platform_web"] if key == "web" else PLAY_ON[key]
    return config["languages" if group == "language" else "categories"][key][lang]


def check_numbers(games: list[dict]) -> None:
    """Each game has its own number. A number never changes and is never used again."""
    numbers = [str(game.get("number", "")) for game in games]
    wrong = [n for n in numbers if not re.fullmatch(r"P\d{4}", n) or numbers.count(n) > 1]
    if wrong:
        stop(f"registry field \"number\" must be P and four digits, one for each game: {wrong}")


def report_url(game: dict, version: str, repo_url: str) -> str:
    """The address of the problem form with the game number, the game and the version filled in."""
    option = f'{game["number"]} · {game["title"]} / {game["title_en"]}'
    form = ROOT / ".github" / "ISSUE_TEMPLATE" / "problem.yml"
    if json.dumps(option, ensure_ascii=False) not in form.read_text(encoding="utf-8"):
        stop(f"{game['slug']}: add the option \"{option}\" to {form.relative_to(ROOT)}")
    query = urllib.parse.urlencode({"template": "problem.yml", "game": option, "version": version})
    return f"{repo_url}/issues/new?{query}"


def report_link(game: dict, version: str, repo_url: str, words: dict) -> str:
    return (f'<p class="small mt-2 mb-0"><a class="link-secondary" '
            f'href="{html.escape(report_url(game, version, repo_url))}">{words["report_game"]}</a></p>')


def search_text(game: dict, keys: dict, config: dict, strings: dict, documents: list[str]) -> str:
    """Titles and names in every language, so a Chinese title also works on the French page."""
    words = [game["number"], game["slug"]] + [game[FIELDS[lang][0]] for lang in LANGS]
    for group, values in keys.items():
        words += [label(config, strings, group, key, lang) for key in values for lang in LANGS]
    words += [plain(line) for text in documents for line in text.splitlines()
              if line and not line.startswith(("[", "<", "#"))]
    return " ".join(" ".join(words).replace("|", " ").replace("---", " ").split()).lower()


def finder(shown: list[dict], config: dict, strings: dict, lang: str) -> str:
    """The search box and one row of buttons for each group that the shown games use."""
    words = strings[lang]
    rows = []
    for group, names in config["groups"].items():
        if group == "status":
            keys_of_group = list(STATUSES)
        elif group == "language":
            keys_of_group = list(config["languages"])
        elif group == "platform":
            keys_of_group = ["web", *PLAY_ON]
        else:
            keys_of_group = [key for key, c in config["categories"].items() if c["group"] == group]
        buttons = []
        for key in keys_of_group:
            total = sum(key in keys[group] for keys in shown)
            if total:
                buttons.append(f'<button type="button" class="btn btn-sm btn-outline-secondary rounded-pill" '
                               f'data-group="{group}" data-value="{key}" aria-pressed="false">'
                               f'{html.escape(label(config, strings, group, key, lang))}'
                               f'<span class="ms-1 opacity-75">{total}</span></button>')
        if buttons:
            rows.append(f'<fieldset class="filter">\n<legend>{names[lang]}</legend>\n'
                        f'<div class="d-flex flex-wrap gap-2">\n' + "\n".join(buttons) + "\n</div>\n</fieldset>")
    return fill("finder.html", {
        "search_label": words["search_label"], "search_hint": words["search_hint"],
        "filter_label": words["filter_label"],
        "count_text": words["count_text"], "clear_label": words["clear_label"],
        "no_result": words["no_result"], "filters": "\n".join(rows), "sort_label": words["sort_label"],
        "sort_options": "".join(f'<option value="{key}">{words[f"sort_{key}"]}</option>' for key in SORTS),
    })


def check_translation(docs: Path, name: str, lang: str) -> None:
    """Stop if the source of a translated document changed after the translation."""
    target, source = f"{name}.{lang}.md", f"{name}{SOURCES[lang]}.md"
    record = docs / "translations.json"
    noted = json.loads(record.read_text(encoding="utf-8")).get(target, {}) if record.is_file() else {}
    if noted.get("sha256") != hashlib.sha256((docs / source).read_bytes()).hexdigest():
        how = "run translations.py hant" if lang == "zh-Hant" else "update the text, then run translations.py stamp"
        stop(f"{(docs / target).relative_to(ROOT)} does not agree with {source}: {how}")


def write(path: Path, text: str) -> None:
    if str(Path.home()) in text:
        stop(f"{path.name} would contain a local path")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def asset_version() -> str:
    """Part of each asset address. A browser must not use a cached old stylesheet with a new page."""
    files = [TEMPLATES / "style.css", TEMPLATES / "lang.js", TEMPLATES / "site.js", TEMPLATES / "play.js",
             TEMPLATES / "saves.js", TEMPLATES / "update.js",
             TEMPLATES / "vendor" / "bootstrap" / "bootstrap.min.css"]
    return hashlib.sha256(b"".join(f.read_bytes() for f in files)).hexdigest()[:10]


def build_id() -> str:
    """Changes with each release and each change of an asset. Pages compare theirs with version.json."""
    registry = json.loads((ROOT / "games" / "registry.json").read_text(encoding="utf-8"))
    releases = [f'{game["slug"]} {(latest_release(game) or {}).get("version", "")}' for game in registry["games"]]
    return hashlib.sha256("\n".join(releases + [asset_version()]).encode()).hexdigest()[:10]


def without_worker(folder: Path) -> None:
    """Some Godot exports install a worker that serves the old files after an update. Turn it off."""
    page = folder / "index.html"
    text = page.read_text(encoding="utf-8")
    write(page, text.replace('"serviceWorker":"index.service.worker.js"', '"serviceWorker":""'))


SOCIAL_PREVIEW = "social-preview.png"  # made by the skill script social_preview.py
GAME_PREVIEWS = "previews"  # a folder of <slug>.jpg from the same script


def social(address: str, image: str) -> str:
    """The address and picture that a shared link shows. They must be full addresses."""
    if not address:
        return ""
    tags = [f'<meta property="og:url" content="{html.escape(address)}">']
    if image:
        # A cover is upright, so it gets the small card. The pictures under assets/ are wide.
        card = "summary_large_image" if "/assets/" in image else "summary"
        tags += [f'<meta property="og:image" content="{html.escape(image)}">',
                 f'<meta name="twitter:card" content="{card}">']
    return "\n".join(tags)


def full_address(site_url: str, folder: str, name: str) -> str:
    """The address of a page for search engines. A folder address stands for its index.html."""
    if not site_url:
        return name
    return site_url + folder + ("" if name == "index.html" else name)


def alternates(strings: dict, site_url: str, folder: str, base: str, own: str) -> str:
    """The other languages of a page. "own" is the file name of a page that is not an entry page."""
    links = []
    for code in LANGS:
        words = strings[code]
        name = f'{base}{words["page_suffix"]}.html'
        links.append(f'<link rel="alternate" hreflang="{words["html_lang"]}" href="{full_address(site_url, folder, name)}" '
                     f'data-file="{name}" data-notice="{html.escape(words["switch_notice"])}" '
                     f'data-dismiss="{html.escape(words["close_label"])}">')
    links.append(f'<link rel="alternate" hreflang="x-default" href="{full_address(site_url, folder, base + ".html")}">')
    if site_url and own:
        links.append(f'<link rel="canonical" href="{full_address(site_url, folder, own)}">')
    return "\n".join(links)


def page(strings: dict, lang: str, preview: bool, *, entry: bool, root: str, folder: str, base: str, site_url: str,
         repo_url: str, title: str, description: str, page_class: str, content: str, code: str,
         image: str = "") -> str:
    """One page. "base" is the file name without the language: the other languages are its neighbours.

    An entry page has no language in its name. It moves the reader to their language.
    """
    words = strings[lang]
    files = {code: f'{base}{strings[code]["page_suffix"]}.html' for code in LANGS}
    name = f"{base}.html" if entry else files[lang]
    image = image or (f"{site_url}assets/{SOCIAL_PREVIEW}" if site_url else "")
    return fill("page.html", {
        "lang": words["html_lang"], "title": html.escape(title), "description": html.escape(description),
        "social": social(full_address(site_url, folder, name) if site_url else "", image),
        "auto": "true" if entry else "false",
        "alternates": alternates(strings, site_url, folder, base, "" if entry else name),
        "languages": "\n".join(
            f'<li><a class="dropdown-item{" active" if c == lang else ""}" href="{files[c]}" '
            f'data-lang="{strings[c]["html_lang"]}" lang="{strings[c]["html_lang"]}">{strings[c]["lang_name"]}</a></li>'
            for c in LANGS),
        "lang_name": words["lang_name"], "language_label": words["language_label"],
        "root": root, "page_class": page_class, "content": content, "asset_version": asset_version(),
        "build": build_id(), "new_version": words["new_version"], "reload_now": words["reload_now"],
        "check_update": words["check_update"], "up_to_date": words["up_to_date"],
        "banner": f'<div class="preview">{words["preview_banner"]}</div>\n' if preview else "",
        "home_file": f'index{words["page_suffix"]}.html', "site_name": words["site_name"],
        "donate_file": f'donate{words["page_suffix"]}.html', "donate_label": words["donate_label"],
        "footer": words["footer"], "repo_url": html.escape(repo_url),
        "disclaimer_file": f'disclaimer{words["page_suffix"]}.html', "disclaimer_label": words["disclaimer_heading"],
        "repo_label": words["repo_label"], "report_label": words["report_label"],
        "counter_script": counter_script(code),
        "visits": counter(code, "TOTAL", words["count_visits"], "visits"),
        "updates_link": (f'<a class="nav-link" href="{root}updates{words["page_suffix"]}.html" '
                         f'aria-label="{words["updates_button"]}" title="{words["updates_button"]}">'
                         f'{RSS_ICON.format(size=18)}</a>\n') if site_url else "",
        # The feed holds full addresses, so it exists only where the site has one.
        "feed_head": (f'<link rel="alternate" type="application/atom+xml" title="{html.escape(words["feed_title"])}" '
                      f'href="{root}feed{words["page_suffix"]}.xml">\n') if site_url else "",
        "feed_link": (f'<a class="link-secondary" href="{root}feed{words["page_suffix"]}.xml">'
                      f'{words["feed_label"]}</a>') if site_url else "",
        "theme_label": words["theme_label"], "mode_label": words["mode_label"], "color_label": words["color_label"],
        "modes": "\n".join(
            f'<li><button type="button" class="dropdown-item" data-theme-key="mode" data-value="{key}" '
            f'aria-pressed="false">{words[f"mode_{key}"]}</button></li>' for key in MODES),
        "colors": "\n".join(
            f'<button type="button" class="swatch" data-theme-key="color" data-value="{key}" aria-pressed="false" '
            f'title="{words[f"color_{key}"]}" aria-label="{words[f"color_{key}"]}"></button>' for key in COLORS),
    })


def write_page(target: Path, strings: dict, lang: str, preview: bool, **options: str) -> None:
    """Write the page of one language. Simplified Chinese is also written as the entry page."""
    base = options["base"]
    name = f'{base}{strings[lang]["page_suffix"]}.html'
    write(target / name, page(strings, lang, preview, entry=False, **options))
    if lang == "zh":
        write(target / f"{base}.html", page(strings, lang, preview, entry=True, **options))


def sitemap(strings: dict, site_url: str, pages: list[tuple[str, str]], changed: dict[str, str]) -> str:
    """Every language of every page, each with the whole set of alternates. "pages" holds (folder, base).

    The home and updates pages list every release, so they change with the newest one.
    """
    newest = max(changed.values(), default="")
    entries = []
    for folder, base in pages:
        date = changed.get(folder, "") if folder else newest if base in ("index", "updates") else ""
        modified = f"<lastmod>{date}</lastmod>" if date else ""
        addresses = {strings[c]["html_lang"]: full_address(site_url, folder, f'{base}{strings[c]["page_suffix"]}.html')
                     for c in LANGS}
        links = addresses | {"x-default": full_address(site_url, folder, f"{base}.html")}
        alternate = "".join(f'<xhtml:link rel="alternate" hreflang="{code}" href="{html.escape(address)}"/>'
                            for code, address in links.items())
        entries += [f"<url><loc>{html.escape(address)}</loc>{modified}{alternate}</url>"
                    for address in addresses.values()]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(entries) + "\n</urlset>\n")


def donation(channels: list[dict], words: dict, lang: str, out: Path) -> str:
    """The channels of the donation page. Only what the registry names; pictures from donate/."""
    items = []
    for channel in channels:
        name, url, image = channel.get(lang), channel.get("url"), channel.get("image")
        if not all(channel.get(code) for code in LANGS) or not (url or image):
            stop(f"each donate channel needs a name for {', '.join(LANGS)}, and \"url\" or \"image\"")
        parts = [f'<h2 class="h5">{html.escape(name)}</h2>']
        if image:
            source = (ROOT / image).resolve()
            if source.parent != (ROOT / "donate").resolve() or not source.is_file():
                stop(f"donate image must be a file in donate/: {image}")
            (out / "donate").mkdir(exist_ok=True)
            shutil.copyfile(source, out / "donate" / source.name)
            parts.append(f'<img class="img-fluid rounded" src="donate/{html.escape(source.name)}" alt="{html.escape(name)}">')
        if url:
            if not url.startswith("https://"):
                stop(f"donate url must start with https://: {url}")
            parts.append(f'<a class="btn btn-primary" href="{html.escape(url)}" rel="noopener">'
                         f'{html.escape(words["donate_open"])}</a>')
        items.append('<div class="col"><div class="card h-100 shadow-sm border-0"><div class="card-body">'
                     + "\n".join(parts) + "</div></div></div>")
    if not items:
        return f'<p class="alert alert-secondary mt-4 mb-0">{words["donate_none"]}</p>'
    return (f'<h2 class="h4 mb-3">{words["donate_channels_heading"]}</h2>\n'
            '<div class="row row-cols-1 row-cols-md-3 g-3 mb-4">\n' + "\n".join(items) + "\n</div>")


def build(preview: bool) -> None:
    registry = json.loads((ROOT / "games" / "registry.json").read_text(encoding="utf-8"))
    strings = json.loads((TEMPLATES / "strings.json").read_text(encoding="utf-8"))
    config = category_config(registry)
    shown: list[dict] = []
    out = ROOT / "staging" / ("site-preview" if preview else "site")
    out.mkdir(parents=True, exist_ok=True)

    # Only folders of registered games are removed, so .git and other files stay.
    for game in registry["games"]:
        shutil.rmtree(out / game["slug"], ignore_errors=True)
    shutil.rmtree(out / "donate", ignore_errors=True)

    cards: dict[str, list[str]] = {lang: [] for lang in LANGS}
    overview: dict[str, list[dict]] = {lang: [] for lang in LANGS}
    recent: dict[str, list[tuple[str, str]]] = {lang: [] for lang in LANGS}  # (release date, link)
    listed: dict[str, list[dict]] = {lang: [] for lang in LANGS}  # what a game page shows of another game
    updates: dict[str, list[tuple]] = {lang: [] for lang in LANGS}  # entries of the feed
    game_pages: list[tuple] = []
    addresses: dict[str, list[tuple]] = {lang: [] for lang in LANGS}  # (name, address) of each card
    site_url = "" if preview else registry["site"].get("url", "")
    repo_url = f'https://github.com/{registry["site"]["repo"]}'
    code = "" if preview else counter_code(registry)
    counts = download_counts(registry["site"]["repo"])
    pages = [("", "index"), ("", "donate"), ("", "disclaimer")] + ([("", "updates")] if site_url else [])
    pages += [("", "listed")] if registry.get("listed_in") else []
    changed: dict[str, str] = {}  # date of the latest release of each game folder
    check_numbers(registry["games"])
    for game in registry["games"]:
        slug = game["slug"]
        release = latest_release(game)
        # A port without a first release has no version, no package and no progress to show.
        early = not game["releases"]
        if not preview and (game["publish"] not in ("intro", "public") or not (release or early)):
            continue
        if game.get("status") not in STATUSES:
            stop(f"{slug}: registry field \"status\" must be one of {', '.join(STATUSES)}")
        if game["status"] == "done" and not game.get("done_version"):
            stop(f"{slug}: a finished game needs \"done_version\", the version that completed the port")
        if early and (game["status"] != "porting" or game["publish"] == "public"):
            stop(f"{slug}: a game without a release must be \"porting\" and cannot be \"public\"")
        version = "" if early else preview_version(slug) if preview else release["version"]
        docs = ROOT / "games" / slug / ("" if preview else "published")
        snapshot = ROOT / "staging" / slug / version
        target = out / slug

        keys = game_keys(game, config)
        shown.append(keys)
        done, total, required = (0, 0, 0) if early else progress_of(game, version)
        shots, shot_folders = pictures(snapshot / "preview" if preview and not early else docs / "screenshots",
                                       target / "screenshots", game["game_languages"], slug)
        has_play = False
        if early:
            assets = []
        elif preview:
            shutil.copytree(snapshot / "raw" / "web", target / "play" / version)
            without_worker(target / "play" / version)
            has_play = True
            assets = sorted(p.name for p in (snapshot / "assets").iterdir())
        else:
            assets = sorted(release["assets"])
            if game["publish"] == "public":
                name = f"{slug}-{version}-web.zip"
                if name in release["assets"]:
                    unpack(snapshot / "assets" / name, release["assets"][name], target / "play" / version)
                    without_worker(target / "play" / version)
                    has_play = True
        porting = game["status"] == "porting"
        offered = packages(assets) if not porting and (preview or game["publish"] == "public") else []
        if not preview and game["publish"] == "public":
            if not has_play:
                stop(f"{slug}: a public game needs the web zip in its release")
            if porting and packages(assets):
                stop(f"{slug}: the release of a porting game must hold the web version only")
            if not porting and not offered:
                stop(f"{slug}: the release of a finished game needs the install packages")
        systems = {key.split("_")[0] for _, key, _ in offered}  # both Linux packages count as "linux"
        keys["platform"] = (["web"] if has_play else []) + [key for key in PLAY_ON if key in systems]
        web = f"{slug}-{version}-web.zip"
        web_size =(0 if early else (snapshot / "assets" / web).stat().st_size if preview
                    else release.get("sizes", {}).get(web, 0))
        sizes = ({name: (snapshot / "assets" / name).stat().st_size for _, _, name in offered} if preview
                 else {} if early else release.get("sizes", {}))
        downloads = sum(counts.get(r["tag"], 0) for r in game["releases"] if r.get("tag"))
        pages.append((f"{slug}/", "index"))
        if release:
            changed[f"{slug}/"] = release["date"]

        for lang in LANGS:
            words = strings[lang]
            suffix, page_suffix = words["suffix"], words["page_suffix"]
            compared = (docs / "COMPARE.md").is_file()
            if lang in SOURCES:
                for document in ("INTRO",) + (() if early else ("README",)) + (("COMPARE",) if compared else ()):
                    check_translation(docs, document, lang)
            source = docs / f"INTRO{suffix}.md"
            intro_name = source.name
            if not source.is_file():
                stop(f"{slug}: missing {source.relative_to(ROOT)}")
            documents = [blocks(source.read_text(encoding="utf-8"), source)[1]]
            compare_card, compare_entry = "", ""
            if compared:
                against = docs / f"COMPARE{suffix}.md"
                if not against.is_file():
                    stop(f"{slug}: missing {against.relative_to(ROOT)}")
                compare_card, compare_entry, others = comparison(
                    blocks(against.read_text(encoding="utf-8"), against)[1], words, against)
                documents.append(others)
            readme = docs / f"README{suffix}.md"
            if readme.is_file():
                documents.append(blocks(readme.read_text(encoding="utf-8"), readme)[1])
            if game["status"] == "porting" and not early and ("h", 2, words["changelog_section"]) not in documents[-1]:
                stop(f"{slug}: a porting game needs the section \"{words['changelog_section']}\" in README{suffix}.md")
            install = ""
            if ("h", 2, words["install_section"]) in documents[-1]:
                install = anchor(words["install_section"])
            elif offered and not preview:
                stop(f"{slug}: a game with downloads needs the section \"{words['install_section']}\" in README{suffix}.md")
            body, contents, intro = page_body(documents, words, game)
            if not intro:
                stop(f"{slug}: {intro_name} needs the section \"{words['about']}\"")
            manual = blocks(readme.read_text(encoding="utf-8"), readme)[1] if readme.is_file() else []
            latest = latest_changes(manual, version, words, game)
            if game["status"] == "porting" and not early and not latest:
                stop(f"{slug}: README{suffix}.md needs a changelog entry with a list for {version} at the top")
            summary = first_sentence(plain(intro[0][0]))

            title_field, genre_field = FIELDS[lang]
            name = game[title_field]
            # Simplified Chinese too: the names in the game are Chinese.
            searchable = [(docs / f"INTRO{s}.md").read_text(encoding="utf-8") for s in sorted({"", suffix})]
            found = search_text(game, keys, config, strings, searchable)
            spoken = " · ".join(f'<span class="text-nowrap">{html.escape(config["languages"][code][lang])}</span>'
                                for code in game["game_languages"])
            badge = "text-bg-success" if game["status"] == "done" else "text-bg-warning"
            values = {
                "name": html.escape(name),
                "number": html.escape(game["number"]),
                "number_label": words["number_label"],
                "genre": html.escape(game[genre_field]),
                "game_languages": spoken,
                "game_languages_label": words["game_languages_label"],
                "version": html.escape(version),
                "stage": "" if early else stage_badge(game, version, words),
                "version_line": html.escape(words["no_release"] if early
                                            else version if preview else f"{version} · {release['date'][5:]}")
                + (" " + stage_badge(game, version, words) if game["status"] == "done" else ""),
                "card_status": words["status_early" if early else "status_done" if game["status"] == "done"
                                     else "card_dev" if stage(game, version) == "dev" else "card_porting"],
                "badge_class": badge,
                "status_label": words["status_early" if early else "status_done" if game["status"] == "done"
                                      else f"status_porting_{stage(game, version)}"],
                "home_query": f"index{page_suffix}.html?status={game['status']}",
                "intro": "\n".join("<p>" + " ".join(inline(t) for t in lines) + "</p>" for lines in intro),
                "intro_text": html.escape(" ".join(plain(t) for lines in intro for t in lines)),
                "more_label": words["more_label"],
                "less_label": words["less_label"],
                "search_text": html.escape(found),
                "filter_data": " ".join(f'data-{group}="{" ".join(values)}"' for group, values in keys.items()),
                "category_links": tags(keys, config, strings, lang, f"../index{page_suffix}.html"),
                "port_tags": tags({"port": keys.get("port", [])}, config, strings, lang, None),
            }
            card_progress, game_progress = progress_blocks(done, total, 0 if game["status"] == "done" else required,
                                                           words)
            keyboard = ""
            if game.get("needs_keyboard", False):
                keyboard = "pad_note_skills" if game.get("own_touch_keys") else "pad_note"
            save = project_name(target / "play" / version / "index.pck") if has_play else ""
            saved = f' data-save="{html.escape(save)}" data-continue="{words["continue_play"]}"'
            port = set(keys.get("port", []))
            overview[lang].append({"status": game["status"], "content": "content" in port,
                                   "fixes": "fixes" in port, "better": bool(port & {"hd", "qol"}),
                                   "slug": slug, "name": name, "done": done, "total": total, "early": early})
            pictured = "screenshots/" + shot_folders[picture_language(game["game_languages"], lang)]
            gallery = ""
            # A single picture is the cover already.
            if len(shots) > 1:
                figures = "\n".join(
                    f'<li><a href="{pictured}{n}"><img src="{pictured}{n}" {picture_size(target / pictured / n)} '
                    f'alt="{html.escape(name)} {i}" loading="lazy"></a></li>'
                    for i, n in enumerate(shots[1:], 2)
                )
                gallery = f'<ul class="shots" aria-label="{words["screenshots_section"]}">\n{figures}\n</ul>'
            backdrop = f'<img class="backdrop" src="{pictured}{shots[0]}" alt="">\n' if shots else ""
            drawn = (f'<div class="default-cover"><span class="default-cover-name">{html.escape(name)}</span>'
                     f'<span class="default-cover-note">{words["cover_pending"]}</span></div>')
            cover = (f'<img class="cover" src="{pictured}{shots[0]}" alt="{html.escape(name)}">' if shots
                     else f'<div class="ratio cover-ratio cover">{drawn}</div>')
            extras_card, extras_entry = added_content(ROOT / "games" / slug / "published" / "extras.json", words, lang)
            content = fill("game.html", values | {
                "backdrop": backdrop, "cover": cover, "gallery": gallery, "body": body,
                "compare": compare_card, "extras": extras_card,
                "toc": "\n".join(filter(None, (compare_entry, extras_entry, contents))),
                "toc_label": words["toc"], "unofficial": words["unofficial"],
                "language_note": (f'<p class="small text-body-secondary mb-0">{words["language_note"]}</p>'
                                  if words["language_note"] else ""),
                "actions": (f'<p class="early-note mb-0">{words["early_note"]}</p>' + (
                                f'\n<a class="follow btn btn-sm btn-outline-secondary rounded-pill mt-2" '
                                f'href="../updates{page_suffix}.html">{RSS_ICON.format(size=13)} '
                                f'{words["follow_release"]}</a>' if site_url else "")
                            if early else actions(release, offered, sizes, preview, has_play,
                                                  play_notes(porting, keyboard, web_size, words
                                                             | ({"preview_play_note": words["dev_play_note"]}
                                                                if porting and stage(game, version) == "dev" else {})),
                                                  saved, install, downloads,
                                                  counter(code, f"play-{slug}", words["count_plays"],
                                                          "plays small text-body-secondary mt-2 mb-0", "p"),
                                                  "" if early else report_link(game, version, repo_url, words), words)),
                "latest": latest,
                "progress": game_progress,
                "back_href": f"../index{page_suffix}.html", "back_label": words["back_label"],
                "share_label": words["share_label"], "share_done": words["share_done"],
                # Filled after the loop, when every game has its name and cover.
                "more_games": MORE_GAMES,
                "dock": (f'<div class="play-dock border-top shadow d-md-none" hidden>\n'
                         f'<strong class="text-truncate">{html.escape(name)}</strong>\n'
                         f'<a class="btn btn-primary" href="play/index{page_suffix}.html"{saved}>&#9654; {words["play_short"]}</a>\n'
                         f'</div>') if has_play else "",
            })
            listed[lang].append({
                "slug": slug, "kinds": set(keys.get("type", [])) | set(keys.get("theme", [])), "name": name,
                "genre": game[genre_field],
                "cover": (f'<img src="../{slug}/{pictured}{shots[0]}" alt="" loading="lazy">' if shots else drawn),
            })
            image = f"{site_url}{slug}/{pictured}{shots[0]}" if site_url and shots else ""
            if site_url:
                page_url = full_address(site_url, f"{slug}/", f"index{page_suffix}.html")
                platforms = (["Web browser"] if has_play else []) + [PLATFORMS[key] for _, key, _ in sorted(offered)]
                content += game_data({"name": name, "description": summary, "url": page_url, "image": image,
                                      "inLanguage": game["game_languages"], "version": version,
                                      "gamePlatform": platforms})
                for r in game["releases"]:
                    items = [] if r.get("withdrawn") else changelog_items(manual, r["version"], words)
                    # A subscriber learns of a release from the feed only.
                    if not items and r["version"] == version:
                        stop(f"{slug}: the feed needs a changelog list for {version} in README{suffix}.md")
                    if items:
                        updates[lang].append((r["date"], f"{name} {r['version']} · {words['stage_' + stage(game, r['version'])]}",
                                              f"{page_url}?release={r['version']}#latest", items))
            kind = ("play" if offered else "web") if has_play else ""
            title = words[f"game_title_{kind}" if kind else "game_title"].replace("{name}", name)
            about = words["about_early" if early else f"about_{kind}" if kind else "about_info"]
            game_pages.append((lang, slug, target, dict(
                root="../", folder=f"{slug}/", base="index", site_url=site_url, repo_url=repo_url, title=title,
                description=(f"{name}（{game[genre_field]}）。" if lang.startswith("zh") or lang == "ja"
                             else f"{name} ({game[genre_field]}). ")
                + summary + ("" if lang.startswith("zh") or lang == "ja" else " ") + about, page_class="game",
                content=content, code=code,
                image=(f"{site_url}assets/{GAME_PREVIEWS}/{slug}.jpg"
                       if site_url and (TEMPLATES / GAME_PREVIEWS / f"{slug}.jpg").is_file() else image))))
            card_play = ""
            if has_play:
                card_play = (f'<a class="card-play btn btn-sm btn-primary" href="{slug}/play/index{page_suffix}.html"{saved}>'
                             f'&#9654; {words["play_short"]}</a>')
                options = {"name": name, "game": game, "controls": section(manual, words["controls_section"]),
                           "save": save, "repo_url": repo_url, "site_url": site_url, "folder": f"{slug}/play/",
                           "code": code, "version": version}
                write(target / "play" / f"index{page_suffix}.html", play_page(strings, lang, preview, entry=False, **options))
                write(target / "play" / f"manifest{page_suffix}.webmanifest",
                      app_manifest(name, f"index{page_suffix}.html", words["html_lang"]))
                if lang == "zh":
                    write(target / "play" / "index.html", play_page(strings, lang, preview, entry=True, **options))
            if release:
                recent[lang].append((release["date"], f'<span><a href="{slug}/index{page_suffix}.html#latest">'
                                     f'{html.escape(name)} {html.escape(version)} '
                                     f'<span class="text-body-secondary">{release["date"][5:]}</span></a> '
                                     f'{stage_badge(game, version, words)}</span>'))
            # The first row of a wide screen loads at once, the rest when the reader scrolls to it.
            lazy = ' loading="lazy"' if len(cards[lang]) >= 4 else ""
            card_cover = (f'<img src="{slug}/{pictured}{shots[0]}" alt="{html.escape(name)}"{lazy}>'
                          if shots else drawn)
            # A finished port has no progress bar; the download note takes that line.
            if offered and not preview and not card_progress:
                # A card of a four-column page is narrow: short names keep the list on one line. "Linux x64"
                # and "Linux ARM64" are one system to a reader of a card.
                short = {"Windows": "Win", "macOS": "Mac"}
                names = (PLATFORMS[key].split()[0] for _, key, _ in sorted(offered))
                systems = " · ".join(dict.fromkeys(short.get(system, system) for system in names))
                card_progress = (f'<p class="card-progress small text-body-secondary mb-2">&#8595; '
                                 f'<span class="visually-hidden">{words["card_download"]}: </span>{systems}</p>')
            # "done" sorts by progress: a finished port first, a port without a release last.
            sort_done = 101 if game["status"] == "done" else -1 if early else 100 * done / total
            plays = counter(code, f"play-{slug}", " · " + words["count_plays"], "plays") if has_play else ""
            addresses[lang].append((name, f"{slug}/index{page_suffix}.html"))
            cards[lang].append(fill("card.html", values | {
                "href": f"{slug}/index{page_suffix}.html", "cover": card_cover, "progress": card_progress,
                "play": card_play, "plays": plays, "order": str(len(cards[lang])),
                "date": release["date"] if release else "", "done": f"{sort_done:.2f}",
            }))

    for lang, slug, target, options in game_pages:
        options["content"] = options["content"].replace(MORE_GAMES, more_games(slug, listed[lang], strings[lang]))
        write_page(target, strings, lang, preview, **options)

    for lang in LANGS:
        words = strings[lang]
        page_suffix = words["page_suffix"]
        listing =('<ul class="cards row row-cols-1 row-cols-sm-2 row-cols-md-3 row-cols-lg-4 g-3 g-lg-4 list-unstyled">\n'
                   + "".join(cards[lang]) + request_tile(words, repo_url) + "</ul>" if cards[lang]
                   else f'<p class="alert alert-secondary">{words["empty"]}</p>')
        newest = [link for _, link in sorted(recent[lang], key=lambda item: item[0], reverse=True)[:4]]
        # Only lists that show the project now. A submission that waits for an answer is not a listing.
        listings = registry.get("listed_in", [])
        for entry in listings:
            if not all(entry.get("note", {}).get(code) for code in LANGS):
                stop(f'listed_in "{entry["name"]}" needs a "note" for {", ".join(LANGS)}')
        # Each root README shows the same lists as the site.
        for readme in sorted(ROOT.glob("README*.md")):
            text = readme.read_text(encoding="utf-8")
            missing = [entry["name"] for entry in listings if f']({entry["url"]})' not in text]
            if missing:
                stop(f'{readme.name} does not link to: {", ".join(missing)}')
        links = " · ".join(f'<a href="{html.escape(entry["url"])}">{html.escape(entry["name"])}</a>'
                           for entry in listings)
        if links:
            links += f' · <a class="fw-semibold" href="listed{page_suffix}.html">{words["listed_all"]}</a>'
            content = fill("listed.html", {
                "heading": words["listed_heading"], "intro": words["listed_intro"],
                "back_href": f"index{page_suffix}.html", "back_label": words["back_label"],
                "entries": "\n".join(
                    f'<li class="list-group-item listed"><a href="{html.escape(entry["url"])}">{html.escape(entry["name"])}</a>'
                    f'<p class="small text-body-secondary mb-1">{html.escape(entry["note"][lang])}</p></li>'
                    for entry in listings),
            })
            write_page(out, strings, lang, preview, root="", folder="", base="listed", site_url=site_url,
                       repo_url=repo_url, title=f'{words["listed_heading"]} | {words["site_name"]}',
                       description=words["listed_intro"], page_class="listed-page", content=content, code=code)
        active = ""
        if recent[lang]:
            latest_date = max(date for date, _ in recent[lang])
            follow = (f' <a class="follow btn btn-sm btn-outline-secondary rounded-pill text-nowrap ms-1" '
                      f'href="updates{page_suffix}.html">{RSS_ICON.format(size=13)} {words["updates_button"]}</a>'
                      if site_url else "")
            active = (f'<p class="active-note small mt-2 mb-0"><span class="live" aria-hidden="true"></span> '
                      f'{words["active_note"].replace("{date}", latest_date)}{follow}</p>')
        content = fill("home.html", {
            "active": active,
            "listed":(f'<p class="listed small text-center text-body-secondary mt-4 mb-0">{words["listed_label"]} '
                       f'{links}</p>') if links else "",
            "recent":(f'<nav class="recent small" aria-label="{words["recent_heading"]}">'
                       f'<span class="fw-semibold">{words["recent_heading"]}</span>\n' + "\n".join(newest)
                       + "\n</nav>") if newest else "",
            "kicker": words["kicker"], "heading": words["home_heading"],
            "intro": words["home_intro"], "listing": listing,
            "dashboard": dashboard(overview[lang], words),
            "finder": finder(shown, config, strings, lang) if shown else "",
        }) + (game_list(addresses[lang], site_url) if site_url and addresses[lang] else "")
        write_page(out, strings, lang, preview, root="", folder="", base="index", site_url=site_url,
                   repo_url=repo_url, title=words["home_title"], description=words["home_description"], page_class="home",
                   content=content, code=code)
        if site_url:
            feed_file = f"feed{page_suffix}.xml"
            content = fill("updates.html", {
                "heading": words["updates_heading"], "intro": words["updates_intro"],
                "back_href": f"index{page_suffix}.html", "back_label": words["back_label"],
                "address_label": words["feed_address"], "address": html.escape(site_url + feed_file),
                "copy_label": words["feed_copy"], "copied": words["feed_copied"],
                "feed_file": feed_file, "open_label": words["feed_open"],
                "releases": release_list(updates[lang], words),
            })
            write_page(out, strings, lang, preview, root="", folder="", base="updates", site_url=site_url,
                       repo_url=repo_url, title=f'{words["updates_heading"]} | {words["site_name"]}',
                       description=words["updates_intro"], page_class="updates", content=content, code=code)
        content = fill("disclaimer.html", {
            "heading": words["disclaimer_heading"],
            "back_href": f"index{page_suffix}.html", "back_label": words["back_label"],
            "items": "\n".join(f'<h2 class="h5 mt-4">{title}</h2>\n<p>{text}</p>'
                               for title, text in words["disclaimer_items"]),
        })
        write_page(out, strings, lang, preview, root="", folder="", base="disclaimer", site_url=site_url,
                   repo_url=repo_url, title=f'{words["disclaimer_heading"]} | {words["site_name"]}',
                   description=words["disclaimer_items"][0][1], page_class="disclaimer", content=content, code=code)
        channels = registry.get("donate", [])
        ways = donation(channels, words, lang, out)
        question, without_counter, with_counter = words["donate_faq_stats"]
        faq = words["donate_faq"][:-1] + [[question, with_counter if code else without_counter]] + words["donate_faq"][-1:]
        targets = {"issues": f"{repo_url}/issues/new/choose", "repo": repo_url,
                   "share": f"index{page_suffix}.html"}
        content = fill("donate.html", {
            "heading": words["donate_heading"], "intro": words["donate_intro"],
            "back_href": f"index{page_suffix}.html", "back_label": words["back_label"],
            # Without a channel the page starts with the work, and the note follows the other ways to help.
            "channels_first": ways if channels else "", "channels_last": "" if channels else ways,
            "progress_heading": words["donate_progress_heading"], "dashboard": dashboard(overview[lang], words),
            "progress": donate_progress(overview[lang], words, page_suffix),
            "work_heading": words["donate_work_heading"], "work": words["donate_work"],
            "help_heading": words["donate_help_heading"], "help": donate_help(words, targets),
            "faq_heading": words["donate_faq_heading"],
            "faq": "\n".join(f'<details class="faq">\n<summary>{q}</summary>\n<p>{a}</p>\n</details>'
                             for q, a in faq),
            "unofficial": words["donate_unofficial"],
        })
        write_page(out, strings, lang, preview, root="", folder="", base="donate", site_url=site_url,
                   repo_url=repo_url, title=f'{words["donate_heading"]} | {words["site_name"]}', description=words["donate_intro"],
                   page_class="donate", content=content, code=code)

    if site_url:
        write(out / "sitemap.xml", sitemap(strings, site_url, pages, changed))
        write(out / "404.html", not_found(strings, site_url))
        for lang in LANGS:
            name = f'feed{strings[lang]["page_suffix"]}.xml'
            home = full_address(site_url, "", f'index{strings[lang]["page_suffix"]}.html')
            write(out / name, feed(updates[lang], strings[lang], site_url + name, home))
    (out / "assets").mkdir(exist_ok=True)
    write(out / "version.json", json.dumps({"build": build_id()}) + "\n")
    for name in ("style.css", "site.js", "lang.js", "play.js", "saves.js", "update.js", SOCIAL_PREVIEW):
        shutil.copyfile(TEMPLATES / name, out / "assets" / name)
    shutil.copytree(TEMPLATES / GAME_PREVIEWS, out / "assets" / GAME_PREVIEWS, dirs_exist_ok=True)
    shutil.copytree(TEMPLATES / "icons", out / "assets" / "icons", dirs_exist_ok=True)
    shutil.copytree(TEMPLATES / "fonts", out / "assets" / "fonts", dirs_exist_ok=True)
    warn_missing_glyphs()
    bootstrap = TEMPLATES / "vendor" / "bootstrap"
    shutil.copyfile(bootstrap / "bootstrap.min.css", out / "assets" / "bootstrap.min.css")
    shutil.copyfile(bootstrap / "LICENSE", out / "assets" / "bootstrap-LICENSE.txt")
    for name in ("README.md", "README.en.md"):
        shutil.copyfile(TEMPLATES / name, out / name)
    (out / ".nojekyll").write_bytes(b"")
    print(f"written: {out.relative_to(ROOT)} ({len(cards['zh'])} games)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--preview", action="store_true")
    build(parser.parse_args().preview)
