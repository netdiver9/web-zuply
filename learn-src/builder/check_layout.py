"""Check every lesson step for overlapping labels, state pills and node drawings.
Usage (zuply folder): <venv>/bin/python learn-src/builder/check_layout.py [names...]"""
import asyncio, sys, json
from pathlib import Path
from playwright.async_api import async_playwright
JS = r"""() => {
 const box = el => { const r = el.getBoundingClientRect(); return {x0:r.left,y0:r.top,x1:r.right,y1:r.bottom}; };
 const items = [];
 document.querySelectorAll('#gN .nd.on').forEach(nd => {
   const id = nd.id.slice(2);
   const lb = nd.querySelector('.lblb'); if (lb) items.push({k:'label', id, b:box(lb), t:nd.querySelector('.lbl').textContent});
   const bd = nd.querySelector('.bd'); if (bd) items.push({k:'node', id, b:box(bd)});
 });
 document.querySelectorAll('#gS .ps').forEach((g,i) => items.push({k:'pill', id:'pill'+i, b:box(g.querySelector('rect')), t:g.textContent}));
 const st = document.getElementById('stage').getBoundingClientRect();
 const ov = (a,b) => Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0) > 3 && Math.min(a.y1,b.y1)-Math.max(a.y0,b.y0) > 3;
 const out = [];
 for (let i=0;i<items.length;i++){ const a=items[i];
   if (a.k!=='node' && (a.b.x0<st.left-1||a.b.x1>st.right+1||a.b.y1>st.bottom+1||a.b.y0<st.top-1)) out.push(`${a.k} "${a.t}" outside stage`);
   for (let j=i+1;j<items.length;j++){ const b=items[j];
     if (a.k==='node'&&b.k==='node') continue;
     if (a.id===b.id) continue;
     if (ov(a.b,b.b)) out.push(`${a.k} "${a.t||a.id}" x ${b.k} "${b.t||b.id}"`);
   }}
 return out;
}"""
async def main():
    root = Path('public/learn')
    names = sys.argv[1:] or sorted(p.name for p in root.iterdir() if (p/'index.html').exists() and p.name != 'chat')
    bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for tag, vp in [('wide', dict(width=1440, height=900)), ('mob', dict(width=390, height=844))]:
            pg = await b.new_page(viewport=vp)
            for name in names:
                errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.goto((root/name/'index.html').resolve().as_uri()); await pg.wait_for_timeout(1200)
                n = await pg.evaluate("document.querySelectorAll('#segs .seg').length")
                for s in range(n):
                    await pg.evaluate(f"document.querySelectorAll('#segs .seg')[{s}].click()"); await pg.wait_for_timeout(450)
                    for o in await pg.evaluate(JS):
                        bad += 1; print(f"{tag:4} {name:12} step {s+1}: {o}")
                if errs: print(tag, name, 'JS ERROR', errs[:2]); bad += 1
                pg.remove_listener('pageerror', pg.listeners('pageerror')[0]) if hasattr(pg,'listeners') else None
            await pg.close()
        await b.close()
    print('issues:', bad)
asyncio.run(main())
