"""Make each lesson's card picture from its own diagram: one hero icon, transparent PNG.
Usage (zuply folder): <venv>/bin/python learn-src/builder/gen_thumbs.py [ids...]
Writes public/learn/<id>/thumb.png. Add the hero node for a new lesson to HERO."""
import asyncio, sys
from pathlib import Path
from playwright.async_api import async_playwright

HERO = {
    'computer': 'cpu', 'phone': 'touch', 'network': 'btsA', 'satellite': 'sat1', 'camera': 'lens',
    'server': 'api', 'web': 'browser', 'tcp': 'client', 'nat': 'router', 'routing': 'ispA',
    'vm': 'vm1', 'cloud': 'lb', 'chat': 'alice',
    'latency': 'far', 'scaling': 'big', 'caching': 'cache', 'ratelimit': 'redis',
    'sqlnosql': 'doc', 'dbindex': 'root', 'replication': 'leader', 'sharding': 'router',
    'uniqueids': 'tkt', 'cap': 'r1', 'transactions': 'acctA', 'consensus': 'n1',
    'queue': 'q', 'realtime': 'bus', 'retry': 'cb',
    'apis': 'gql', 'pubsub': 'topic', 'microservices': 'gw', 'observability': 'dash',
    'auth': 'app', 'encryption': 'kp', 'cicd': 'ci', 'urlshort': 'api', 'newsfeed': 'feedc',
    'exposure': 'dial', 'motion': 'car', 'lighting': 'sbox', 'lenses': 'l200', 'focus': 'sensor',
    'sensorsize': 'ff', 'color': 'kbar', 'phonecam': 'bump', 'video': 'cam',
    'napkin': 'calc', 'storage': 'btree', 'files': 'bucket', 'redundancy': 'hc', 'sagas': 'trip', 'batch': 'strm',
    'authz': 'pol', 'testing': 'pyr', 'hldlld': 'bp',
    'composition': 'a1', 'portrait': 'a3', 'travel': 'a1', 'food': 'subj',
}

ISOLATE = r"""(hero) => {
  const st = STEPS.findIndex(s => s.show.includes(hero));
  return st;
}"""
PREP = r"""(hero) => {
  for (const id of ['gE','gP','gS','gZ']) { const e = document.getElementById(id); if (e) e.style.display = 'none'; }
  document.querySelectorAll('#gN .nd').forEach(n => { n.style.display = n.id === 'n-' + hero ? '' : 'none'; });
  const nd = document.getElementById('n-' + hero);
  nd.classList.remove('off', 'dead'); nd.classList.add('on'); nd.style.transition = 'none'; nd.style.transform = 'none'; nd.style.opacity = '1';
  nd.querySelectorAll('.lbl,.lblb,.xm').forEach(e => e.style.display = 'none');
  document.getElementById('stage').style.background = 'transparent';
  document.body.style.background = 'transparent';
  const r = nd.getBoundingClientRect();
  return {x: r.left, y: r.top, w: r.width, h: r.height};
}"""

async def main():
    root = Path('public/learn')
    ids = sys.argv[1:] or [i for i in HERO if (root / i / 'index.html').exists()]
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport=dict(width=1440, height=900), device_scale_factor=3)
        for i in ids:
            hero = HERO.get(i)
            if not hero:
                print('no hero for', i); continue
            await pg.goto((root / i / 'index.html').resolve().as_uri()); await pg.wait_for_timeout(600)
            n = await pg.evaluate("document.querySelectorAll('#segs .seg').length"); found = False
            for st in range(n):   # first step where the hero node is visible (lesson data is block-scoped)
                await pg.evaluate(f"document.querySelectorAll('#segs .seg')[{st}].click()"); await pg.wait_for_timeout(80)
                if await pg.evaluate(f"document.getElementById('n-{hero}')?.classList.contains('on')"): found = True; break
            if not found:
                print('hero not shown', i, hero); continue
            await pg.wait_for_timeout(1000)
            r = await pg.evaluate(PREP, hero); await pg.wait_for_timeout(150)
            pad = 6
            await pg.screenshot(path=str(root / i / 'thumb.png'), omit_background=True,
                                clip=dict(x=r['x'] - pad, y=r['y'] - pad, width=r['w'] + 2 * pad, height=r['h'] + 2 * pad))
            print('ok', i, hero, round(r['w']), 'x', round(r['h']))
        await b.close()

asyncio.run(main())
