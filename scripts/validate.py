"""Check local references and SVG integrity. Use --links for external checks."""
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import sys
import re
import xml.etree.ElementTree as ET


def validate():
    for path in Path("assets").rglob("*.svg"):
        root = ET.parse(path).getroot()
        assert root.tag.endswith("}svg") and root.get("viewBox"), path
        ids = {el.get("id") for el in root.iter() if el.get("id")}
        for el in root.iter():
            assert el.tag.split("}")[-1] not in ("script", "foreignObject"), path
            for k, v in el.attrib.items():
                assert not k.lower().startswith("on"), path
                if k.endswith("href"):
                    assert v.startswith("#") and v[1:] in ids, path
                for target in re.findall(r"url\(#([^)]+)\)", v):
                    assert target in ids, path
    md = Path("README.md").read_text()
    assert md.count("<details>") == md.count("</details>")
    ids = {"top"} | {x.lower().replace(" ", "-") for x in re.findall(r"^## (.+)$",md,re.M)}
    urls = set()
    for dest in re.findall(r'(?:href="|src="|srcset="|\]\()([^")\s]+)', md):
        if dest.startswith("#"):
            assert dest[1:] in ids, dest
        elif dest.startswith("https://"):
            urls.add(dest)
        elif not dest.startswith("mailto:"):
            assert Path(dest).is_file(), dest
    return urls


def check_links(urls):
    broken = []
    for url in sorted(urls):
        parsed = urlsplit(url)
        if parsed.hostname not in {"github.com","www.linkedin.com","yousufmiddya.vercel.app"}:
            raise ValueError("Unexpected external host")
        try:
            with urlopen(Request(url, headers={"User-Agent":"Mozilla/5.0 (compatible; profile-link-check)"}),timeout=10) as res:
                if url.endswith(".pdf") and res.read(4) != b"%PDF":
                    broken.append(url)
        except HTTPError as e:
            if e.code in (404,410):
                broken.append(url)
            else:
                print(f"::warning::HTTP {e.code} for {url}")
        except (URLError, TimeoutError):
            print(f"::warning::Could not verify {url}")
    if broken:
        raise ValueError("Check these links: " + ", ".join(broken))


if __name__ == "__main__":
    urls = validate()
    if "--links" in sys.argv:
        check_links(urls)
    print(f"Checked local references and SVGs. {len(urls)} unique HTTPS destinations.")

