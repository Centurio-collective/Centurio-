#!/usr/bin/env python3
"""One capacity palette, every page that shows the capacities (PROMPT_126).

The site is static HTML with no build step, so the canonical palette lives in
partials/capacity-palette.css and this script writes it, markers included, as
the first thing inside the first <style> element of each page below. The same
block sits at the top of the member portal's app/globals.css; keep the two
identical.

Safe to run any number of times. Run from the repo root after any change to
the partial:  python3 tools/sync-palette.py
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['index', '1on1', 'masterclass', 'progressive-capacity', 'score']
START = '/* centurio-palette:start */'
END = '/* centurio-palette:end */'


def main():
    with open(os.path.join(ROOT, 'partials', 'capacity-palette.css'), encoding='utf-8') as f:
        block = f.read().strip('\n')
    if not (block.startswith(START) and block.endswith(END)):
        sys.exit('partial must start and end with the palette markers')
    for page in PAGES:
        path = os.path.join(ROOT, page + '.html')
        with open(path, encoding='utf-8') as f:
            html = f.read()
        if START in html:
            html = re.sub(re.escape(START) + r'[\s\S]*?' + re.escape(END), lambda m: block, html, count=1)
        else:
            m = re.search(r'<style>\n?', html)
            if not m:
                sys.exit(page + ': no <style> element')
            html = html[:m.end()] + block + '\n' + html[m.end():]
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        print('palette written:', page)


if __name__ == '__main__':
    main()
