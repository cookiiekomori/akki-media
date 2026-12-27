"""Render Akki Media counters without an external badge renderer."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import time
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "badges"
INVITE = "https://discord.com/api/v10/invites/ZSUpv25GRz?with_counts=true"
# Discord mark, Simple Icons (https://github.com/simple-icons/simple-icons).
DISCORD = "M20.317 4.3698a19.7913 19.7913 0 00-4.8851-1.5152.0741.0741 0 00-.0785.0371c-.211.3753-.4447.8648-.6083 1.2495-1.8447-.2762-3.68-.2762-5.4868 0-.1636-.3933-.4058-.8742-.6177-1.2495a.077.077 0 00-.0785-.037 19.7363 19.7363 0 00-4.8852 1.515.0699.0699 0 00-.0321.0277C.5334 9.0458-.319 13.5799.0992 18.0578a.0824.0824 0 00.0312.0561c2.0528 1.5076 4.0413 2.4228 5.9929 3.0294a.0777.0777 0 00.0842-.0276c.4616-.6304.8731-1.2952 1.226-1.9942a.076.076 0 00-.0416-.1057c-.6528-.2476-1.2743-.5495-1.8722-.8923a.077.077 0 01-.0076-.1277c.1258-.0943.2517-.1923.3718-.2914a.0743.0743 0 01.0776-.0105c3.9278 1.7933 8.18 1.7933 12.0614 0a.0739.0739 0 01.0785.0095c.1202.099.246.1981.3728.2924a.077.077 0 01-.0066.1276 12.2986 12.2986 0 01-1.873.8914.0766.0766 0 00-.0407.1067c.3604.698.7719 1.3628 1.225 1.9932a.076.076 0 00.0842.0286c1.961-.6067 3.9495-1.5219 6.0023-3.0294a.077.077 0 00.0313-.0552c.5004-5.177-.8382-9.6739-3.5485-13.6604a.061.061 0 00-.0312-.0286zM8.02 15.3312c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9555-2.4189 2.157-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.9555 2.4189-2.1569 2.4189zm7.9748 0c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9555-2.4189 2.1569-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.946 2.4189-2.1568 2.4189Z"

def count(value):
    if type(value) is not int or not 0 <= value <= 100_000_000:
        raise ValueError("Invalid count")
    return value

def render(label, value, label_width):
    value = str(count(value))
    number_width = max(31, 16 + 7 * len(value))
    width = label_width + number_width
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="28" role="img" aria-label="{escape(label)}: {value}">
  <title>{escape(label)}: {value}</title>
  <rect width="{label_width}" height="28" fill="#25232A"/>
  <rect x="{label_width}" width="{number_width}" height="28" fill="#7C2437"/>
  <path fill="#fff" transform="translate(9 7) scale(.583333)" d="{DISCORD}"/>
  <g fill="#fff" text-anchor="middle" font-family="Verdana, DejaVu Sans, sans-serif" font-size="10" font-weight="700" letter-spacing=".8">
    <text x="{(label_width + 26) / 2:g}" y="17.5">{escape(label)}</text>
    <text x="{label_width + number_width / 2:g}" y="17.5">{value}</text>
  </g>
</svg>
'''

def write(name, label, value, width):
    p = OUT / name
    body = render(label, value, width)
    if not p.exists() or p.read_text(encoding="utf-8") != body:
        p.write_text(body, encoding="utf-8", newline="\n")
    print(f"{label}: {value}")

def fetch_members():
    req = Request(INVITE, headers={"Accept": "application/json", "User-Agent": "AkkiMedia/1.0 (+https://github.com/cookiiekomori/akki-media)"})
    for attempt in range(3):
        try:
            with urlopen(req, timeout=15) as response:
                return count(json.load(response)["approximate_member_count"])
        except (OSError, ValueError, KeyError) as error:
            if attempt == 2:
                raise RuntimeError("Discord invite count unavailable") from error
            time.sleep(2 * (attempt + 1))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--members", type=int, help="Use a separately verified member count for local generation")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    try:
        servers = count(json.loads((ROOT / "servers.json").read_text(encoding="utf-8"))["servers"])
        write("akki-servers.svg", "AKKI SERVERS", servers, 124)
    except (OSError, ValueError, KeyError):
        if not (OUT / "akki-servers.svg").exists():
            raise
        print("::warning::Akki count unavailable; preserving last valid badge")
    try:
        members = count(args.members) if args.members is not None else fetch_members()
        write("atrium-members.svg", "ATRIUM MEMBERS", members, 141)
    except (RuntimeError, ValueError):
        if not (OUT / "atrium-members.svg").exists():
            raise
        print("::warning::Discord count unavailable; preserving last valid badge")

if __name__ == "__main__":
    main()
