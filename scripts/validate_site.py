from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parent.parent


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.hrefs: list[str] = []
        self.ids: set[str] = set()
        self.h1_count = 0
        self.main_count = 0
        self.title_count = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "a" and values.get("href"):
            self.hrefs.append(values["href"])
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "main":
            self.main_count += 1
        elif tag == "title":
            self.title_count += 1


def target_for(page: Path, href: str) -> tuple[Path | None, str]:
    parsed = urlsplit(href)
    if parsed.scheme or href.startswith("//"):
        return None, ""
    target_path = unquote(parsed.path)
    if not target_path:
        return page, parsed.fragment
    target = (page.parent / target_path).resolve()
    if target.is_dir():
        target = target / "index.html"
    return target, parsed.fragment


def main() -> int:
    pages: dict[Path, PageParser] = {}
    errors: list[str] = []
    for page in sorted(ROOT.rglob("*.html")):
        parser = PageParser()
        source = page.read_text(encoding="utf-8")
        parser.feed(source)
        pages[page.resolve()] = parser
        relative = page.relative_to(ROOT)
        if page.parent == ROOT:
            if parser.title_count != 1:
                errors.append(f"{relative}: title={parser.title_count}")
            if parser.h1_count != 1:
                errors.append(f"{relative}: h1={parser.h1_count}")
            if parser.main_count != 1:
                errors.append(f"{relative}: main={parser.main_count}")
        if "mailto:" in source.lower():
            errors.append(f"{relative}: mailto remains")
        if "motivation.html" in source:
            errors.append(f"{relative}: removed motivation page is referenced")

    for page, parser in pages.items():
        relative = page.relative_to(ROOT)
        for href in parser.hrefs:
            target, fragment = target_for(page, href)
            if target is None:
                continue
            if not target.exists():
                errors.append(f"{relative}: missing target {href}")
                continue
            if fragment and target.suffix.lower() == ".html":
                target_parser = pages.get(target.resolve())
                if target_parser and fragment not in target_parser.ids:
                    errors.append(f"{relative}: missing fragment {href}")

    if errors:
        print("FAILED")
        for error in errors:
            print(error)
        return 1
    print(f"OK: {len(pages)} HTML pages, all local links and fragments resolved, no mailto links")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
