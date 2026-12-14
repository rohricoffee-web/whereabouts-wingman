# Export the old ADAMS address book

There is no official export. This reads the address book page by page with the site's own read function. It only reads; nothing is changed in ADAMS.

**Use Claude in Chrome.** The desktop app's built-in browser blocks scripts in the ADAMS address book popup, so scripts A–D cannot run there. If only the built-in browser is available, use the fallback at the end and say honestly that it is slower and less complete.

## Steps
1. Open https://adams.wada-ama.org in Claude's Chrome tab. If it is closed or gone, stop and tell the athlete (skip export).
2. The athlete logs in **in that tab** and stays on the start page ("My Zone" / "Meine Zone"). They must **not** click "Address Book": it opens a popup outside Claude's tabs, where Claude cannot read it.
3. Run script 0. It opens the address book in the same tab (read-only view; it clicks and saves nothing). Take a screenshot to check the table is visible. Note the total if shown.
4. Start right away (the session expires fast): run script A.
5. Run script B every few seconds until `done` is true.
6. Read the rows with script C, **4 at a time** (0, 4, 8, …). The calls may run in parallel. If an output contains "[TRUNCATED]", read those rows again one by one (`slice(n,n+1)`). Never save a truncated row. A value that ends mid-word *without* "[TRUNCATED]" is the real value in ADAMS: keep it and mention it in the report.
7. Write all rows as TSV (one line per address, tab separated, exactly as script C returns them) to a temporary file, then run:
   `python3 <skill>/scripts/write_export.py <rows.tsv> ~/Documents/Whereabouts`
   It writes `old-adams-addresses.csv` (UTF-8, every value in quotes) and `old-adams-addresses.md`, and prints the checksums and a report (duplicates; empty city, postcode or country; values with "...").
8. Verify: run script D in the browser. Its checksums must be identical, in the same order, to the ones `write_export.py` printed. Any difference: re-read that row (script C with one row), fix the TSV, run the script again. Only then report "complete".
9. Report: count (rows = ids, 0 errors, matches the total on the page), file paths, the script's report, and what could not be checked.

Columns: Label, Address 1, Address 2, City, Region, Postcode, Country, Phone 1, Phone 2, Description. Keep every entry, also duplicates.

## Script 0 (open the address book in this tab)
Read-only: it calls the page's own "Address Book" function but opens the result in the same tab instead of a popup.
```js
const ws=[window,...[...document.querySelectorAll('iframe,frame')].map(f=>{try{return f.contentWindow}catch(e){return null}}).filter(Boolean)];
const w=ws.find(x=>{try{return typeof x.viewAddressBook==='function'}catch(e){return false}});
if(!w){'viewAddressBook not found: is the athlete logged in and on the start page?'}else{
window.top.open=function(u){window.top.location.href=u;return window.top};
w.open=window.top.open;
w.viewAddressBook();
'opened'}
```
Why not just read the popup link: the tool output hides values with session tokens ("[BLOCKED: Cookie/query string data]"), so the popup URL cannot be read.

## Script A (start)
```js
window.__st={done:false,msg:'start'};
(async()=>{try{
const fr=()=>{if(document.querySelector('td[onclick*="showAddress"]'))return {contentDocument:document,contentWindow:window};return [...document.querySelectorAll('iframe,frame')].find(f=>{try{return f.contentDocument.querySelector('td[onclick*="showAddress"]')}catch(e){return false}})};
if(!fr()){window.__st={done:true,msg:'address table not found'};return}
const frame=fr();
const ids=()=>[...new Set([...frame.contentDocument.querySelectorAll('td[onclick]')].map(c=>(c.getAttribute('onclick').match(/showAddress\((\d+)\)/)||[])[1]).filter(Boolean))];
const go=async(txt)=>{const a=[...frame.contentDocument.querySelectorAll('a')].find(a=>a.innerText.trim()===txt);if(!a)return false;const first=ids()[0];a.click();for(let k=0;k<40;k++){await new Promise(r=>setTimeout(r,250));try{const g=ids();if(g.length&&g[0]!==first){await new Promise(r=>setTimeout(r,300));return true}}catch(e){}}return false};
await go('|<<');
let all=[...ids()];
for(let i=0;i<60;i++){if(!(await go('>')))break;all.push(...ids())}
all=[...new Set(all)];
const w=frame.contentWindow;
if(!w.AddressHandler){window.__st={done:true,msg:'AddressHandler missing, ids '+all.length};return}
const get=id=>new Promise(res=>{w.AddressHandler.getAddress(Number(id),{callback:r=>res(r),errorHandler:()=>res(null)});setTimeout(()=>res(null),10000)});
const c=s=>(s==null?'':String(s)).replace(/[\t\n\r]+/g,' ').trim();
window.__rows=[];let err=0;
for(const id of all){const r=await get(id);const a=Array.isArray(r)?r[0]:r;
if(!a){err++;window.__rows.push(['ERROR',id]);continue}
window.__rows.push([c(a.label),c(a.addr1),c(a.addr2),c(a.city),c(a.state&&(a.state.basicDescription||a.state.name)),c(a.zip),c(a.country&&a.country.basicDescription),c(a.phone1),c(a.phone2),c(a.additionalInfo)]);
window.__st={done:false,msg:window.__rows.length+'/'+all.length}}
window.__st={done:true,msg:'ids '+all.length+', rows '+window.__rows.length+', errors '+err};
}catch(e){window.__st={done:true,msg:'failed: '+e.message}}})();
'started'
```
Note: the "|<<" and ">" links only page through the table; they change nothing.

## Script B (status)
```js
window.__st
```

## Script C (read rows; change 0 to 4, 8, ...)
```js
window.__rows.slice(0,4).map(r=>r.join('\t')).join('\n')
```

## Script D (checksums, for the verify step)
First 8 hex characters of SHA-256 of each row (tab-joined), same as `write_export.py` prints.
```js
const enc=new TextEncoder();const out=[];for(const r of window.__rows){const b=await crypto.subtle.digest('SHA-256',enc.encode(r.join('\t')));out.push([...new Uint8Array(b)].slice(0,4).map(x=>x.toString(16).padStart(2,'0')).join(''))}out.join(' ')
```
If the tool truncates the output, run it on parts: replace `window.__rows` with `window.__rows.slice(0,30)`, then `slice(30,60)`, …

## If something goes wrong
- "address table not found": the address book is probably open as a popup outside Claude's tabs. Ask the athlete to close the popup, go back to the start page in Claude's tab, then run script 0 and script A again.
- "viewAddressBook not found": the athlete is not logged in, or not on the start page. Take a screenshot and ask them to log in again in Claude's tab.
- "AddressHandler missing, ids N": read the visible table page by page instead (see fallback) and open entries to get the description. Tell the athlete this is the slower way.
- Rows with ERROR: run script A again. Never leave an entry out silently.
- Screen is greyed out, or every row is ERROR, or only the last page was read: the ADAMS session has expired. Ask the athlete to log out, log in again in Claude's tab, then run script 0 and script A again right away.

## Fallback: only the built-in browser
Scripts cannot run in the address book popup there. Read the visible table page by page from screenshots/page text instead. Tell the athlete clearly: long addresses are cut off with "..." in the table and descriptions are missing, so the list will be incomplete; installing Claude in Chrome gives the full export.
