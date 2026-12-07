"""Build header-only overrides from the current production snapshot.
Usage: python3 deployment/header_buttons.py BASELINE_DIRECTORY OUTPUT_DIRECTORY
BASELINE_DIRECTORY must contain current index.html and style.css.
Deploy only these two outputs, retaining the existing file/function manifest.
"""
from pathlib import Path
import re
import sys

def build(source, output):
    html = (source / 'index.html').read_text()
    css = (source / 'style.css').read_text()
    before = re.search(r'<header>.*?</header>', html, re.S).group()
    header, removed = re.subn(r'<a\b[^>]*>\s*Take the 8-Question Quiz(?:\s*→)?\s*</a>', '', before, flags=re.I)
    assert removed == 2, f'Expected two header quiz links, found {removed}'
    header, changed = re.subn(r'<a href="/login/">(Log in)</a>', r'<a href="/login/" class="btn">\1</a>', header)
    assert changed == 1
    result = html.replace(before, header, 1)
    assert result.split('</header>', 1)[1] == html.split('</header>', 1)[1]
    assert result.split('<header>', 1)[0] == html.split('<header>', 1)[0]
    assert re.findall(r'href="([^"]+)"', header) == [x for x in re.findall(r'href="([^"]+)"', before) if x != '/quizzes/']
    # Keep all navigation accessible when the desktop links no longer fit.
    css += '''\n/* Header navigation: tablet/mobile menu and existing blue login CTA. */
@media(max-width:1200px){
 header nav{display:none}
 header .mobile-toggle{display:block}
 header nav.open{position:absolute;top:120px;left:0;right:0;background:#11151e;padding:24px;display:grid;gap:14px;max-height:calc(100dvh - 120px);overflow-y:auto}
 header nav.open a:not(.btn){display:block}
 header nav.open .btn{display:inline-flex}
}
@media(max-width:600px){header nav.open{top:100px;max-height:calc(100dvh - 100px)}}
'''
    output.mkdir(parents=True, exist_ok=True)
    (output / 'index.html').write_text(result)
    (output / 'style.css').write_text(css)
    print('Built two header overrides; all non-header HTML and navigation destinations preserved.')

if __name__ == '__main__':
    build(Path(sys.argv[1]), Path(sys.argv[2]))
