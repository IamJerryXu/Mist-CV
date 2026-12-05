#!/usr/bin/env python3
"""Rebuild English README cards with Python 3 (no extra packages required)."""
from pathlib import Path
from html import escape
import json
ROOT = Path(__file__).resolve().parent
WIDTHS = {' ': 0.28, '!': 0.28, '"': 0.36, '#': 0.56, '$': 0.56, '%': 0.89, '&': 0.67, "'": 0.19, '(': 0.33, ')': 0.33, '*': 0.39, '+': 0.58, ',': 0.28, '-': 0.33, '.': 0.28, '/': 0.28, '0': 0.56, '1': 0.56, '2': 0.56, '3': 0.56, '4': 0.56, '5': 0.56, '6': 0.56, '7': 0.56, '8': 0.56, '9': 0.56, ':': 0.28, ';': 0.28, '<': 0.58, '=': 0.58, '>': 0.58, '?': 0.56, '@': 1.02, 'A': 0.67, 'B': 0.67, 'C': 0.72, 'D': 0.72, 'E': 0.67, 'F': 0.61, 'G': 0.78, 'H': 0.72, 'I': 0.28, 'J': 0.5, 'K': 0.67, 'L': 0.56, 'M': 0.83, 'N': 0.72, 'O': 0.78, 'P': 0.67, 'Q': 0.78, 'R': 0.72, 'S': 0.67, 'T': 0.61, 'U': 0.72, 'V': 0.67, 'W': 0.94, 'X': 0.67, 'Y': 0.67, 'Z': 0.61, '[': 0.28, '\\': 0.28, ']': 0.28, '^': 0.47, '_': 0.56, '`': 0.33, 'a': 0.56, 'b': 0.56, 'c': 0.5, 'd': 0.56, 'e': 0.56, 'f': 0.28, 'g': 0.56, 'h': 0.56, 'i': 0.22, 'j': 0.22, 'k': 0.5, 'l': 0.22, 'm': 0.83, 'n': 0.56, 'o': 0.56, 'p': 0.56, 'q': 0.56, 'r': 0.33, 's': 0.5, 't': 0.28, 'u': 0.56, 'v': 0.5, 'w': 0.72, 'x': 0.5, 'y': 0.5, 'z': 0.5, '{': 0.33, '|': 0.26, '}': 0.33, '~': 0.58}

def line_width(text, size):
    return sum(WIDTHS.get(c, 1 if c == "雪" else .54) for c in text) * size

def wrap(text, width, size):
    lines, line = [], ""
    for word in text.split():
        candidate = (line + " " + word).strip()
        if line and line_width(candidate, size) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines

def icon(key):
    paths = {
        'intro': '<path d="M-13-9h23a5 5 0 0 1 5 5V6a5 5 0 0 1-5 5H-2l-8 6V11h-3a5 5 0 0 1-5-5V-4a5 5 0 0 1 5-5Z"/><path d="M-7 1h.1M5 1h.1M-6 5q5 5 10 0"/>',
        'background': '<path d="M0-16V16M-14-8l28 16M-14 8l28-16M-4-12l4 4 4-4M-4 12l4-4 4 4M-12-2l5-1-1-5M12 2l-5 1 1 5M-12 2l5 1-1 5M12-2l-5-1 1-5"/>',
        'usage': '<path d="M-10-15H5l9 9v20H-10Z"/><path d="M5-15v9h9M-4 0h12M-4 6h12M-4 12h7"/>',
        'portrait': '<path d="M-14-6v-7h7M7-13h7v7M14 7v7H7M-7 14h-7V7"/><circle cx="0" cy="-3" r="4"/><path d="M-7 9q0-7 7-7t7 7M18-17v8M14-13h8"/>',
        'license': '<path d="M-2-7l4-4a7 7 0 0 1 10 10L7 4M2 7l-4 4A7 7 0 0 1-12 1l5-5M-5 5 5-5"/>',
    }
    return '<g transform="translate(27 29)" fill="none" stroke="#487fb3" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'+paths[key]+'</g>'

def make_card(key, paragraphs, mobile=False):
    width, size, pad, leading = (440, 20, 68, 31) if mobile else (900, 19, 78, 30)
    text_width = width - pad - 32
    lines = [wrap(p, text_width / 1.06, size) for p in paragraphs]
    # Prefer a short complete phrase over a single-word final line.
    for paragraph in lines:
        if len(paragraph)>1 and len(paragraph[-1].split())<3:
            words=paragraph[-2].split()
            while len(paragraph[-1].split())<4 and len(words)>3:
                paragraph[-1]=words.pop()+' '+paragraph[-1]
            paragraph[-2]=' '.join(words)
    content_height = sum(len(p) * leading for p in lines) + 16 * (len(lines) - 1)
    height = max(110, content_height + 59)
    text=[]
    baseline=54
    for paragraph in lines:
        for line in paragraph:
            text.append(f'<tspan x="{pad}" y="{baseline}">{escape(line)}</tspan>')
            baseline+=leading
        baseline+=16
    title=escape(" ".join(paragraphs))
    # A curved inset makes space for an icon, rather than attaching a straight rail.
    shape=f'M78 16 H{width-26} Q{width-8} 16 {width-8} 34 V{height-30} Q{width-8} {height-12} {width-26} {height-12} H28 Q10 {height-12} 10 {height-30} V78 Q10 64 24 61 C48 56 60 41 60 29 Q60 16 78 16Z'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
<title id="title">{title}</title>
<defs>
  <linearGradient id="paper" x1="0" y1="0" x2="0.8" y2="1">
    <stop stop-color="#f2f8ff"/><stop offset="1" stop-color="#eaf3fc"/>
  </linearGradient>
</defs>
<path d="{shape}" transform="translate(0 3)" fill="#aac5dd" opacity=".15"/>
<path d="{shape}" fill="url(#paper)" stroke="#d9e8f6" stroke-width="1"/>
<path d="M60 21C60 43 47 56 24 61Q10 64 10 78" fill="none" stroke="#6b9cc6" stroke-width="2.8" stroke-linecap="round"/>
{icon(key)}
<text font-family="Trebuchet MS, Arial, Helvetica, sans-serif" font-size="{size}" font-weight="400" fill="#2c455c">{''.join(text)}</text>
</svg>
'''
    filename=f"{key}{'-mobile' if mobile else ''}.svg"
    (ROOT/filename).write_text(svg)
    for paragraph in lines:
        assert all(line_width(line,size)<=text_width for line in paragraph)
    return filename,height

if __name__ == "__main__":
    content = json.loads((ROOT / "content.json").read_text())
    for key, paragraphs in content.items():
        for mobile in (False, True):
            name, height = make_card(key, paragraphs, mobile)
            print(f"{name}: {height}px")
