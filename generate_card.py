#!/usr/bin/env python3
"""Renders the reading and listening card as an SVG.

Edit the files in data/ to personalise it. You do not need to change this script.
"""

import html
import json
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"


def load(name):
    path = ROOT / "data" / name
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"Error: {path} is missing.")
    except json.JSONDecodeError as error:
        sys.exit(f"Error: {path} is not valid JSON (line {error.lineno}: {error.msg}).")


def fit(value, limit):
    """Shortens long text with an ellipsis, then escapes it for SVG."""
    text = str(value)
    if len(text) > limit:
        text = text[: limit - 1].rstrip() + "…"
    return html.escape(text)


def build_svg(config, shelf):
    try:
        today = datetime.now(ZoneInfo(config["timezone"])).strftime("%d %b %Y").upper()
    except (KeyError, ValueError):
        sys.exit('Error: set "timezone" in data/config.json, e.g. "Africa/Nairobi". '
                 "On Windows you may also need: pip install tzdata")
    try:
        c = {k: html.escape(v) for k, v in config["theme"].items() if k != "background"}
        bg = [html.escape(v) for v in config["theme"]["background"]]
        labels = config["labels"]
        book, song = shelf["reading"], shelf["listening"]

        header = fit(config["header"], 40)
        title = fit(book["title"], 33)
        author = fit(book["author"], 36)
        status = fit(book["status"], 32)
        rating = fit(book["rating"], 10)
        track = fit(song["track"], 29)
        artist = fit(song["artist"], 36)
        mood = fit(song["mood"], 27)
        thought = fit(shelf["little_thought"], 82)

        stamp = f'{fit(labels["stamp"], 10)}: {today}'
        # Courier: about 6.6px per character plus 1.5px letter spacing
        stamp_width = round(len(html.unescape(stamp)) * 8.1) + 24
        stamp_x = 596 - stamp_width

        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="680" height="340" viewBox="0 0 680 340" fill="none" role="img">
  <title>{header}: reading {title}, listening to {track}</title>
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg[0]}"/>
      <stop offset="50%" stop-color="{bg[1]}"/>
      <stop offset="100%" stop-color="{bg[2]}"/>
    </linearGradient>
    <style>
      text {{ font-family: {FONT}; }}
      .stamp {{ font-family: 'Courier New', Courier, monospace; font-size: 11px; font-weight: bold; letter-spacing: 1.5px; fill: {c['stamp']}; }}
      .header {{ font-size: 15px; font-weight: 700; fill: {c['heading']}; }}
      .label {{ font-size: 11px; font-weight: 600; letter-spacing: 0.8px; fill: {c['label']}; }}
      .main {{ font-size: 14px; font-weight: 600; fill: {c['text']}; }}
      .sub {{ font-size: 12px; fill: {c['muted']}; }}
      .badge {{ font-size: 11px; font-weight: 600; fill: {c['stamp']}; }}
    </style>
  </defs>

  <rect x="10" y="10" width="660" height="320" rx="24" fill="url(#bg)" stroke="{c['accent']}" stroke-opacity="0.35" stroke-width="2"/>
  <rect x="22" y="22" width="636" height="296" rx="16" stroke="{c['lilac']}" stroke-opacity="0.3" stroke-width="1.5" stroke-dasharray="4 4"/>

  <path fill="{c['accent']}" d="M 40 42 Q 40 49 33 49 Q 40 49 40 56 Q 40 49 47 49 Q 40 49 40 42 Z"/>

  <g transform="translate(42, 38)">
    <text x="12" y="16" class="header">✿ {header}</text>
    <rect x="{stamp_x}" y="-2" width="{stamp_width}" height="26" rx="6" fill="#FFFFFF" fill-opacity="0.6" stroke="{c['accent']}" stroke-width="1.2" stroke-dasharray="3 2"/>
    <text x="{stamp_x + stamp_width / 2}" y="15" text-anchor="middle" class="stamp">{stamp}</text>
  </g>

  <g transform="translate(42, 78)">
    <rect width="285" height="175" rx="14" fill="#FFFFFF" fill-opacity="0.85" stroke="{c['accent']}" stroke-opacity="0.4"/>
    <path d="M 24 0 L 24 16 L 31 11 L 38 16 L 38 0 Z" fill="{c['accent']}"/>
    <text x="50" y="18" class="label">{fit(labels['reading'], 26)}</text>
    <text x="24" y="52" class="main">{title}</text>
    <text x="24" y="74" class="sub">by {author}</text>
    <rect x="24" y="98" width="237" height="24" rx="12" fill="{c['accent']}" fill-opacity="0.1" stroke="{c['accent']}" stroke-width="0.8"/>
    <text x="36" y="114" class="badge">📖 {status}</text>
    <text x="24" y="150" font-size="13" fill="{c['accent']}">{rating}</text>
  </g>

  <g transform="translate(353, 78)">
    <rect width="285" height="175" rx="14" fill="#FFFFFF" fill-opacity="0.85" stroke="{c['lilac']}" stroke-opacity="0.3"/>
    <circle cx="28" cy="18" r="5" fill="{c['green']}"/>
    <text x="44" y="22" class="label">{fit(labels['listening'], 26)}</text>
    <text x="24" y="56" class="main">♫ {track}</text>
    <text x="24" y="76" class="sub">{artist}</text>
    <g transform="translate(24, 96)">
      <rect x="0" y="8" width="4" height="14" rx="2" fill="{c['lilac']}"/>
      <rect x="8" y="2" width="4" height="20" rx="2" fill="{c['green']}"/>
      <rect x="16" y="5" width="4" height="17" rx="2" fill="{c['accent']}"/>
      <rect x="24" y="0" width="4" height="22" rx="2" fill="{c['lilac']}"/>
      <rect x="32" y="6" width="4" height="16" rx="2" fill="{c['green']}"/>
      <rect x="40" y="10" width="4" height="12" rx="2" fill="{c['accent']}"/>
      <text x="56" y="16" class="sub" font-style="italic">"{mood}"</text>
    </g>
    <g transform="translate(200, 126)" opacity="0.6" stroke="{c['lilac']}" stroke-width="1.5">
      <circle cx="16" cy="16" r="14"/><circle cx="16" cy="16" r="4" fill="{c['lilac']}"/>
      <circle cx="52" cy="16" r="14"/><circle cx="52" cy="16" r="4" fill="{c['lilac']}"/>
    </g>
  </g>

  <g transform="translate(42, 266)">
    <rect width="596" height="38" rx="10" fill="{c['note']}" fill-opacity="0.75"/>
    <circle cx="20" cy="19" r="3.5" fill="{c['green']}"/>
    <text x="34" y="23" font-size="12" font-weight="500" fill="{c['note_text']}">{thought}</text>
  </g>
</svg>
"""
    except (KeyError, IndexError, TypeError, AttributeError) as error:
        sys.exit(f"Error: a setting in data/ is missing or has the wrong shape: {error!r}")


def main():
    svg = build_svg(load("config.json"), load("shelf.json"))
    output = ROOT / "assets" / "card.svg"
    output.parent.mkdir(exist_ok=True)
    output.write_text(svg, encoding="utf-8")
    print(f"Card saved to {output}")


if __name__ == "__main__":
    main()
