#!/usr/bin/env python3
"""Build a local, offline page where the athlete ticks which addresses to keep.

Usage: python3 make_selection_page.py <selection.json> <output.html>

selection.json:
{
  "text": {   # optional, leave it out: the default English texts are used
    "title": "Which addresses do you want to keep?",
    "intro": "Tick the addresses you want in the new Athlete Center. Our suggestion is already ticked.",
    "keep": "Suggested", "maybe": "Maybe", "drop": "Suggested to leave out",
    "already": "Already in the new Athlete Center (not needed again)",
    "button": "Done – copy my selection",
    "copied": "Copied! Now paste it into the chat with Claude (Cmd+V / Ctrl+V).",
    "count": "selected"
  },
  "items": [
    {"n": 1, "group": "keep", "label": "Home", "address": "Street 1, 1000 City, Country", "reason": "home address",
     "note": "maybe same as #12"}   # note: optional hint, e.g. a possible duplicate
  ]
}
Groups: keep (ticked), maybe, drop, already (= already in the Athlete Center; not ticked). Nothing is sent anywhere.
"""
import html, json, sys

DEFAULT = {
    "title": "Which addresses do you want to keep?",
    "intro": "Tick the addresses you want in the new Athlete Center. Our suggestion is already ticked.",
    "keep": "Suggested", "maybe": "Maybe", "drop": "Suggested to leave out",
    "already": "Already in the new Athlete Center (not needed again)",
    "button": "Done – copy my selection",
    "copied": "Copied! Now paste it into the chat with Claude (Cmd+V / Ctrl+V).",
    "count": "selected",
}

def main(src, out):
    data = json.load(open(src, encoding="utf-8"))
    t = {**DEFAULT, **data.get("text", {})}
    e = lambda s: html.escape(str(s or ""))
    sections = []
    for g in ("keep", "maybe", "drop", "already"):
        rows = [i for i in data["items"] if i.get("group") == g]
        if not rows:
            continue
        lis = "".join(
            f'<label class="row"><input type="checkbox" value="{e(i["n"])}"{" checked" if g == "keep" else ""}>'
            f'<span class="n">{e(i["n"])}</span><span><b>{e(i.get("label"))}</b><br>'
            f'<small>{e(i.get("address"))}</small>{"<br><i>" + e(i["reason"]) + "</i>" if i.get("reason") else ""}{"<br><span class=note>" + e(i["note"]) + "</span>" if i.get("note") else ""}</span></label>'
            for i in rows)
        sections.append(f'<h2>{e(t[g])} <small>({len(rows)})</small></h2>{lis}')
    page = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t["title"])}</title><style>
body{{font:17px/1.4 -apple-system,system-ui,sans-serif;max-width:720px;margin:0 auto;padding:24px 16px 120px;color:#1a1a1a;background:#fafafa}}
h1{{font-size:26px;margin:0 0 8px}} h2{{font-size:19px;margin:28px 0 8px}} h2 small{{color:#888;font-weight:400}}
.row{{display:flex;gap:12px;align-items:flex-start;background:#fff;border:1px solid #e3e3e3;border-radius:10px;padding:12px;margin:6px 0;cursor:pointer}}
.row:has(input:checked){{border-color:#1f7a4d;background:#f0faf4}}
input{{width:24px;height:24px;margin:2px 0 0;accent-color:#1f7a4d;flex:none}}
.n{{color:#888;min-width:2em}} small{{color:#555}} i{{color:#888;font-size:14px}} .note{{color:#a15c00;font-size:14px}}
.bar{{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid #ddd;padding:14px;text-align:center}}
button{{font-size:18px;padding:14px 28px;border:0;border-radius:10px;background:#1f7a4d;color:#fff;cursor:pointer}}
#msg{{margin-top:8px;color:#1f7a4d}} textarea{{width:100%;margin-top:8px;display:none}}
</style></head><body><h1>{e(t["title"])}</h1><p>{e(t["intro"])}</p>{"".join(sections)}
<div class="bar"><button id="b">{e(t["button"])}</button><div id="msg"></div><textarea id="out" rows="2" readonly></textarea></div>
<script>
const boxes=[...document.querySelectorAll('input[type=checkbox]')],msg=document.getElementById('msg'),out=document.getElementById('out');
const sel=()=>boxes.filter(b=>b.checked).map(b=>b.value);
const upd=()=>msg.textContent=sel().length+' {e(t["count"])}';boxes.forEach(b=>b.onchange=upd);upd();
document.getElementById('b').onclick=async()=>{{const txt='Selected addresses: '+sel().join(', ');out.value=txt;
try{{await navigator.clipboard.writeText(txt);msg.textContent={json.dumps(t["copied"])};}}catch(err){{out.style.display='block';out.select();msg.textContent={json.dumps(t["copied"])};}}}};
</script></body></html>"""
    open(out, "w", encoding="utf-8").write(page)
    print(f"written {out} ({len(data['items'])} addresses)")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
