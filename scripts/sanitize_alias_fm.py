# Sweep content/**/*.md frontmatter aliases: AliasRedirects emits each alias raw as
# <alias>.html. Strip Windows-hostile glyphs (full-width fold), drop aliases whose
# emitted filename exceeds the FS basename budget (alias+".html" > 200 bytes), rewrite
# the aliases field as an individual list. Root cause of CI Full build ENAMETOOLONG
# (22x deploy failures 2026-12-13). Run before every publish chain.
import io, re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
FM_RE = re.compile(r"^(---\r?\n)(.*?)(\r?\n---\r?\n)", re.S)
BAD = [("<", ""), (">", ""), ("|", "｜"), ("?", "？"), ("*", "＊"), ("/", "／"), ("\\", "＼"), (":", "："), ('"', "'")]

def clean(s):
    s = re.sub(r"[\r\n]+", " ", str(s)).strip()
    for a, b in BAD:
        s = s.replace(a, b)
    return s

def yq(s):
    return '"%s"' % s

changed = 0
scanned = 0
dropped = 0
for p in CONTENT.rglob("*.md"):
    try:
        md = p.read_text(encoding="utf-8", newline="")
    except Exception:
        continue
    scanned += 1
    m = FM_RE.match(md)
    if not m:
        continue
    open_fence, fm, close_fence = m.group(1), m.group(2), m.group(3)
    am = re.search(r"^aliases: (.*)$", fm, re.M)
    if not am:
        continue
    raw = am.group(1)
    try:
        val = yaml.safe_load(raw)
    except Exception:
        val = raw
    if val is None:
        continue
    if isinstance(val, str):
        # joined-string aliases: split on 、 to individual names
        items = [x for x in re.split(r"[、,，]", val) if x.strip()]
    elif isinstance(val, list):
        items = [str(x) for x in val]
    else:
        continue
    out, before = [], len(items)
    for it in items:
        c = clean(it)
        if not c:
            continue
        if len((c + ".html").encode("utf-8")) > 200:
            continue
        out.append(c)
    dropped += len(items) - len(out)
    already = out == [clean(x) for x in items] and isinstance(val, list)
    if already:
        continue
    if out:
        new_fm = fm[: am.start()] + "aliases: [%s]" % ", ".join(yq(x) for x in out) + fm[am.end():]
    else:
        new_fm = re.sub(r"^aliases: .*\r?\n", "", fm, count=1, flags=re.M)
    new_md = open_fence + new_fm + close_fence + md[m.end():]
    if new_md != md:
        p.write_text(new_md, encoding="utf-8", newline="")
        changed += 1
print("ALIAS_SWEEP scanned=%d changed=%d dropped_aliases=%d" % (scanned, changed, dropped))
