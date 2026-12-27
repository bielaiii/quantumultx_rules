"""Build a native Quantumult X remote rewrite from public snippets."""
import re
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SOURCE = re.compile(r"(https://[^,\s]+),\s*tag=([^,]+),\s*enabled=(true|false)")
RULE = re.compile(r"\S+\s+(?:url|.+?\s+url-and-header)\s+\S+.*", re.I)
FILTER = re.compile(r"(?:host|domain|ip6?-cidr|user-agent)(?:-[a-z]+)?\s*,", re.I)


def fetch(url):
    req = Request(url, headers={"User-Agent": "Quantumult%20X/1.5.2 (iPhone; iOS 18.0; Scale/3.00)"})
    with urlopen(req, timeout=30) as response:
        if not response.url.startswith("https://") or response.headers.get_content_type() == "text/html":
            raise ValueError("Unexpected response from rewrite source")
        data = response.read(4_000_001)
    if len(data) > 4_000_000:
        raise ValueError("Rewrite source exceeds 4 MB")
    return data.decode("utf-8-sig")


def lines(text):
    for raw in text.splitlines():
        line = raw.strip()
        if line and not line.startswith(("#", ";", "//")):
            yield line


def build(config, download=fetch):
    sources = []
    custom = []
    for line in lines(config):
        match = SOURCE.fullmatch(line)
        if not match:
            custom.append(line)
            continue
        url, tag, enabled = match.groups()
        parts = urlsplit(url)
        if not parts.hostname or parts.username is not None or parts.query:
            raise ValueError(f"{tag}: public URLs without credentials or query strings only")
        if enabled == "true":
            if parts.fragment or parts.path.lower().endswith((".sgmodule", ".plugin", ".js")):
                raise ValueError(f"{tag}: use a native Quantumult X rewrite without parser options")
            sources.append((tag, url))

    hosts = {}
    seen = set()
    output = ["# Generated from rewrite.conf. Edit rewrite.conf, not this file."]
    for tag, url in [("自定义", None), *sources]:
        entries = lines(download(url)) if url else custom
        output.extend(["", f"# {tag}" + (f" — {url}" if url else "")])
        count = 0
        for line in entries:
            if re.match(r"hostname\s*=", line, re.I):
                for value in line.partition("=")[2].split(","):
                    host = value.strip().lower()
                    if not re.fullmatch(r"[a-z0-9.*?:_-]+", host) or "." not in host:
                        raise ValueError(f"{tag}: invalid hostname")
                    hosts[host] = None
            elif RULE.fullmatch(line):
                count += 1
                if line not in seen:
                    output.append(line)
                    seen.add(line)
            elif url and (FILTER.match(line) or re.fullmatch(r"\S+\s+-\s+reject(?:-\w+)?", line)):
                # Mixed upstream files also carry filters and non-QX directives.
                continue
            else:
                raise ValueError(f"{tag}: unexpected syntax, expected a Quantumult X rewrite")
        if url and not count:
            raise ValueError(f"{tag}: no rewrite rules")
    if not seen:
        raise ValueError("No active rewrite rules")
    if hosts:
        output.extend(["", "hostname = " + ", ".join(hosts)])
    print(f"{len(sources)} sources, {len(seen)} unique rules, {len(hosts)} hostnames")
    return "\n".join(output) + "\n"


if __name__ == "__main__":
    result = build((ROOT / "rewrite.conf").read_text(encoding="utf-8-sig"))
    (ROOT / "rewrite.snippet").write_text(result, encoding="utf-8")
