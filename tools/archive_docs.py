#!/usr/bin/env python3
"""Freeze the current documentation as an old version of the website.

    python3 tools/archive_docs.py v5 "Version 5 (docs up to December 2026)"

This builds the site from docs/ as it is right now (saved but uncommitted
changes included) and puts the finished pages in docs/archive/v5/, so they
appear at https://mothbox.org/archive/v5/. The copy is plain HTML: later changes
to the docs, the theme or the plugins cannot change it.

What is different in the frozen copy:
  * every page has a banner with a link to the current docs
  * search engines are asked not to list it
  * there are no "Edit this page" links
  * links to mothbox.org pages point to the frozen pages

Pictures are NOT copied. The frozen pages use the ones in docs/assets/images,
so never delete or rename pictures there, only add new ones.

After running it, add a link in docs/docs/versions/index.md.
Needs what a normal local build needs: `cd docs && bundle install`.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

DOCS = Path(__file__).resolve().parent.parent / "docs"
# Things at the top of docs/ that no page needs: big source files, files only the
# live site has, and unused copies of theme files.
SKIP = {"archive", "graphic_design", "Quick Reference Guide", "CNAME", "_site",
        ".jekyll-cache", ".DS_Store", "andy_github_info.md", "sorted_pages.html",
        "icons", "js", "lunr", "vendor", "mermaid_config.js", "favicon.html", "fix_linenos.html",
        "footer_custom.html", "head.html", "head_custom.html", "header_custom.html",
        "nav_footer_custom.html", "search_placeholder_custom.html", "title.html",
        "toc_heading_custom.html"}
SITE_URL = re.compile(
    r"^https?://(?:www\.)?(?:mothbox\.org|digital-naturalism-laboratories\.github\.io/Mothbox)(?=/|#|\?|$)", re.I)
ATTR = re.compile(r'(\b(?:href|src)=)"([^"]*)"')
PICTURE = re.compile(r"\.(png|jpe?g|gif|svg|webp|ico|mp4|webm|pdf)$", re.I)

BANNER = """<div class="old-docs-banner" style="border:2px solid #b35c00;border-radius:6px;background:#fff4e0;color:#3a2200;padding:.75rem 1rem;margin-bottom:1.5rem">
  <strong>These are old docs: {label}.</strong> They are kept for people who still use that version, and they no longer change.
  <a href="https://mothbox.org/">Go to the current docs</a>
</div>
"""
NOINDEX = '<meta name="robots" content="noindex">\n'


def build(name, label, out):
    """Build a changed copy of docs/ into out/."""
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "docs"
        shutil.copytree(DOCS, src, ignore=lambda folder, names:
                        [n for n in names if n in SKIP] if Path(folder) == DOCS else [])
        (src / "_includes" / "edit_link_top.html").write_text(BANNER.format(label=label), encoding="utf-8")
        (src / "_includes" / "head_custom.html").write_text(NOINDEX, encoding="utf-8")
        # The vendor list changes every day, so the frozen page links to the live one.
        vendors = src / "docs" / "get_a_mothbox" / "index.md"
        text = vendors.read_text(encoding="utf-8")
        text, n = re.subn(r"\{% if site\.data\.vendors.*\{% endif %\}",
                          'The up-to-date list is on <a href="https://mothbox.org/docs/get_a_mothbox/#current">the current docs</a>.',
                          text, flags=re.S)
        if n != 1:
            sys.exit("Could not find the vendor list block in get_a_mothbox/index.md")
        vendors.write_text(text, encoding="utf-8")
        extra = src / "_archive.yml"
        extra.write_text(f'title: "Mothbox {label.split(" (")[0]}"\ngh_edit_link: false\n', encoding="utf-8")
        run = subprocess.run(["bundle", "exec", "jekyll", "build", "-q", "--source", str(src), "--destination", str(out),
                        "--config", f"{src / '_config.yml'},{extra}", "--baseurl", f"/archive/{name}"],
                       cwd=DOCS, capture_output=True, text=True)
        if run.returncode:
            sys.exit(run.stdout + run.stderr + "\nThe build failed, so nothing was archived.")


def fix_links(out, base):
    """Point links at frozen pages and pictures at the live site. Returns problems."""
    def page_exists(path):
        p = out / unquote(path).strip("/")
        return (p / "index.html").is_file() or p.with_name(p.name + ".html").is_file() or p.is_file()

    counts, missing = Counter(), Counter()

    def fix(match):
        attr, url = match.groups()
        if "#current" in url:
            return f'{attr}"{url.replace("#current", "")}"'
        path = SITE_URL.sub("", url)
        absolute = path != url
        if path.startswith(base + "/") or path == base:
            path = path[len(base):] or "/"
        elif not absolute and not (path.startswith("/") and not path.startswith("//")):
            return match.group(0)
        file_part = re.split(r"[?#]", path)[0] or "/"
        if PICTURE.search(file_part):
            counts["pictures"] += 1
            if not (DOCS / unquote(file_part).lstrip("/")).is_file():
                missing[file_part] += 1
            return f'{attr}"{path}"'
        # Links to the front page from the banner and header go to the live site.
        if absolute and file_part == "/":
            return match.group(0)
        if page_exists(file_part):
            counts["links inside"] += 1
            return f'{attr}"{base}{path}"'
        missing[file_part] += 1
        return match.group(0)

    for page in out.rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        page.write_text(ATTR.sub(fix, html), encoding="utf-8")
    return counts, missing


def main():
    ap = argparse.ArgumentParser(description="Freeze the current docs as an old version.")
    ap.add_argument("name", help="folder name, for example v5")
    ap.add_argument("label", help='what readers see, for example "Version 5 (docs up to December 2026)"')
    args = ap.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9._-]+", args.name):
        sys.exit("The name can only have letters, numbers, dots, dashes and underscores.")
    target = DOCS / "archive" / args.name
    if target.exists():
        sys.exit(f"{target} exists already. An archive should not change: remove it yourself if you want to make it again.")

    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "site"
        build(args.name, args.label, out)
        counts, missing = fix_links(out, f"/archive/{args.name}")
        # Keep pages, styles, scripts and the search index. Leave out pictures.
        for f in list(out.rglob("*")):
            if f.is_file() and (PICTURE.search(f.name) or f.suffix not in {".html", ".css", ".js", ".json"}):
                f.unlink()
        for d in sorted((d for d in out.rglob("*") if d.is_dir()), reverse=True):
            if not any(d.iterdir()):
                d.rmdir()
        shutil.copytree(out, target)

    files = [f for f in target.rglob("*") if f.is_file()]
    print(f"{target}: {len(files)} files, {sum(f.stat().st_size for f in files) / 1e6:.1f} MB")
    print(", ".join(f"{n} {what}" for what, n in counts.items()))
    if missing:
        print("These links or pictures do not exist (they were broken in the docs too):")
        for path, n in missing.most_common():
            print(f"  {n}x {path}")


if __name__ == "__main__":
    main()
