#!/usr/bin/env bash
# Downloads every PDF linked from the two saved index pages.
cd "$(dirname "$0")/.."; mkdir -p sources/_pages sources/vik.hk sources/vik.wiki sources/other build
[ -s sources/_pages/vikhk.html ] || curl -fsSL -o sources/_pages/vikhk.html https://vik.hk/dokumentumok/villamosmernok-zarovizsga-feladatsorok/
[ -s sources/_pages/vikwiki.html ] || curl -fsSL -o sources/_pages/vikwiki.html https://vik.wiki/Villamosm%C3%A9rn%C3%B6k_BSc_z%C3%A1r%C3%B3vizsga
grep -oE 'https://vik\.hk/wp-content/uploads/[^"]+\.pdf' sources/_pages/vikhk.html | sort -u | while read -r u; do echo "sources/vik.hk/$(basename "$u") $u"; done > build/urls.txt
grep -oE 'href="/images/[^"]+\.(pdf|PDF)"' sources/_pages/vikwiki.html | sed 's/href="//;s/"$//' | sort -u | while read -r p; do
 n=$(python3 -Ic 'import sys,urllib.parse as u;print(u.unquote(sys.argv[1].split("/")[-1]).replace(" ","_"))' "$p"); echo "sources/vik.wiki/$n https://vik.wiki$p"; done >> build/urls.txt
echo "sources/other/BSc-ZV-170607.pdf https://www.vik.bme.hu/document/1343/original/BSc-ZV-170607.pdf" >> build/urls.txt
echo "sources/other/gaal_Elektronika1.pdf http://www.hit.bme.hu/~gaal/elektronika/Elektronika1.pdf" >> build/urls.txt
while read -r f u; do [ -s "$f" ] || curl -fsSL -m 90 --retry 2 -o "$f" "$u" || echo "FAIL $u"; [ -s "$f" ] && { head -c4 "$f" | grep -q %PDF || { echo "NOTPDF $u"; }; }; done < build/urls.txt
