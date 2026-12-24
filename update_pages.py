#!/usr/bin/env python3
"""
update_pages.py - three small site updates, applied in place to the pages that need them.

  1. Footer: adds "Terms of Service" under "Privacy Policy" (Techtube pages).
  2. Privacy policy: new business address (Thika Road, TRM Drive, Nairobi, Kenya. 00618.).
  3. Company profile: Hotel Buneei is now described as content creation (no social media management).

    python3 update_pages.py --dry-run public/*.html      # preview
    python3 update_pages.py public/*.html                # apply

Safe to run twice. Each page is only changed where it contains the exact text being replaced.
"""
import re
import sys
from pathlib import Path

PRIVACY_LI = re.compile(r'^([ \t]*)(<li><a href="/privacypolicy\.html"[^\n]*>Privacy Policy</a></li>)[ \t]*\n', re.M)
TERMS_LI = '<li><a href="/terms.html" class="hover:text-brand-accent transition-colors">Terms of Service</a></li>'
SWAPS = [
    ('the new business address', 'Location: Kasarani Mwiki Road, Nairobi, Kenya.', 'Location: Thika Road, TRM Drive, Nairobi, Kenya. 00618.'),
    ('the Hotel Buneei description', 'Full-service hybrid content and social media management', 'Video content creation, including promo and social media videos'),
]


def process(path):
    text = path.read_text(encoding='utf-8')
    done = []
    if 'href="/terms.html"' not in text:
        text, n = PRIVACY_LI.subn(lambda m: '%s%s\n%s%s\n' % (m.group(1), m.group(2), m.group(1), TERMS_LI), text)
        if n:
            done.append('added the Terms of Service footer link')
    for label, old, new in SWAPS:
        if old in text:
            text = text.replace(old, new)
            done.append('updated ' + label)
    return text, done


def main(argv):
    dry = '--dry-run' in argv
    files = [Path(a) for a in argv if not a.startswith('--')]
    if not files:
        print(__doc__)
        return 1
    for f in files:
        if not f.exists():
            print('%s: not found' % f)
            continue
        original = f.read_text(encoding='utf-8')
        text, done = process(f)
        if not done:
            print('%s  [nothing to do]' % f)
            continue
        if not dry and text != original:
            f.write_text(text, encoding='utf-8')
        print('%s  [%s]' % (f, 'would change' if dry else 'changed'))
        for d in done:
            print('   - ' + d)
    if dry:
        print('\n(dry run: no files were written)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
