# Export the old ADAMS address book

There is no official export. This reads the address book page by page with the site's own read function. It only reads; nothing is changed in ADAMS.

## Steps
1. Open https://adams.wada-ama.org. If it is closed or gone, stop and tell the athlete (skip export).
2. The athlete logs in. Then open "Address Book" ("Adressbuch") → "My Address Book" ("Mein Adressbuch") so the table is visible. Note the total if shown.
3. Start right away (the session expires fast): run script A with the JavaScript tool.
4. Run script B every few seconds until `done` is true.
5. Read the rows with script C, 8 at a time (0, 8, 16, …) until all are read.
6. Write `~/Documents/Whereabouts/old-adams-addresses.csv` (UTF-8, comma separated, every value in quotes, inner quotes doubled) and `old-adams-addresses.md` (one table). Columns: Label, Address 1, Address 2, City, Region, Postcode, Country, Phone 1, Phone 2, Description. Keep every entry, also duplicates.
7. Check: rows = ids, 0 errors, matches the total on the page. Report the count, file paths, duplicates, and entries with empty city, postcode or country or cut off with "...". Say honestly what could not be checked.

## Script A (start)
```js
window.__st={done:false,msg:'start'};
(async()=>{try{
const fr=()=>[...document.querySelectorAll('iframe,frame')].find(f=>{try{return f.contentDocument.querySelector('td[onclick*="showAddress"]')}catch(e){return false}});
if(!fr()){window.__st={done:true,msg:'address table not found'};return}
const frame=fr();
const ids=()=>[...new Set([...frame.contentDocument.querySelectorAll('td[onclick]')].map(c=>(c.getAttribute('onclick').match(/showAddress\((\d+)\)/)||[])[1]).filter(Boolean))];
const go=async(txt)=>{const a=[...frame.contentDocument.querySelectorAll('a')].find(a=>a.innerText.trim()===txt);if(!a)return false;const first=ids()[0];a.click();for(let k=0;k<40;k++){await new Promise(r=>setTimeout(r,250));try{const g=ids();if(g.length&&g[0]!==first){await new Promise(r=>setTimeout(r,300));return true}}catch(e){}}return false};
await go('|<<');
let all=[...ids()];
for(let i=0;i<60;i++){if(!(await go('>')))break;all.push(...ids())}
all=[...new Set(all)];
const w=frame.contentWindow;
if(!w.AddressHandler){window.__st={done:true,msg:'AddressHandler missing'};return}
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

## Script B (status)
```js
window.__st
```

## Script C (read rows; change 0 to 8, 16, ...)
```js
window.__rows.slice(0,8).map(r=>r.join('\t')).join('\n')
```

## If something goes wrong
- "address table not found": the address book table is not open yet (step 2), or the page changed. Take a screenshot and open it.
- "AddressHandler missing": read the visible table page by page instead and open entries to get the description. Tell the user this is the slower way.
- Rows with ERROR: run script A again. Never leave an entry out silently.
- Screen is greyed out, or every row is ERROR, or only the last page was read: the ADAMS session has expired. Ask the user to log out, log in again, open the address book and start script A again right away.
