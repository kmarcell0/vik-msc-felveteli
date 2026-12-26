#!/usr/bin/env bash
# Official faculty copies (EE column only) and official sample question sheets.
cd "$(dirname "$0")/.."
mkdir -p sources/_pages sources/vik.bme.hu build
[ -s sources/_pages/vikbme360.html ] || curl -fsSL -o sources/_pages/vikbme360.html https://www.vik.bme.hu/kepzes/mesterkepzes/jelentkezes/360.html
python3 -I - > build/urls_official.txt <<'P'
import re
t=open('sources/_pages/vikbme360.html',encoding='utf8').read()
s=set()
for tr in re.findall(r'<tr.*?</tr>',t,re.S):
    c=re.findall(r'<t[dh].*?</t[dh]>',tr,re.S)
    if len(c)>1:
        for u in re.findall(r'href="([^"]+)"',c[1]):
            u=u if u.startswith('http') else 'https://www.vik.bme.hu'+u
            s.add(u)
for i,n in ((1714,'digit-minta'),(1717,'ele2-minta'),(1718,'mt-minta'),(1719,'technologia-minta')):
    s.add(f'https://www.vik.bme.hu/document/{i}/original/{n}.pdf')
s.add('https://vik.bme.hu/document/7137/original/bsc-zv-msc-felv-210323.pdf')
print('\n'.join(sorted(s)))
P
while read -r u; do f=sources/vik.bme.hu/$(basename "$u"); [ -s "$f" ] || curl -fsSL -m 90 --retry 2 -o "$f" "$u" || echo "FAIL $u"; [ -s "$f" ] && { head -c4 "$f" | grep -q %PDF || echo "NOTPDF $u"; }; done < build/urls_official.txt
