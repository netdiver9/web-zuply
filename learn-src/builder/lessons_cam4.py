# Camera lessons, part 4 (domain: 카메라, 실전 촬영): practical shooting with a phone.
# Executed by build_one.py / build_lessons.py.
# Reuses ICONS and SPACE from lessons_cam2.py (person, trees, camera ...), plus CMP:
# a small 90x60 photo drawn from options, shown on a 'cmp' frame with a Before (✕) / After (✓) tag.

_C2 = (Path(__file__).with_name('lessons_cam2.py')).read_text(encoding='utf-8')
_ICONS2 = _C2.split('ICONS = r"""', 1)[1].split('"""', 1)[0].replace('const DEV_EXTRA=', 'const DEV_C2=', 1)
_SPACE2 = _C2.split('SPACE = r"""', 1)[1].split('"""', 1)[0]

PRACTICE_ICONS = _ICONS2 + r"""
// One photo, 90 x 60. Options (all optional):
//  scene: (outdoor, default) | 'room' | 'food'
//  outdoor: sky 'day'|'pale'|'sunset'|'night' · hz horizon y · tilt deg · sea · mt (mountains, default on) · mtk height
//           sun · sx2/sy2 sun position · cl clouds · city skyline · lh {x,fy,k} lighthouse · road (vx) · fg flowers in front
//  people:  sub 'p' (default) | 't' lone tree | 'none' · x, fy feet · k size · gz gaze -1..1 · blink · smile · sd backlit dark 0..1
//           harsh (hard noon shadows) · half (side-lit face) · head (head size) · ppl [{x,fy,k,...}] for groups
//  room:    win (window light on the left) · flash
//  food:    view 'top'|'side' · dish 'pasta'|'cake' · cup [x,y] · fork · clutter · hand (phone shadow) · busy (café behind)
//  effects: view 'high'|'low' · pole · clutter · frame 'door' · z zoom (zx,zy) · bb background blur · shake
//           blown (white sky) · dark · warm · flash · grid
const CMP=o=>{const R=v=>(+v).toFixed(1),hz=o.hz??38,sx=o.x??45,fy=o.fy??54,k=o.k||1;let defs='',fid=0;
 const blur=(v,c,dir)=>{if(!v)return c;const id='b'+(fid++);defs+=`<filter id="${id}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="${dir?v+' '+R(v*.15):v}"/></filter>`;return `<g filter="url(#${id})">${c}</g>`};
 const BODY='M-8 0V-19Q-8 -25 0 -25Q8 -25 8 -19V0Z';
 const PER=(p,sy)=>{const g=(p.gz||0)*1.3,hs=p.head||1,c=p.c||'#3c82e0';
  let hd=`<circle cy="-31" r="4.3" fill="#f2c39b"/><path d="M-4.4 -31.4Q-4.6 -36.2 0 -36.2Q4.6 -36.2 4.4 -31.4Q2 -33.8 -4.4 -31.4Z" fill="${p.hair||'#3a2a20'}"/>`;
  hd+=p.blink?`<path d="M${R(-2.3+g)} -30.3h1.4M${R(.9+g)} -30.3h1.4" stroke="#1b2a22" stroke-width=".55" stroke-linecap="round"/>`:`<circle cx="${R(-1.6+g)}" cy="-30.4" r=".55" fill="#1b2a22"/><circle cx="${R(1.6+g)}" cy="-30.4" r=".55" fill="#1b2a22"/>`;
  hd+=p.smile?`<path d="M${R(-1.6+g)} -28.8Q${R(g)} -27 ${R(1.6+g)} -28.8Z" fill="#a65a3a"/>`:`<path d="M${R(-1.1+g)} -28.6Q${R(g)} -27.9 ${R(1.1+g)} -28.6" stroke="#a65a3a" stroke-width=".5" fill="none"/>`;
  if(p.harsh)hd+=`<path d="M-4.2 -32.2H4.2V-29.6Q0 -30.6 -4.2 -29.6Z" fill="#5a3a2a" opacity=".5"/><path d="M-1.2 -27.4Q0 -26.6 1.2 -27.4V-26.8Q0 -26 -1.2 -26.8Z" fill="#5a3a2a" opacity=".45"/>`;
  if(p.half)hd+=`<path d="M0 -35.3A4.3 4.3 0 0 1 0 -26.7Z" fill="#3a2a20" opacity=".28"/>`;
  let h=`<path d="${BODY}" fill="${c}"/><path d="M0 -25Q8 -25 8 -19V0H0Z" fill="#000" opacity=".18"/><rect x="-1.6" y="-28" width="3.2" height="4" fill="#e7b088"/><g transform="translate(0 -27) scale(${hs}) translate(0 27)">${hd}</g>`;
  if(p.sd)h+=`<g opacity="${p.sd}" fill="#1d2530"><path d="${BODY}"/><rect x="-1.6" y="-28" width="3.2" height="4"/><g transform="translate(0 -27) scale(${hs}) translate(0 27)"><circle cy="-31" r="4.5"/></g></g>`;
  return `<g transform="translate(${R(p.x)} ${R(p.fy)}) scale(${R(p.k)} ${R(p.k*sy)})">${h}</g>`};
 let back='',mid='',sky='',over='';
 if(o.scene==='food'){const top=o.view!=='side',px=o.px??45,pr=o.pr??17;
  if(top){back=`<rect x="-200" y="-200" width="490" height="460" fill="#5d5248"/><rect x="-4" y="-4" width="98" height="68" fill="#c99a68"/>`+[8,22,36,50].map(y=>`<path d="M-4 ${y}H94" stroke="#b5865a" stroke-width=".8"/>`).join('');
   const py=o.py??30;
   if(o.clutter)back+=`<g transform="rotate(-18 14 44)"><rect x="6" y="36" width="11" height="19" rx="2" fill="#1b1f23"/><rect x="7" y="37.5" width="9" height="16" rx="1" fill="#33404c"/></g><path d="M66 6l12 -2l3 9l-11 3z" fill="#fff" stroke="#ddd" stroke-width=".4"/><rect x="72" y="44" width="9" height="15" fill="#f8f6f0" transform="rotate(12 76 51)"/><path d="M74 47h5M74 50h5M74 53h4" stroke="#bbb" stroke-width=".5" transform="rotate(12 76 51)"/><circle cx="20" cy="10" r="3" fill="none" stroke="#c9a227" stroke-width="1"/><rect x="22" y="9" width="6" height="2" fill="#c9a227"/>`;
   mid=`<circle cx="${px}" cy="${py}" r="${pr+1.5}" fill="#000" opacity=".12"/><circle cx="${px}" cy="${py}" r="${pr}" fill="#fff" stroke="#d9d4cc" stroke-width=".6"/><circle cx="${px}" cy="${py}" r="${R(pr*.74)}" fill="#f6f3ee"/>`;
   if(o.dish==='cake')mid+=`<circle cx="${px}" cy="${py}" r="${R(pr*.6)}" fill="#fff3e6" stroke="#ecd9c2" stroke-width=".6"/>`+[0,1,2,3,4,5].map(i=>{const a=i*Math.PI/3;return `<circle cx="${R(px+Math.cos(a)*pr*.38)}" cy="${R(py+Math.sin(a)*pr*.38)}" r="2" fill="#e5484d"/>`}).join('')+`<circle cx="${px}" cy="${py}" r="2.2" fill="#e5484d"/>`;
   else mid+=`<circle cx="${px}" cy="${py}" r="${R(pr*.56)}" fill="#eba63a"/>`+[.42,.3,.18].map(f=>`<circle cx="${px}" cy="${py}" r="${R(pr*f)}" fill="none" stroke="#f6c763" stroke-width="1.1"/>`).join('')+
    [[-.25,-.2],[.2,.15],[.05,-.32],[-.1,.3]].map(([a,b])=>`<circle cx="${R(px+a*pr)}" cy="${R(py+b*pr)}" r="1.5" fill="#d23a2e"/>`).join('')+`<path d="M${R(px+.2*pr)} ${R(py-.2*pr)}q3 -3 5 0q-3 2 -5 0z" fill="#3e9a4f"/>`;
   if(o.cup){const [cx,cy]=o.cup;mid+=`<circle cx="${cx}" cy="${cy}" r="9" fill="#fff" stroke="#d9d4cc" stroke-width=".5"/><circle cx="${cx}" cy="${cy}" r="6" fill="#fff" stroke="#cfc9bf" stroke-width=".6"/><circle cx="${cx}" cy="${cy}" r="4.8" fill="#8a5a36"/><path d="M${cx} ${cy+2.4}l-2.2 -2.4a1.3 1.3 0 0 1 2.2 -1.4a1.3 1.3 0 0 1 2.2 1.4z" fill="#f1dcc0"/><path d="M${cx+6} ${cy}h3" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>`}
   if(o.fork)mid+=`<path d="M${px-pr-6} ${py-12}V${py+14}" stroke="#c4ccd2" stroke-width="1.6" stroke-linecap="round"/><path d="M${px-pr-7.4} ${py-14}v4M${px-pr-6} ${py-14}v4M${px-pr-4.6} ${py-14}v4" stroke="#c4ccd2" stroke-width=".7"/>`;
   if(o.hand)over+=`<path d="M58 -4C52 10 50 22 52 34C54 44 64 50 76 50H96V-4Z" fill="#1b140e" opacity=".42"/>`;
   if(o.win)over+=`<rect x="-4" y="-4" width="40" height="68" fill="#fff" opacity=".12"/>`;
  }else{const ty=34;
   let wall=`<rect x="-200" y="-200" width="490" height="${200+ty}" fill="#efe2cf"/>`;
   if(o.busy)wall+=`<rect x="4" y="6" width="22" height="16" fill="#cfe6f5" stroke="#8a6a48" stroke-width="1.2"/><path d="M15 6V22M4 14H26" stroke="#8a6a48" stroke-width=".8"/><path d="M40 0V8M70 0V8" stroke="#555" stroke-width=".5"/><circle cx="40" cy="10" r="3" fill="#ffd34d"/><circle cx="70" cy="10" r="3" fill="#ffd34d"/>`+
    `<rect x="54" y="14" width="30" height="2" fill="#8a6a48"/><rect x="57" y="9" width="4" height="5" fill="#3c82e0"/><rect x="63" y="10" width="5" height="4" fill="#e5484d"/><rect x="71" y="8" width="3" height="6" fill="#2f8f5b"/>`+
    PER({x:34,fy:40,k:.62,c:'#e5484d'},1)+PER({x:80,fy:42,k:.66,c:'#7c5cff',hair:'#6b4a2f'},1);
   back=blur(o.bb,wall)+`<rect x="-200" y="${ty}" width="490" height="200" fill="#c99a68"/><path d="M-200 ${ty}H290" stroke="#a7784a" stroke-width="1"/>`;
   if(o.dish==='cake'){const w=pr*.75;mid+=`<ellipse cx="${px}" cy="48" rx="${pr}" ry="${R(pr*.28)}" fill="#fff" stroke="#d9d4cc" stroke-width=".6"/>`+
    `<path d="M${R(px-w)} 46V30H${R(px+w)}V46Z" fill="#f3d39b"/>`+[34,39,44].map(y=>`<path d="M${R(px-w)} ${y}H${R(px+w)}" stroke="#fff" stroke-width="1.6"/>`).join('')+`<path d="M${R(px-w)} 31H${R(px+w)}" stroke="#d9a866" stroke-width=".4"/>`+
    `<path d="M${R(px-w)} 30Q${px} 26 ${R(px+w)} 30Z" fill="#fff3e6"/>`+[-.55,-.2,.2,.55].map(f=>`<circle cx="${R(px+f*w)}" cy="27.8" r="2" fill="#e5484d"/>`).join('')}
   if(o.cup){const [cx]=o.cup,cy=o.cup[1]??46;mid+=`<ellipse cx="${cx}" cy="${cy+1}" rx="9" ry="2.4" fill="#fff" stroke="#d9d4cc" stroke-width=".5"/><path d="M${cx-6} ${cy-14}V${cy-1}Q${cx} ${cy+2} ${cx+6} ${cy-1}V${cy-14}Z" fill="#f7f4ee" stroke="#cfc9bf" stroke-width=".6"/>`+
    `<path d="M${cx+6} ${cy-11}q5 0 5 4q0 4 -5 4" fill="none" stroke="#f7f4ee" stroke-width="1.8"/><ellipse cx="${cx}" cy="${cy-14}" rx="6" ry="1.6" fill="#e8cfa8"/><path d="M${cx-2} ${cy-18}q2 -3 0 -6M${cx+2} ${cy-18}q2 -3 0 -6" stroke="#fff" stroke-width=".7" fill="none" opacity=".8"/>`}
  }
 }else if(o.scene==='room'){
  back=`<rect x="-200" y="-200" width="490" height="460" fill="${o.flash?'#3a3530':'#e8dccb'}"/><rect x="-200" y="48" width="490" height="200" fill="${o.flash?'#2a2622':'#b99a78'}"/>`;
  if(o.win)back+=`<rect x="2" y="4" width="22" height="34" fill="#dff0fb" stroke="#fff" stroke-width="1.5"/><path d="M13 4V38M2 21H24" stroke="#fff" stroke-width="1"/><path d="M24 4L60 10V58L24 38Z" fill="#fff8e6" opacity=".35"/>`;
  else back+=`<rect x="62" y="12" width="16" height="14" fill="${o.flash?'#4a443e':'#c9b79f'}"/>`;
 }else{
  const S={day:['#79bbf0','#d6eeff'],pale:['#d5e4ef','#f4f8fb'],sunset:['#6d79c4','#ffb36b'],night:['#0d1430','#2c3870']}[o.sky||'day'];
  defs+=`<linearGradient id="csk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${S[0]}"/><stop offset="1" stop-color="${S[1]}"/></linearGradient>`;
  const nt=o.sky==='night',ss=o.sky==='sunset';
  let L=`<rect x="-200" y="-200" width="490" height="${R(200+hz)}" fill="url(#csk)"/>`;
  if(nt)L+=[[10,6],[24,12],[38,4],[55,9],[70,5],[84,13],[16,20],[62,18]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r=".6" fill="#fff"/>`).join('')+`<circle cx="74" cy="10" r="3.4" fill="#f1eec8"/>`;
  else if(o.sun!==false)L+=ss?`<circle cx="${o.sx2??30}" cy="${o.sy2??hz-4}" r="6" fill="#ff8a3d"/><circle cx="${o.sx2??30}" cy="${o.sy2??hz-4}" r="9" fill="#ffb36b" opacity=".4"/>`:`<circle cx="${o.sx2??74}" cy="${o.sy2??11}" r="${o.sky==='pale'?5.5:4.5}" fill="${o.sky==='pale'?'#fff6c9':'#ffd34d'}"/>`;
  if(o.cl)L+=[[18,10],[52,6],[70,16]].map(([x,y])=>`<g fill="#fff" opacity=".95"><ellipse cx="${x}" cy="${y}" rx="7" ry="2.6"/><ellipse cx="${x+3}" cy="${y-2}" rx="4" ry="2.6"/></g>`).join('');
  if(o.mt!==false&&!o.sea){const mk=o.mtk||1;let p=`M-200 ${hz}`;for(let i=0,x=-200;x<300;i++,x+=16){const h=[9,15,11,17,8,13][i%6]*mk;p+=`L${x+8} ${R(hz-h)}L${x+16} ${R(hz-h*.3)}`}L+=`<path d="${p}L300 ${hz}Z" fill="${nt?'#1e2847':ss?'#6b5a8e':o.sky==='pale'?'#aebfd2':'#7c9bc4'}"/>`}
  if(o.city){let c='';const H=[14,22,10,28,16,20,12,25,9,18,15];H.forEach((h,i)=>{const x=-2+i*8.5,w=7.6;c+=`<rect x="${R(x)}" y="${hz-h}" width="${w}" height="${h}" fill="${nt?'#18203d':'#8fa3b8'}"/>`;
    for(let y=hz-h+2.5;y<hz-1.5;y+=3.4)for(let xx=x+1.4;xx<x+w-1;xx+=2.4)if(((xx*7+y*3)|0)%3)c+=`<rect x="${R(xx)}" y="${R(y)}" width="1" height="1.4" fill="${nt?'#ffd36b':'#d7e2ec'}"/>`});L+=c}
  if(o.lh){const q=o.lh;L+=`<g transform="translate(${q.x} ${q.fy}) scale(${q.k||1})"><path d="M-4 0L-2.6 -24H2.6L4 0Z" fill="#fff"/><path d="M-3.4 -8H3.4L3.1 -13H-3.1ZM-2.9 -17H2.9L2.7 -21H-2.7Z" fill="#e5484d"/><rect x="-2.8" y="-28" width="5.6" height="4" fill="#ffd34d" stroke="#3a4148" stroke-width=".5"/><path d="M-3.6 -28H3.6L0 -31.5Z" fill="#3a4148"/></g>`}
  if(o.sea)L+=`<rect x="-200" y="${hz}" width="490" height="200" fill="${nt?'#1a2f55':'#3f86c4'}"/>`+[3,8,15,24].map(dy=>`<path d="M-200 ${R(hz+dy)}H290" stroke="#9fd0f5" stroke-width=".6" stroke-dasharray="7 5" opacity=".8"/>`).join('');
  else if(!o.city||o.grass)L+=`<rect x="-200" y="${hz}" width="490" height="200" fill="${nt?'#1d3727':ss?'#a3b86d':'#88c67b'}"/><rect x="-200" y="${hz}" width="490" height="1.6" fill="#5f9e58" opacity=".7"/>`;
  else L+=`<rect x="-200" y="${hz}" width="490" height="200" fill="${nt?'#10182e':'#6f7f90'}"/>`+(nt?[10,30,52,74].map(x=>`<rect x="${x}" y="${hz+3}" width="6" height="${R(60-hz)}" fill="#ffd36b" opacity=".18"/>`).join(''):'');
  if(o.road){const v=o.vx??sx;L+=`<path d="M${R(v-1.2)} ${hz}H${R(v+1.2)}L${R(v+46)} 64H${R(v-46)}Z" fill="#a3a9b0"/><path d="M${v} ${hz}V64" stroke="#fff" stroke-width="1" stroke-dasharray="2.5 2"/>`;
   for(let i=1;i<=6;i++){const t=(i/6)**1.6,y=hz+(64-hz)*t,dx=1.2+44.8*t,h=2+11*t,w=1+3*t;for(const g of[-1,1]){const x=v+g*(dx+2+5*t);L+=`<path d="M${R(x-w)} ${R(y)}L${R(x)} ${R(y-h)}L${R(x+w)} ${R(y)}Z" fill="#2f6e44"/>`}}}
  back=`<g transform="rotate(${o.tilt||0} 45 30)">${L}</g>`;
  if(o.clutter)back+=`<rect x="70" y="28" width="1.4" height="24" fill="#6b7178"/><rect x="65.5" y="24" width="10.4" height="6.4" rx="1.2" fill="#e5484d"/><rect x="9" y="43" width="7" height="10" rx="1.2" fill="#4a5560"/><rect x="8.4" y="42" width="8.2" height="2" rx=".8" fill="#5f6b76"/>`+
   `<rect x="74" y="45" width="20" height="7" rx="2.4" fill="#f2c94c"/><rect x="78" y="40.5" width="11" height="5.5" rx="1.6" fill="#f2c94c"/><circle cx="78" cy="52.5" r="2" fill="#2a3138"/><circle cx="90" cy="52.5" r="2" fill="#2a3138"/>`;
  if(o.pole)back+=`<rect x="${R(sx-1.1)}" y="-2" width="2.2" height="${R(fy-6)}" fill="#6b5844"/><rect x="${R(sx-8)}" y="5" width="16" height="1.6" fill="#6b5844"/><path d="M-5 9Q${R(sx-22)} 14 ${R(sx-8)} 6M${R(sx+8)} 6Q${R(sx+26)} 14 95 8" stroke="#2a3138" stroke-width=".55" fill="none"/>`;
  back=blur(o.bb,back);
  if(o.blown)over+=`<rect x="-10" y="-10" width="110" height="${hz+10}" fill="#fff" opacity="${o.blown}"/>`;
 }
 const sy=o.view==='high'?.78:o.view==='low'?1.18:1;
 if(o.scene!=='food'){
  if(o.sub==='t')mid+=`<g transform="translate(${sx} ${fy}) scale(${k})"><rect x="-1.4" y="-10" width="2.8" height="10" fill="#8a5a36"/><circle cx="0" cy="-15" r="8" fill="#4fae6a"/><circle cx="3" cy="-17" r="5" fill="#5ec393"/></g>`;
  else if(o.ppl)mid+=o.ppl.map(p=>PER({k:1,...p},sy)).join('');
  else if(o.sub!=='none')mid+=PER({x:sx,fy,k,gz:o.gz,blink:o.blink,smile:o.smile,sd:o.sd,harsh:o.harsh,half:o.half,head:o.head},sy);
 }
 if(o.fg)mid+=`<path d="M-4 64V50Q6 44 18 52Q26 56 30 64Z" fill="#3e8a4f"/>`+[[4,50],[10,47],[16,51],[7,55],[22,55],[13,57]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="2.1" fill="${['#ff8fa3','#ffd34d','#fff'][i%3]}" stroke="#c4506a" stroke-width=".3"/><circle cx="${x}" cy="${y}" r=".7" fill="#e09a1a"/>`).join('');
 let all=back+mid;
 if(o.z)all=`<g transform="translate(${o.zx??45} ${o.zy??30}) scale(${o.z}) translate(${-(o.zx??45)} ${-(o.zy??30)})">${all}</g>`;
 if(o.frame==='door')all+=`<path fill-rule="evenodd" d="M-2 -2H92V62H-2ZM17 62V25Q17 6 45 6Q73 6 73 25V62Z" fill="#8a6a48"/><path d="M17 62V25Q17 6 45 6Q73 6 73 25V62" fill="none" stroke="#5e452d" stroke-width="2"/>`+
  [[4,8],[4,30],[80,14],[80,40]].map(([x,y])=>`<rect x="${x}" y="${y}" width="6" height="10" rx="1" fill="#76583a"/>`).join('');
 all+=over;
 if(o.shake)all=blur(o.shake,all,1);
 if(o.dark)all+=`<rect width="90" height="60" fill="#0b0e14" opacity="${o.dark}"/>`;
 if(o.warm)all+=`<rect width="90" height="60" fill="#ff8a1f" opacity="${o.warm}"/>`;
 if(o.flash){defs+=`<radialGradient id="fl" cx=".5" cy=".42" r=".62"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset=".8" stop-color="#000" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient>`;all+=`<rect width="90" height="60" fill="url(#fl)"/>`}
 if(o.grid)all+=`<path d="M30 0V60M60 0V60M0 20H90M0 40H90" stroke="#fff" stroke-width=".7" opacity=".85"/>`+[[30,20],[60,20],[30,40],[60,40]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="1.4" fill="#2ee58a" stroke="#0b1117" stroke-width=".4"/>`).join('');
 return `<defs>${defs}</defs>${all}`};
const DEV_EXTRA=(n,s)=>{const f1=v=>(+v).toFixed(1);
 // a plate of pasta
 if(n.t==='plt'){const r=s*.38,ry=r*ISO,z=s*.04;let g=`<ellipse class="sh" cx="0" cy="${f1(ry*.45)}" rx="${f1(r*1.1)}" ry="${f1(ry*.95)}"/><ellipse class="ol" cx="0" cy="0" rx="${f1(r)}" ry="${f1(ry)}" fill="#d6dce1"/><ellipse class="ol" cx="0" cy="${f1(-z)}" rx="${f1(r)}" ry="${f1(ry)}" fill="#fff"/><ellipse cx="0" cy="${f1(-z)}" rx="${f1(r*.72)}" ry="${f1(ry*.72)}" fill="#f3efe8"/>`+
  `<path class="ol" d="M${f1(-r*.52)} ${f1(-z)}Q${f1(-r*.5)} ${f1(-s*.22)} 0 ${f1(-s*.25)}Q${f1(r*.5)} ${f1(-s*.22)} ${f1(r*.52)} ${f1(-z)}Q0 ${f1(ry*.42-z)} ${f1(-r*.52)} ${f1(-z)}Z" fill="#eba63a"/>`;
  for(const[a,b]of[[-.3,-.1],[0,-.16],[.28,-.08],[-.12,-.03],[.14,-.02]])g+=`<path d="M${f1(r*a-s*.06)} ${f1(s*b-s*.02)}q${f1(s*.06)} ${f1(-s*.05)} ${f1(s*.12)} 0" fill="none" stroke="#f6c763" stroke-width="1.6" stroke-linecap="round"/>`;
  for(const[a,b]of[[-.22,-.09],[.2,-.13],[.05,-.04]])g+=`<circle class="ol" cx="${f1(r*a)}" cy="${f1(s*b)}" r="${f1(s*.035)}" fill="#d23a2e"/>`;
  g+=`<path class="ol" d="M${f1(-s*.02)} ${f1(-s*.21)}q${f1(s*.07)} ${f1(-s*.06)} ${f1(s*.12)} ${f1(-s*.01)}q${f1(-s*.06)} ${f1(s*.05)} ${f1(-s*.12)} ${f1(s*.01)}z" fill="#3e9a4f"/>`;
  return {g,top:-s*.3}}
 // a window letting daylight in
 if(n.t==='win'){const U=s*.3,V=s*.05,Z=s*.62,W=2*U;
  const lf=`<rect x="${f1(W*.07)}" y="${f1(Z*.05)}" width="${f1(W*.86)}" height="${f1(Z*.9)}" fill="#dff0fb"/><circle cx="${f1(W*.72)}" cy="${f1(Z*.24)}" r="${f1(s*.06)}" fill="#ffd34d"/><path d="M${f1(W*.07)} ${f1(Z*.78)}Q${f1(W*.35)} ${f1(Z*.62)} ${f1(W*.93)} ${f1(Z*.72)}V${f1(Z*.95)}H${f1(W*.07)}Z" fill="#88c67b"/>`+
   `<path d="M${f1(W*.5)} ${f1(Z*.05)}V${f1(Z*.95)}M${f1(W*.07)} ${f1(Z*.5)}H${f1(W*.93)}" stroke="#fff" stroke-width="${f1(s*.03)}"/>`;
  return {g:csh(U,V*3)+box(U,V,Z,0,['#f6f8fa','#ffffff','#c4ccd2'],{lf}),top:-(U+V)*ISO-Z}}
 if(n.t!=='cmp')return DEV_C2(n,s);
 const w=s*1.12,h=w*.68,z0=s*.1,y0=-z0-h,x0=-w/2,dx=s*.05,dy=-s*.035,m=s*.045,ok=n.tag==='o';
 const img=`<image x="${f1(x0+m)}" y="${f1(y0+m)}" width="${f1(w-2*m)}" height="${f1(h-2*m)}" preserveAspectRatio="none" href="data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 90 60" width="360" height="240" preserveAspectRatio="xMidYMid slice">${CMP(n)}</svg>`)}"/>`;
 const r=s*.085,bx=x0+s*.02,by=y0+s*.02,mark=ok?`M${f1(bx-r*.45)} ${f1(by)}l${f1(r*.32)} ${f1(r*.34)}l${f1(r*.6)} ${f1(-r*.66)}`:`M${f1(bx-r*.38)} ${f1(by-r*.38)}l${f1(r*.76)} ${f1(r*.76)}M${f1(bx+r*.38)} ${f1(by-r*.38)}l${f1(-r*.76)} ${f1(r*.76)}`;
 const g=csh(s*.3,s*.14)+box(s*.26,s*.05,s*.03,0,DARK)+box(s*.05,s*.03,z0+s*.02,s*.03,DARK)+
  `<path class="ol" d="M${f1(x0)} ${f1(y0)}l${f1(dx)} ${f1(dy)}h${f1(w)}v${f1(h)}l${f1(-dx)} ${f1(-dy)}Z" fill="#2b3036"/>`+
  `<rect class="ol" x="${f1(x0)}" y="${f1(y0)}" width="${f1(w)}" height="${f1(h)}" rx="2" fill="#f7f4ee"/>`+img+
  `<rect x="${f1(x0+m)}" y="${f1(y0+m)}" width="${f1(w-2*m)}" height="${f1(h-2*m)}" fill="none" stroke="#2b3036" stroke-width="1"/>`+
  (n.tag?`<circle class="ol" cx="${f1(bx)}" cy="${f1(by)}" r="${f1(r)}" fill="${ok?'#2ee58a':'#ff6b6b'}"/><path d="${mark}" fill="none" stroke="#0b1117" stroke-width="${f1(s*.028)}" stroke-linecap="round" stroke-linejoin="round"/>`:'');
 return {g,top:y0+dy-r*.4}};
"""

# Every practical lesson: background + subject -> phone -> one Before / After photo pair per step.
PAIRS = r"""
const B=['b1','b2','b3','b4','b5','b6','b7'],A=['a1','a2','a3','a4','a5','a6','a7'];
const put=o=>{const r={bg:o.bg,subj:o.subj,phone:o.phone};B.forEach(i=>r[i]=o.B);A.forEach(i=>r[i]=o.A);return r};
const LAND=put({bg:[0,.08],subj:[0,.92],phone:[.4,.5],B:[1,.08],A:[1,.92]});
const PORT=put({bg:[.1,0],subj:[.9,0],phone:[.5,.34],B:[.1,1],A:[.9,1]});
const ZONES=[];
const ALL=[['bg','phone'],['subj','phone'],...B.map(p=>['phone',p]),...A.map(p=>['phone',p])];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const BASE=['bg','subj','phone'];
const pair=i=>({show:[...BASE,B[i],A[i]],e:act(['bg','phone'],['subj','phone'],['phone',B[i]],['phone',A[i]])});
"""

COMPOSITION = PRACTICE_ICONS + r"""
const SCALE=.8;
const NODES={bg:{t:'tree',l:'배경',e:'Background',tile:'g',d:'미나 뒤에 보이는 모든 것. 나무, 전봇대, 길, 하늘까지 사진에 함께 찍힌다.',de:'Everything behind Mina: trees, poles, roads and sky all end up in the photo.'},
 subj:{t:'per',l:'친구 미나',e:'Mina',tile:'a',d:'이 레슨에서 찍는 친구. 어디에, 얼마나 크게 둘지가 구도다.',de:'The friend we photograph in this lesson. Where and how big she sits in the frame is the composition.'},
 phone:{t:'ph',l:'스마트폰',e:'Phone camera',tile:'w',d:'설정은 그대로 두고, 서는 자리와 높이, 화면 속 위치만 바꿔 본다.',de:'We keep the settings the same and change only where we stand, how high, and where things sit on screen.'},
 b1:{t:'cmp',tag:'x',x:45,l:'고치기 전',e:'Before',tile:'b',d:'미나가 한가운데 서 있다. 무난하지만 밋밋하다.',de:'Mina stands dead center. Safe, but flat.'},
 a1:{t:'cmp',tag:'o',x:60,gz:-1,grid:1,l:'고친 뒤',e:'After',tile:'b',d:'미나를 오른쪽 1/3 선에 두고, 바라보는 왼쪽에 여백을 남겼다.',de:'Mina on the right third line, with space left on the side she looks toward.'},
 b2:{t:'cmp',tag:'x',sea:1,hz:30,tilt:-6,sub:'none',sx2:45,sy2:13,l:'고치기 전',e:'Before',tile:'b',d:'바다 수평선이 기울었고 화면을 반으로 가른다.',de:'The sea horizon is tilted and cuts the frame in half.'},
 a2:{t:'cmp',tag:'o',sea:1,hz:40,sub:'none',sx2:60,sy2:20,grid:1,l:'고친 뒤',e:'After',tile:'b',d:'수평선을 똑바로, 아래 1/3 선에 맞췄다. 해는 교차점에 있다.',de:'The horizon is level and sits on the lower third line, with the sun on an intersection.'},
 b3:{t:'cmp',tag:'x',x:45,pole:1,clutter:1,l:'고치기 전',e:'Before',tile:'b',d:'전봇대가 미나 머리에서 솟아 있고 간판, 쓰레기통, 차가 눈을 끈다.',de:'A pole sprouts from Mina’s head, and a sign, a bin and a car pull the eye away.'},
 a3:{t:'cmp',tag:'o',x:38,k:1.1,l:'고친 뒤',e:'After',tile:'b',d:'한 걸음 옆으로 옮겨 배경에 하늘과 산만 남겼다.',de:'One step to the side leaves only sky and hills behind her.'},
 b4:{t:'cmp',tag:'x',x:62,fy:46,k:.5,l:'고치기 전',e:'Before',tile:'b',d:'넓은 풀밭에 미나가 작게 서 있어 어디를 봐야 할지 모르겠다.',de:'Mina stands small in a wide field, so the eye doesn’t know where to go.'},
 a4:{t:'cmp',tag:'o',road:1,vx:60,x:60,fy:43,k:.42,l:'고친 뒤',e:'After',tile:'b',d:'길과 가로수가 미나 쪽으로 모여 시선을 데려간다.',de:'The road and trees converge on Mina and lead the eye to her.'},
 b5:{t:'cmp',tag:'x',x:45,k:.9,l:'고치기 전',e:'Before',tile:'b',d:'평범한 풍경 속 미나. 틀림은 없지만 기억에 남지 않는다.',de:'Mina in an ordinary scene. Nothing wrong, but nothing memorable.'},
 a5:{t:'cmp',tag:'o',x:45,k:.9,frame:'door',l:'고친 뒤',e:'After',tile:'b',d:'아치형 문을 액자처럼 앞에 두고 그 안의 미나를 찍었다.',de:'An arched doorway in front works as a frame around Mina.'},
 b6:{t:'cmp',tag:'x',view:'high',hz:-10,mt:false,sun:false,x:45,fy:50,k:.85,l:'고치기 전',e:'Before',tile:'b',d:'선 채로 내려 찍어 미나가 작고 짧아 보이고 바닥만 보인다.',de:'Shot from standing height looking down: Mina looks small and short, with only ground behind.'},
 a6:{t:'cmp',tag:'o',view:'low',hz:52,x:45,fy:62,k:1.25,l:'고친 뒤',e:'After',tile:'b',d:'무릎을 굽혀 낮은 곳에서 찍어 미나가 길어 보이고 배경이 하늘이 됐다.',de:'Shot low from bent knees: Mina looks taller and the sky becomes the background.'},
 b7:{t:'cmp',tag:'x',x:45,fy:46,k:.38,l:'고치기 전',e:'Before',tile:'b',d:'멀리서 찍어 미나가 작고, 표정이 보이지 않는다.',de:'Shot from far away: Mina is tiny and her face can’t be read.'},
 a7:{t:'cmp',tag:'o',x:56,fy:76,k:2,grid:1,l:'고친 뒤',e:'After',tile:'b',d:'세 걸음 다가가 상반신으로 화면을 채웠다. 눈은 위쪽 1/3 선에 있다.',de:'Three steps closer, her upper body fills the frame, with her eyes near the upper third line.'}};
""" + PAIRS + r"""
const STEPS=[
{t:'한가운데를 벗어난다: 삼분할',te:'Off center: the rule of thirds',se:'Turn on the grid and put the subject on a third line, with room on the side it looks toward.',s:'격자를 켜고 피사체를 1/3 선 위에 둔다. 바라보는 쪽에는 여백을 남긴다.',...pair(0),
 m:['삼분할','격자 켜고 1/3 선에','균형 · 이야기가 생김','가운데는 피한다'],
 ps:{phone:'Grid on',b1:'Centered: flat',a1:'On the third line'},
 x:'이 레슨은 스마트폰 설정은 그대로 두고, 친구 미나를 어디에 어떻게 넣을지만 바꿔 봅니다. 사진 속에 무엇을 어디에 둘지 정하는 것을 구도라고 합니다. 가장 먼저 쓸 방법은 삼분할입니다. 화면을 가로세로 3등분하는 선을 긋고, 피사체를 한가운데가 아니라 선이나 선이 만나는 점 위에 둡니다. 카메라 설정에서 "격자"를 켜면 이 선이 화면에 보입니다. 미나가 왼쪽을 바라본다면 오른쪽 선에 세워, 바라보는 쪽에 빈 공간을 남깁니다.',
 k:'한가운데에 두면 안정적이지만 사진이 멈춰 보입니다. 1/3 지점으로 옮기면 나머지 공간이 미나의 시선과 이야기를 담는 자리가 됩니다. 정면을 보는 증명사진이나 대칭이 멋진 건물은 일부러 가운데에 둬도 좋습니다.',
 xe:'In this lesson we keep the phone’s settings the same and only change where and how we place our friend Mina. Deciding what goes where in a photo is called composition. The first tool is the rule of thirds. Imagine lines that split the frame into thirds both ways, and put the subject on a line or where two lines cross, not in the dead center. Turn on “Grid” in the camera settings and these lines appear on screen. If Mina looks left, stand her on the right line so there is open space on the side she looks toward.',
 ke:'The center feels safe, but the photo looks frozen. Move her to a third and the rest of the frame holds her gaze and her story. A straight-on ID photo or a beautifully symmetric building can still go dead center on purpose.',
 f:[{n:['subj','Mina in the park']},['subj','phone','Light'],{n:['phone','Subject centered']},['phone','b1','Before'],{n:['b1','Flat, static']},{n:['phone','Grid on · move to 1/3']},['phone','a1','After','push'],{n:['a1','Room to look into']}]},
{t:'수평선은 똑바로, 1/3 높이에',te:'Level horizon, on a third',se:'A tilted horizon makes the whole world look like it is sliding. Level it and put it on the upper or lower third.',s:'기운 수평선은 세상이 미끄러지는 것처럼 보이게 한다. 수평을 맞추고 위나 아래 1/3 선에 둔다.',...pair(1),
 m:['수평선','수평 맞추고 1/3 높이','안정감 · 주인공이 분명','하늘 2 : 땅 1, 또는 반대'],
 ps:{phone:'Level: 0°',b2:'Tilted 6°, split in half',a2:'Level, lower third'},
 x:'바다나 들판을 찍을 때 수평선이 조금만 기울어도 사진 전체가 쏟아질 것처럼 불안해 보입니다. 아이폰은 격자를 켜면 화면 가운데에 수평계가 나타나고, 갤럭시도 카메라 설정에서 수평 안내선을 켤 수 있습니다. 수평을 맞춘 다음에는 수평선을 화면 한가운데가 아니라 위나 아래 1/3 선에 둡니다. 하늘이 멋진 날에는 하늘을 2/3로, 바다나 땅이 멋진 날에는 그쪽을 2/3로 넣습니다.',
 k:'수평선이 가운데를 지나면 하늘과 땅이 같은 몫을 차지해 무엇을 보여 주려는지 흐려집니다. 찍은 뒤라도 사진 앱의 "자르기 · 회전"으로 기울기를 고칠 수 있습니다.',
 xe:'When you shoot the sea or a field, even a slightly tilted horizon makes the whole photo look like it is about to spill. On an iPhone, turning on the grid also shows a level in the middle of the screen, and Galaxy phones can turn on a level guide in camera settings. Once it is level, put the horizon on the upper or lower third line, not across the middle. On a day with great sky, give the sky two thirds; when the sea or land is the star, give that two thirds.',
 ke:'A horizon across the middle gives sky and ground equal shares, so it is unclear what the photo is about. Even after shooting, “Crop · Rotate” in the photos app can fix a tilt.',
 f:[{n:['bg','Sea and sky']},['bg','phone','Light'],{n:['phone','Horizon tilted 6°']},['phone','b2','Before'],{n:['b2','Sliding, split in half']},{n:['phone','Level · lower third']},['phone','a2','After','push'],{n:['a2','Calm, sky is the star']}]},
{t:'찍기 전에 배경을 본다',te:'Check the background first',se:'A pole growing out of a head or a bright sign behind ruins the shot. Move one step and the background changes.',s:'머리 위로 솟은 전봇대나 눈에 띄는 간판이 사진을 망친다. 한 걸음만 옮겨도 배경이 바뀐다.',...pair(2),
 m:['배경 정리','한 걸음 옆으로','주인공만 남음','머리 뒤를 확인'],
 ps:{bg:'Pole · sign · car',b3:'Pole from her head',a3:'Clean sky behind'},
 x:'사람은 찍을 때 주인공만 보지만, 사진에는 뒤에 있는 것까지 똑같이 찍힙니다. 미나 머리 바로 뒤에 전봇대가 있으면 사진에서는 머리에서 기둥이 솟은 것처럼 보입니다. 빨간 간판이나 노란 차처럼 밝고 진한 색도 시선을 빼앗습니다. 셔터를 누르기 전에 화면 가장자리와 미나 머리 뒤를 한 번 훑어보세요. 내가 한 걸음 옆으로 가거나 미나를 조금 옮기면, 뒤에 보이는 것이 크게 달라집니다.',
 k:'카메라와 피사체 사이 거리는 그대로 두고 옆으로만 움직여도 배경이 바뀝니다. 사진에서 무엇을 빼는 것도 구도입니다.',
 xe:'When we take a photo we look only at the subject, but everything behind gets recorded just as clearly. A pole right behind Mina’s head looks like a post growing out of it. Bright, strong colors such as a red sign or a yellow car also steal attention. Before you press the shutter, scan the edges of the frame and the space behind Mina’s head. Take one step to the side, or move Mina a little, and what shows up behind her changes a lot.',
 ke:'Keep the same distance and simply move sideways, and the background changes. Leaving things out is part of composition too.',
 f:[{n:['bg','Pole · sign · car']},['bg','phone','In the frame too'],['subj','phone','Light'],['phone','b3','Before'],{n:['b3','Pole from her head']},{n:['phone','One step left']},['phone','a3','After','push'],{n:['a3','Only Mina stands out']}]},
{t:'선으로 시선을 데려간다',te:'Leading lines',se:'Roads, rails and rows of trees pull the eye along. Let them run toward your subject.',s:'길, 난간, 가로수처럼 이어지는 선은 시선을 끌고 간다. 그 선이 피사체로 모이게 찍는다.',...pair(3),
 m:['리딩 라인','선이 피사체로 모이게','깊이감 · 시선 집중','길 끝에 주인공'],
 ps:{bg:'Road + tree rows',b4:'Lost in a field',a4:'Lines meet at Mina'},
 x:'사진을 보는 사람의 눈은 선을 따라 움직입니다. 길, 계단, 난간, 기찻길, 줄지은 가로수처럼 이어지는 선을 리딩 라인이라고 합니다. 이 선이 화면 아래쪽에서 시작해 미나가 선 곳으로 모이게 자리를 잡으면, 보는 사람의 눈이 저절로 미나에게 도착합니다. 멀어질수록 선이 좁아지니 사진에 깊이감도 생깁니다. 길 한가운데에 서서 낮게 찍으면 선이 더 길고 힘 있게 보입니다.',
 k:'아무것도 없는 넓은 풀밭에 작게 선 사람은 찾기 어렵습니다. 같은 크기라도 선이 가리키면 바로 눈에 들어옵니다.',
 xe:'A viewer’s eye travels along lines. Continuous lines such as roads, stairs, railings, train tracks and rows of trees are called leading lines. Position yourself so they start at the bottom of the frame and converge where Mina stands, and the viewer’s eye arrives at her on its own. Lines narrow as they recede, so the photo also gains depth. Stand in the middle of the path and shoot low to make the lines longer and stronger.',
 ke:'A small figure in an empty field is hard to find. At the same size, a figure that lines point to is seen at once.',
 f:[{n:['bg','Road with trees']},['bg','phone','Lines'],['subj','phone','Light'],['phone','b4','Before'],{n:['b4','Where to look?']},{n:['phone','Stand in the road']},['phone','a4','After','push'],{n:['a4','Lines lead to Mina']}]},
{t:'액자 안에 넣는다',te:'Frame within a frame',se:'Shoot through a doorway, window or branches so they frame the subject.',s:'문, 창문, 나뭇가지 사이로 찍어 피사체를 둘러싸는 액자를 만든다.',...pair(4),
 m:['프레임 속 프레임','문 · 창 · 가지 사이로','시선이 안으로 모임','앞에 액자를 둔다'],
 ps:{bg:'Arched doorway',b5:'Ordinary',a5:'Framed by the door'},
 x:'사진 안에 또 하나의 테두리를 두는 방법을 프레임 속 프레임이라고 합니다. 아치형 문, 창틀, 터널 입구, 양쪽으로 늘어진 나뭇가지처럼 가운데가 뚫린 것을 찾아 그 너머의 미나를 찍습니다. 앞쪽 테두리가 미나를 감싸면서 시선이 안쪽으로 모이고, 앞과 뒤가 생겨 깊이도 느껴집니다. 테두리는 어둡거나 흐려도 괜찮습니다. 초점은 미나에게 맞춥니다.',
 k:'카페 창가, 골목 끝, 꽃 사이처럼 일상에도 액자는 많습니다. 테두리가 미나보다 눈에 띄면 오히려 방해가 되니, 단순한 것을 고릅니다.',
 xe:'Putting a second border inside the photo is called a frame within a frame. Look for something with an opening, such as an arched doorway, a window frame, a tunnel mouth or branches hanging on both sides, and shoot Mina through it. The border wraps around her, pulling the eye inward, and having a near and a far layer adds depth. It is fine for the border to be dark or blurry; keep the focus on Mina.',
 ke:'Everyday life is full of frames: a café window, the end of an alley, a gap between flowers. If the border is louder than Mina it gets in the way, so pick a simple one.',
 f:[{n:['bg','Arched doorway']},['subj','phone','Light'],['phone','b5','Before'],{n:['b5','Nothing wrong, forgettable']},{n:['phone','Step back, shoot through']},['bg','phone','Frame'],['phone','a5','After','push'],{n:['a5','Eye pulled inward']}]},
{t:'높이를 바꿔 찍는다',te:'Change your height',se:'Shooting down makes people small; shooting from low makes them taller and puts sky behind them.',s:'위에서 내려 찍으면 작고 짧아 보이고, 낮은 곳에서 올려 찍으면 길어 보이고 배경이 하늘이 된다.',...pair(5),
 m:['앵글','무릎 굽혀 낮게','키가 커 보임 · 배경 정리','아이와 반려동물은 눈높이'],
 ps:{phone:'From knee height',b6:'Looking down: short',a6:'Low: tall, sky behind'},
 x:'대부분의 사진은 선 채로 눈높이에서 찍힙니다. 카메라 높이와 방향, 곧 앵글만 바꿔도 같은 사람이 다르게 보입니다. 위에서 내려다보며 찍으면 미나가 작고 다리가 짧아 보이며, 배경은 바닥으로 채워집니다. 무릎을 굽혀 허리 높이쯤에서 살짝 올려 찍으면 다리가 길어 보이고, 뒤가 하늘로 바뀌어 배경도 깔끔해집니다. 아이나 반려동물은 그들의 눈높이까지 내려가 찍어야 표정이 살아납니다.',
 k:'너무 낮은 곳에서 얼굴 가까이 찍으면 턱과 콧구멍이 커 보입니다. 전신은 낮게, 얼굴은 눈높이나 살짝 위에서 찍습니다.',
 xe:'Most photos are taken standing up, from eye level. Change only the camera’s height and direction, the angle, and the same person looks different. Shoot down from above and Mina looks small with short legs, and the background fills with ground. Bend your knees, shoot from about waist height tilted slightly up, and her legs look longer while the background turns to sky and gets cleaner. With children and pets, get down to their eye level and their expressions come alive.',
 ke:'Too low and too close to a face makes the chin and nostrils look big. Shoot full-body photos low, and faces at eye level or slightly above.',
 f:[['subj','phone','Light'],{n:['phone','Standing, looking down']},['phone','b6','Before'],{n:['b6','Small, short legs']},{n:['phone','Bend knees, tilt up']},['phone','a6','After','push'],{n:['a6','Taller, sky behind']}]},
{t:'한 걸음 더 다가간다',te:'Get closer, fill the frame',se:'If your subject is tiny, walk closer instead of zooming, until it fills the frame.',s:'피사체가 작게 나왔다면 줌보다 발로 다가가 화면을 채운다.',...pair(6),
 m:['화면 채우기','세 걸음 다가가기','표정 · 디테일이 보임','주인공이 반 이상'],
 ps:{phone:'3 steps closer',b7:'Tiny in the frame',a7:'Fills the frame'},
 x:'처음 찍은 사진이 심심하다면 대개 너무 멀리서 찍은 것입니다. 미나가 화면의 한 귀퉁이에 작게 있으면 표정도 옷도 보이지 않습니다. 발로 세 걸음 다가가 상반신이 화면을 채우게 찍어 보세요. 이때 눈을 위쪽 1/3 선 근처에 두면 자연스럽습니다. 스마트폰의 디지털 줌은 사진을 잘라 키우는 것이라 화질이 떨어지니, 다가갈 수 있다면 다가가는 쪽이 좋습니다. 망원 렌즈가 있다면 2배, 3배 버튼은 화질 손실 없이 쓸 수 있습니다.',
 k:'인물 사진에서 팔꿈치, 무릎, 발목처럼 관절에서 화면이 잘리면 어색해 보입니다. 가슴이나 허리, 허벅지 중간에서 자릅니다. 세로로 찍으면 사람을 더 크게 담을 수 있습니다.',
 xe:'If your first shot feels dull, you were probably too far away. When Mina is small in a corner of the frame, you can’t see her expression or her clothes. Walk three steps closer and let her upper body fill the frame. Keeping her eyes near the upper third line looks natural. A phone’s digital zoom crops and enlarges the photo and loses quality, so if you can walk closer, do. If your phone has a telephoto lens, its 2× or 3× button keeps full quality.',
 ke:'In portraits, cutting the frame at a joint such as an elbow, knee or ankle looks awkward. Cut at the chest, waist or mid-thigh instead. Shooting vertically lets a person fill more of the frame.',
 f:[['subj','phone','Light'],{n:['phone','From 8 m away']},['phone','b7','Before'],{n:['b7','Face can’t be read']},{n:['phone','3 steps closer']},['phone','a7','After','push'],{n:['a7','Eyes on the upper third']}]}];
const MLAB=['방법','이렇게 해 보세요','좋아지는 점','한 줄 요약'];
""" + _SPACE2

PORTRAIT = PRACTICE_ICONS + r"""
const SCALE=.8;
const NODES={bg:{t:'tree',l:'배경과 빛',e:'Surroundings',tile:'g',d:'해, 그늘, 창문, 그리고 미나 뒤의 풍경. 인물 사진의 절반은 빛과 배경이 정한다.',de:'The sun, shade, windows and whatever is behind Mina. Light and background make half of a portrait.'},
 subj:{t:'per',l:'친구 미나',e:'Mina',tile:'a',d:'이 레슨에서 찍는 친구. 얼굴과 표정이 잘 보이게 찍는 것이 목표다.',de:'The friend we photograph. The goal is a face and expression that read clearly.'},
 phone:{t:'ph',l:'스마트폰',e:'Phone camera',tile:'w',d:'인물 모드, 노출 조절, 연사처럼 스마트폰에 이미 있는 기능을 쓴다.',de:'We use features the phone already has: Portrait mode, exposure control and burst.'},
 b1:{t:'cmp',tag:'x',sky:'pale',sy2:7,harsh:1,l:'고치기 전',e:'Before',tile:'b',d:'한낮 햇빛 아래. 눈 밑과 코 밑에 진한 그림자가 생기고 눈을 찡그린다.',de:'Under the midday sun: dark shadows under the eyes and nose, and squinting.'},
 a1:{t:'cmp',tag:'o',sun:false,warm:.06,l:'고친 뒤',e:'After',tile:'b',d:'나무 그늘로 옮겨 빛이 고르고 부드럽다.',de:'Moved into tree shade: the light is even and soft.'},
 b2:{t:'cmp',tag:'x',sx2:46,sy2:13,sd:.78,l:'고치기 전',e:'Before',tile:'b',d:'해를 등진 역광. 하늘은 예쁜데 얼굴이 검게 나왔다.',de:'Backlit by the sun: the sky looks nice but the face came out dark.'},
 a2:{t:'cmp',tag:'o',sx2:46,sy2:13,blown:.5,l:'고친 뒤',e:'After',tile:'b',d:'얼굴을 눌러 초점과 밝기를 맞추고 밝기를 올렸다. 하늘은 조금 하얘졌다.',de:'Tapped the face to set focus and brightness, then raised it. The sky got a little whiter.'},
 b3:{t:'cmp',tag:'x',clutter:1,k:1.2,fy:58,l:'고치기 전',e:'Before',tile:'b',d:'일반 사진 모드. 뒤의 간판과 차가 또렷해서 시선이 흩어진다.',de:'Normal photo mode: the sign and car behind are sharp and pull the eye away.'},
 a3:{t:'cmp',tag:'o',clutter:1,bb:2.4,k:1.2,fy:58,l:'고친 뒤',e:'After',tile:'b',d:'인물 모드로 배경이 흐려져 미나만 또렷하다.',de:'Portrait mode blurs the background, so only Mina is sharp.'},
 b4:{t:'cmp',tag:'x',head:1.5,k:1.15,fy:66,mtk:.6,l:'고치기 전',e:'Before',tile:'b',d:'0.5배 광각으로 얼굴 가까이에서 찍어 얼굴이 커지고 몸이 작아 보인다.',de:'Shot close with the 0.5× wide lens: the face looks big and the body small.'},
 a4:{t:'cmp',tag:'o',k:1.15,fy:66,mtk:1.6,l:'고친 뒤',e:'After',tile:'b',d:'두 걸음 물러나 2배로 찍어 비율이 자연스럽고 산이 커 보인다.',de:'Two steps back at 2×: natural proportions, and the hills look bigger.'},
 b5:{t:'cmp',tag:'x',blink:1,k:1.3,fy:62,l:'고치기 전',e:'Before',tile:'b',d:'한 장만 찍었더니 눈을 감은 순간이 찍혔다.',de:'Only one shot, and it caught a blink.'},
 a5:{t:'cmp',tag:'o',smile:1,k:1.3,fy:62,l:'고친 뒤',e:'After',tile:'b',d:'연사로 여러 장을 찍고 웃는 한 장을 골랐다.',de:'A burst of shots, then picked the one with a smile.'},
 b6:{t:'cmp',tag:'x',ppl:[{x:3,fy:56,k:.72,c:'#e5484d'},{x:24,fy:56,k:.72},{x:45,fy:56,k:.72,c:'#2f9e63',blink:1},{x:66,fy:56,k:.72,c:'#7c5cff'},{x:89,fy:56,k:.72,c:'#e09a1a'}],l:'고치기 전',e:'Before',tile:'b',d:'다섯 명이 한 줄로 멀리 떨어져 서서 양 끝 사람이 잘렸다.',de:'Five people in one spread-out row, with the people at both ends cut off.'},
 a6:{t:'cmp',tag:'o',ppl:[{x:32,fy:49,k:.74,c:'#e5484d',smile:1},{x:45,fy:48,k:.76,smile:1},{x:58,fy:49,k:.74,c:'#7c5cff',smile:1},{x:38.5,fy:58,k:.76,c:'#2f9e63',smile:1},{x:51.5,fy:58,k:.76,c:'#e09a1a',smile:1}],l:'고친 뒤',e:'After',tile:'b',d:'두 줄로 가까이 모이고, 화면 가장자리에 여유를 남겼다.',de:'Packed close in two rows, with room left at the edges of the frame.'},
 b7:{t:'cmp',tag:'x',scene:'room',flash:1,k:1.25,fy:64,l:'고치기 전',e:'Before',tile:'b',d:'어두운 방에서 플래시를 터뜨려 얼굴은 번들거리고 뒤는 새까맣다.',de:'Flash in a dark room: a shiny face and a pitch-black background.'},
 a7:{t:'cmp',tag:'o',scene:'room',win:1,half:1,k:1.25,fy:64,x:50,l:'고친 뒤',e:'After',tile:'b',d:'플래시를 끄고 창가로 옮겨 옆에서 오는 빛이 얼굴에 입체감을 준다.',de:'Flash off and moved to the window: side light gives the face shape.'}};
""" + PAIRS + r"""
const STEPS=[
{t:'한낮 햇빛보다 그늘',te:'Shade beats midday sun',se:'Harsh noon sun casts dark shadows under the eyes. Move into open shade for soft, even light.',s:'한낮의 강한 햇빛은 눈 밑에 진한 그림자를 만든다. 그늘로 들어가면 빛이 부드럽고 고르다.',...pair(0),
 m:['빛 고르기','그늘로 두 걸음','부드러운 피부 · 편한 눈','정오엔 그늘'],
 ps:{bg:'Noon sun overhead',b1:'Squinting, hard shadows',a1:'Soft, even light'},
 x:'인물 사진에서 가장 먼저 볼 것은 빛입니다. 한낮의 해는 머리 바로 위에서 내리쬐어 눈썹 아래와 코 밑에 진한 그림자를 만들고, 눈이 부셔 표정도 찡그려집니다. 이럴 때는 나무 그늘, 건물 그늘처럼 해는 가려지고 주변은 밝은 곳으로 옮기세요. 그늘 속의 빛은 하늘 전체에서 고르게 오기 때문에 얼굴이 부드럽게 찍힙니다. 해가 낮은 아침과 저녁, 특히 해 지기 전 골든 아워에는 햇빛 그대로도 따뜻하고 예쁩니다.',
 k:'그늘의 경계, 곧 그늘 안쪽이지만 밝은 쪽을 바라보는 자리가 가장 좋습니다. 그늘 깊숙이 들어가면 너무 어둡고 푸르게 나옵니다.',
 xe:'The first thing to look at in a portrait is the light. The midday sun beats down from straight overhead, casting dark shadows under the brows and nose, and the glare makes people squint. Move to tree shade or the shade of a building, where the sun is blocked but the surroundings are bright. Light in shade comes evenly from the whole sky, so faces come out soft. In the morning and evening, when the sun is low, and especially at golden hour before sunset, direct sunlight is warm and flattering.',
 ke:'The best spot is at the edge of the shade: just inside it, facing the bright side. Go too deep into the shade and the photo turns dark and blue.',
 f:[{n:['bg','Noon sun overhead']},['bg','subj','Hard light'],{n:['subj','Squinting']},['subj','phone','Light'],['phone','b1','Before'],{n:['b1','Shadows under the eyes']},{n:['subj','Into the shade']},['subj','phone','Soft light','push'],['phone','a1','After','push'],{n:['a1','Soft, even face']}]},
{t:'역광이면 얼굴을 눌러 밝게',te:'Backlit? Tap the face, brighten',se:'With the sun behind your friend the phone exposes for the sky. Tap the face and slide brightness up.',s:'해가 친구 뒤에 있으면 폰은 하늘에 맞춰 밝기를 정한다. 얼굴을 누르고 밝기를 올린다.',...pair(1),
 m:['역광','얼굴 탭 → 밝기 ↑','얼굴이 살아남','밝기는 얼굴 기준'],
 ps:{phone:'Tap face · ☀ +1',b2:'Face too dark',a2:'Face bright'},
 x:'해가 친구 뒤에 있는 역광에서는 머리카락이 반짝여 분위기가 좋지만, 스마트폰은 밝은 하늘에 맞춰 밝기를 정해서 얼굴이 검게 나옵니다. 화면에서 미나의 얼굴을 한 번 누르면 초점과 밝기가 얼굴 기준으로 바뀝니다. 그래도 어두우면 옆에 나오는 해 모양 막대를 위로 밀어 밝기를 올리세요. 하늘이 조금 하얘지더라도 사람 사진에서는 얼굴이 먼저입니다. 길게 누르면 초점과 밝기가 고정되어 구도를 바꿔도 유지됩니다.',
 k:'흰 종이나 흰 벽 앞에 서면 빛이 얼굴로 되돌아와 그림자가 옅어집니다. 반사판이 없을 때 쓰기 좋은 방법입니다.',
 xe:'With the sun behind your friend, backlight makes the hair glow and sets a nice mood, but the phone sets brightness for the bright sky and the face comes out dark. Tap Mina’s face on screen once and focus and brightness switch to her face. If it is still dark, slide the sun-shaped bar beside it up. The sky may turn a little whiter, but in a photo of a person the face comes first. A long press locks focus and brightness so they stay put while you reframe.',
 ke:'Standing near white paper or a white wall bounces light back onto the face and lightens the shadows. It is a handy trick when you have no reflector.',
 f:[{n:['bg','Sun behind Mina']},['bg','subj','Backlight'],['subj','phone','Light'],{n:['phone','Exposes for the sky']},['phone','b2','Before'],{n:['b2','Dark face']},{n:['phone','Tap face · slide ☀ up']},['phone','a2','After','push'],{n:['a2','Face bright, hair glows']}]},
{t:'인물 모드로 배경을 흐리게',te:'Blur the background with Portrait mode',se:'Portrait mode estimates depth and blurs what is behind your subject, so busy backgrounds fade away.',s:'인물 모드는 거리를 계산해 피사체 뒤를 흐리게 만든다. 어수선한 배경이 사라진다.',...pair(2),
 m:['인물 모드','인물 모드 · 1–2.5 m','주인공만 또렷','배경은 흐리게'],
 ps:{phone:'Portrait mode',b3:'Busy background',a3:'Background blurred'},
 x:'큰 카메라는 조리개를 열어 배경을 흐리게 만들지만, 스마트폰은 센서가 작아 배경이 잘 흐려지지 않습니다. 그래서 인물 모드는 렌즈 두 개나 깊이 센서로 거리를 계산하고, 사람으로 판단한 부분만 남긴 채 뒤를 소프트웨어로 흐립니다. 화면에 "자연광"이나 "인물 모드" 표시가 노랗게 뜨는 거리(보통 1–2.5 m)에서 찍으세요. 찍은 뒤에도 사진 앱에서 흐림 정도(f 값)를 바꾸거나 인물 모드를 끌 수 있습니다.',
 k:'머리카락 끝, 안경테, 손가락 사이처럼 경계가 복잡한 곳은 흐림이 어색하게 번질 수 있습니다. 배경이 피사체에서 멀수록 결과가 자연스럽습니다.',
 xe:'Big cameras blur the background by opening the aperture, but a phone’s sensor is small, so backgrounds don’t blur much. Portrait mode instead measures distance with two lenses or a depth sensor, keeps what it judges to be the person, and blurs the rest in software. Shoot from the distance where the on-screen “Natural Light” or “Portrait” label turns yellow, usually 1–2.5 m. Even afterwards, the photos app lets you change the blur amount (the f-number) or turn Portrait mode off.',
 ke:'Complicated edges such as stray hair, glasses frames and gaps between fingers can blur awkwardly. The farther the background is from the subject, the more natural the result.',
 f:[{n:['bg','Sign, car, bin']},['bg','phone','In the frame'],['subj','phone','Light'],['phone','b3','Before'],{n:['b3','Eye pulled away']},{n:['phone','Portrait mode on']},{n:['phone','Depth → blur behind']},['phone','a3','After','push'],{n:['a3','Only Mina is sharp']}]},
{t:'0.5배로 얼굴 가까이 찍지 않는다',te:'Don’t shoot faces close at 0.5×',se:'The ultra-wide lens up close makes noses and foreheads look big. Step back and use 1× to 3×.',s:'초광각을 얼굴 가까이 대면 코와 이마가 커 보인다. 물러나서 1–3배로 찍는다.',...pair(3),
 m:['렌즈 고르기','물러나서 2배','자연스러운 얼굴','얼굴은 2배'],
 ps:{phone:'0.5× → 2×',b4:'Big head, small body',a4:'Natural proportions'},
 x:'요즘 스마트폰에는 0.5배(초광각), 1배(기본), 2–5배(망원) 렌즈가 함께 있습니다. 넓게 담으려고 0.5배로 얼굴 가까이 다가가면, 카메라에 가까운 코와 이마는 크게, 먼 귀와 몸은 작게 찍힙니다. 이것을 원근 왜곡이라고 합니다. 인물은 두세 걸음 물러나 2배 정도로 찍으면 얼굴 비율이 자연스럽고, 뒤의 산이나 건물도 더 크게 당겨져 배경이 정돈됩니다.',
 k:'셀카의 얼굴이 실제와 달라 보이는 이유도 같습니다. 팔 길이만큼 가까이서 찍기 때문입니다. 셀카봉이나 타이머를 쓰면 더 멀리서 찍을 수 있습니다.',
 xe:'Phones now carry 0.5× (ultra-wide), 1× (main) and 2–5× (telephoto) lenses together. Get close to a face at 0.5× to fit more in, and the nose and forehead nearest the camera come out big while the ears and body farther away look small. This is perspective distortion. For people, step back two or three paces and shoot at about 2×: faces look natural, and hills or buildings behind are pulled in larger, so the background looks tidier.',
 ke:'This is also why selfies don’t look like you: they are taken from arm’s length. A selfie stick or the timer lets you shoot from farther away.',
 f:[['subj','phone','Light'],{n:['phone','0.5×, 30 cm away']},['phone','b4','Before'],{n:['b4','Big nose, small body']},{n:['phone','2 steps back · 2×']},['bg','phone','Hills pulled in'],['phone','a4','After','push'],{n:['a4','Natural face']}]},
{t:'연사로 찍고 한 장을 고른다',te:'Shoot a burst, pick the best',se:'People blink and expressions change in a split second. Take many and choose.',s:'눈 깜빡임과 표정은 순간마다 바뀐다. 여러 장 찍고 고른다.',...pair(4),
 m:['연사','셔터를 길게 · 옆으로 밀기','눈 뜬 웃는 얼굴','많이 찍고 고르기'],
 ps:{phone:'Burst: 10 shots',b5:'Eyes closed',a5:'Best smile picked'},
 x:'사람은 1분에 열다섯 번쯤 눈을 깜빡이고, 표정은 0.1초 사이에도 바뀝니다. 한 장만 찍으면 눈 감은 순간이 걸리기 쉽습니다. 아이폰은 셔터 버튼을 왼쪽으로 밀거나 설정에 따라 음량 버튼을 길게 눌러, 갤럭시는 셔터를 아래로 끌어 연사를 찍습니다. "라이브 포토"를 켜 두면 셔터 앞뒤 1.5초가 함께 저장되어 나중에 더 좋은 순간을 고를 수 있습니다.',
 k:'"하나, 둘, 셋" 하고 셋에 찍기보다, 셋 다음에 한 번 웃게 하고 그 웃음이 풀리는 순간까지 이어 찍으면 자연스러운 표정이 나옵니다.',
 xe:'People blink about fifteen times a minute, and expressions change within a tenth of a second. Take a single shot and you easily catch a blink. On an iPhone, slide the shutter button left (or hold a volume button, depending on settings); on a Galaxy, drag the shutter down to shoot a burst. With Live Photos on, the 1.5 seconds before and after the shutter are saved too, so you can choose a better moment later.',
 ke:'Rather than shooting exactly on “one, two, three,” make them laugh after three and keep shooting until the laugh fades. That is when natural expressions appear.',
 f:[['subj','phone','Light'],{n:['phone','One shot']},['phone','b5','Before'],{n:['b5','Caught a blink']},{n:['phone','Burst ×10']},['phone','a5','After','push'],{n:['a5','Picked the smile']}]},
{t:'단체 사진은 가까이, 두 줄로',te:'Groups: tight, in two rows',se:'A long single row gets cut at the edges and everyone ends up tiny. Pack in, use two rows, leave margins.',s:'한 줄로 길게 서면 양 끝이 잘리고 모두 작아진다. 가까이 모여 두 줄로 서고 가장자리를 비운다.',...pair(5),
 m:['단체 사진','두 줄 · 어깨 붙이기','모두 크게 · 안 잘림','가장자리는 0.5배 금지'],
 ps:{phone:'1×, 2 rows',b6:'Edges cut off',a6:'Everyone in, close'},
 x:'다섯 명을 한 줄로 세우면 옆으로 길어져서, 다 넣으려면 멀리서 찍어야 하고 모두 작아집니다. 키 큰 사람은 뒷줄, 작은 사람은 앞줄에 서서 뒷줄이 앞줄 사이로 얼굴을 내밀게 하면 화면이 꽉 찹니다. 어깨를 서로 붙여 빈틈을 없애고, 화면 양 끝에는 손가락 하나 정도 여유를 남기세요. 0.5배 광각은 화면 가장자리에 있는 사람의 얼굴을 옆으로 늘리므로 단체 사진에서는 1배로 찍습니다.',
 k:'타이머를 3초나 10초로 맞추고 폰을 고정하면 찍는 사람도 함께 나올 수 있습니다. 연사로 여러 장 찍으면 모두 눈 뜬 한 장을 고르기 쉽습니다.',
 xe:'Line five people up in a single row and the group gets wide, so you have to back away to fit everyone and they all end up small. Put taller people in the back row and shorter people in front, with the back row showing their faces between the front row, and the frame fills up. Have shoulders touch to close gaps, and leave about a finger’s width of space at each edge. The 0.5× wide lens stretches the faces of people near the edges, so shoot groups at 1×.',
 ke:'Set the timer to 3 or 10 seconds and prop up the phone so the photographer can join in. Shooting a burst makes it easier to find one where everyone’s eyes are open.',
 f:[['subj','phone','Five friends'],{n:['phone','One long row']},['phone','b6','Before'],{n:['b6','Ends cut, all tiny']},{n:['subj','Two rows, close']},['subj','phone','Light','push'],['phone','a6','After','push'],{n:['a6','Everyone fits, big']}]},
{t:'실내에서는 플래시 대신 창가',te:'Indoors: window, not flash',se:'The phone’s flash is small and head-on: shiny faces, black backgrounds. Window light from the side looks natural.',s:'폰 플래시는 작고 정면이라 얼굴이 번들거리고 뒤가 까매진다. 옆에서 오는 창빛이 자연스럽다.',...pair(6),
 m:['실내 빛','플래시 끄고 창가로','자연스러운 입체감','창을 옆에 두기'],
 ps:{bg:'Window light',b7:'Flash: flat, black bg',a7:'Side window light'},
 x:'어두운 실내에서 플래시를 켜면 렌즈 바로 옆의 작은 빛이 정면으로 터져서, 얼굴은 하얗게 번들거리고 빛이 닿지 않는 배경은 새까매집니다. 플래시를 끄고 창가로 자리를 옮겨, 창이 미나의 옆이나 비스듬한 앞에 오게 하세요. 창으로 들어오는 빛은 크고 부드러워서 얼굴 한쪽은 밝고 반대쪽은 살짝 어두운, 입체감 있는 사진이 됩니다. 창을 등지고 서면 역광이 되니 피합니다.',
 k:'어두워도 요즘 폰은 야간 모드가 여러 장을 합쳐 밝게 만들어 줍니다. 1–2초 동안 폰과 친구 모두 움직이지 않는 것이 중요합니다.',
 xe:'Turn on the flash in a dark room and a small light right next to the lens fires head-on: faces turn shiny white, and the background the light can’t reach goes pitch black. Turn the flash off and move to a window, with the window beside Mina or slightly in front of her at an angle. Window light is large and soft, so one side of the face is bright and the other a little darker, giving the photo depth. Avoid standing with your back to the window, which makes it backlight.',
 ke:'Even when it is dark, Night mode on today’s phones merges several frames into a bright photo. What matters is that both the phone and your friend stay still for a second or two.',
 f:[{n:['phone','Flash on']},['subj','phone','Light'],['phone','b7','Before'],{n:['b7','Shiny face, black room']},{n:['subj','Move by the window']},['bg','subj','Soft side light','push'],['subj','phone','Light'],['phone','a7','After','push'],{n:['a7','Natural, with depth']}]}];
const MLAB=['방법','이렇게 해 보세요','좋아지는 점','한 줄 요약'];
""" + _SPACE2


TRAVEL = PRACTICE_ICONS + r"""
const SCALE=.8;
const NODES={bg:{t:'scn',l:'풍경',e:'Scenery',tile:'g',d:'산, 바다, 하늘, 도시. 같은 풍경도 시간과 자리, 렌즈에 따라 다르게 찍힌다.',de:'Mountains, sea, sky and city. The same view looks different with time, position and lens.'},
 subj:{t:'per',l:'나 (여행자)',e:'Traveler',tile:'a',d:'풍경 속에 함께 찍히는 사람. 크기를 보여 주고 이야기를 만든다.',de:'The person in the scene. Shows scale and adds a story.'},
 phone:{t:'ph',l:'스마트폰',e:'Phone camera',tile:'w',d:'0.5배 광각, HDR, 야간 모드처럼 풍경에 쓸 기능이 들어 있다.',de:'It has features for scenery, such as the 0.5× wide lens, HDR and Night mode.'},
 b1:{t:'cmp',tag:'x',sky:'pale',sy2:7,sub:'none',l:'고치기 전',e:'Before',tile:'b',d:'한낮에 찍어 하늘이 희뿌옇고 산이 납작하다.',de:'Shot at midday: a hazy pale sky and flat-looking hills.'},
 a1:{t:'cmp',tag:'o',sky:'sunset',sub:'none',warm:.08,l:'고친 뒤',e:'After',tile:'b',d:'해 지기 30분 전에 다시 와서 하늘과 땅이 따뜻하게 물들었다.',de:'Came back 30 minutes before sunset: sky and land glow warm.'},
 b2:{t:'cmp',tag:'x',sub:'none',hz:36,l:'고치기 전',e:'Before',tile:'b',d:'산과 하늘만 있어 깊이가 없다.',de:'Only hills and sky, so there is no depth.'},
 a2:{t:'cmp',tag:'o',sub:'none',hz:36,fg:1,l:'고친 뒤',e:'After',tile:'b',d:'자세를 낮춰 앞쪽 꽃을 함께 넣어 앞, 중간, 뒤가 생겼다.',de:'Crouched to include flowers in front: now there is a near, middle and far.'},
 b3:{t:'cmp',tag:'x',sea:1,hz:30,sub:'none',sx2:60,sy2:14,l:'고치기 전',e:'Before',tile:'b',d:'넓은 바다만 찍어 얼마나 큰지 알기 어렵다.',de:'Just the open sea, so it is hard to tell how big it is.'},
 a3:{t:'cmp',tag:'o',sea:1,hz:30,x:60,fy:52,k:.55,sx2:60,sy2:14,grid:1,l:'고친 뒤',e:'After',tile:'b',d:'작은 사람을 1/3 선에 넣어 바다의 크기가 느껴진다.',de:'A small person on a third line makes the sea feel huge.'},
 b4:{t:'cmp',tag:'x',sea:1,hz:36,lh:{x:45,fy:36,k:.9},x:45,fy:66,k:1.35,l:'고치기 전',e:'Before',tile:'b',d:'사람이 한가운데에서 등대를 가렸다.',de:'The person stands dead center and hides the lighthouse.'},
 a4:{t:'cmp',tag:'o',sea:1,hz:36,lh:{x:64,fy:36,k:.9},x:28,fy:64,k:1.15,gz:1,l:'고친 뒤',e:'After',tile:'b',d:'사람은 왼쪽 1/3, 등대는 오른쪽에 두어 둘 다 보인다.',de:'Person on the left third, lighthouse on the right: both show.'},
 b5:{t:'cmp',tag:'x',cl:1,blown:.88,sub:'none',l:'고치기 전',e:'Before',tile:'b',d:'땅에 밝기를 맞춰 하늘이 하얗게 날아갔다.',de:'Exposed for the land, so the sky blew out to white.'},
 a5:{t:'cmp',tag:'o',cl:1,sub:'none',l:'고친 뒤',e:'After',tile:'b',d:'HDR이 하늘과 땅을 각각 맞춰 구름까지 살렸다.',de:'HDR balanced sky and land separately, keeping the clouds.'},
 b6:{t:'cmp',tag:'x',road:1,vx:45,sub:'none',z:1.9,zx:45,zy:34,l:'고치기 전',e:'Before',tile:'b',d:'1배로 찍어 길과 산의 일부만 담겼다.',de:'Shot at 1×: only part of the road and hills fit.'},
 a6:{t:'cmp',tag:'o',road:1,vx:45,sub:'none',l:'고친 뒤',e:'After',tile:'b',d:'0.5배 광각으로 바꿔 계곡 전체가 담겼다.',de:'Switched to the 0.5× wide lens: the whole valley fits.'},
 b7:{t:'cmp',tag:'x',sky:'night',city:1,sub:'none',shake:1.8,l:'고치기 전',e:'Before',tile:'b',d:'손으로 들고 찍어 불빛이 번지고 흔들렸다.',de:'Handheld: the lights smeared and shook.'},
 a7:{t:'cmp',tag:'o',sky:'night',city:1,sub:'none',l:'고친 뒤',e:'After',tile:'b',d:'난간에 폰을 대고 야간 모드로 찍어 선명하다.',de:'Phone braced on a railing in Night mode: sharp.'}};
""" + PAIRS + r"""
const STEPS=[
{t:'시간을 고른다: 골든 아워',te:'Pick the time: golden hour',se:'Midday light is flat and hazy. The hour before sunset paints everything warm, with long shadows.',s:'한낮의 빛은 납작하고 뿌옇다. 해 지기 전 한 시간은 모든 것을 따뜻하게 칠하고 그림자를 길게 늘인다.',...pair(0),
 m:['골든 아워','해 지기 1시간 전','따뜻한 색 · 입체감','같은 곳, 다른 시간'],
 ps:{bg:'Sunset −30 min',b1:'Noon: hazy, flat',a1:'Warm glow'},
 x:'같은 장소라도 언제 찍느냐가 사진을 가장 크게 바꿉니다. 한낮에는 해가 높아 그림자가 짧고, 공기 중 먼지로 하늘이 희뿌옇게 보입니다. 해 뜬 직후와 해 지기 전 약 한 시간을 골든 아워라고 부릅니다. 이때는 햇빛이 낮고 비스듬히 들어와 산과 건물에 긴 그림자를 만들고, 하늘과 땅이 주황색으로 물듭니다. 여행 일정에 일몰 시간을 적어 두고, 가장 보고 싶은 장소를 그 시간에 맞춰 보세요.',
 k:'해가 진 뒤 20–30분, 하늘이 짙은 파란색으로 변하는 블루 아워에는 도시의 불빛과 하늘이 함께 예쁘게 찍힙니다.',
 xe:'Even in the same place, when you shoot changes a photo more than anything else. At midday the sun is high, shadows are short, and dust in the air makes the sky look hazy and pale. The hour or so just after sunrise and before sunset is called golden hour. The sun comes in low and at an angle, laying long shadows across hills and buildings, and the sky and land turn orange. Note the sunset time in your travel plan and visit the place you most want to see at that time.',
 ke:'For 20–30 minutes after sunset, the blue hour turns the sky deep blue, and city lights and sky photograph beautifully together.',
 f:[{n:['bg','Noon: high sun']},['bg','phone','Flat light'],['phone','b1','Before'],{n:['b1','Hazy, flat']},{n:['bg','30 min before sunset']},['bg','phone','Warm, low light','push'],['phone','a1','After','push'],{n:['a1','Warm, long shadows']}]},
{t:'앞에 무언가를 넣는다',te:'Put something in the foreground',se:'Flowers, rocks or a fence in front give the photo near, middle and far layers.',s:'앞에 꽃, 돌, 울타리를 넣으면 앞, 중간, 뒤가 생겨 깊이감이 난다.',...pair(1),
 m:['전경','자세를 낮추고 앞을 담기','깊이감 · 현장감','앞 · 중간 · 뒤'],
 ps:{phone:'Low, 0.5×',b2:'Flat, no depth',a2:'Near · middle · far'},
 x:'눈앞의 멋진 산을 그대로 찍으면 사진에서는 생각보다 납작하고 멀어 보입니다. 눈은 거리를 느끼지만 사진은 평평하기 때문입니다. 자세를 낮춰 발밑의 꽃, 바위, 울타리, 물가의 돌을 화면 아래쪽에 함께 넣어 보세요. 앞(전경), 중간, 뒤(배경)가 겹쳐 보이면 사진에 깊이가 생기고, 그 자리에 서 있는 느낌이 납니다. 0.5배 광각은 가까운 것을 크게 보여 줘서 전경을 넣기에 특히 좋습니다.',
 k:'전경은 화면 아래 1/3 정도만 차지하게 합니다. 너무 크면 정작 보여 주려던 풍경이 가려집니다.',
 xe:'Shoot a stunning mountain just as you see it, and in the photo it looks flatter and farther away than you expected. Your eyes sense distance, but a photo is flat. Crouch down and include flowers, rocks, a fence or stones at the water’s edge along the bottom of the frame. When a near layer (foreground), a middle and a far layer (background) overlap, the photo gains depth and feels like standing there. The 0.5× wide lens makes close things look big, so it is especially good for foregrounds.',
 ke:'Let the foreground take up about the bottom third of the frame. Too big, and it hides the view you meant to show.',
 f:[['bg','phone','Hills + sky'],['phone','b2','Before'],{n:['b2','Looks flat, far']},{n:['phone','Crouch · flowers in front']},['phone','a2','After','push'],{n:['a2','Near · middle · far']}]},
{t:'사람을 넣어 크기를 보여 준다',te:'Add a person for scale',se:'A huge view with nothing familiar in it looks small. A tiny person tells the viewer how big it really is.',s:'익숙한 것이 하나도 없는 큰 풍경은 오히려 작아 보인다. 작은 사람 하나가 실제 크기를 알려 준다.',...pair(2),
 m:['크기 비교','사람을 작게, 1/3 선에','규모가 느껴짐','작은 사람, 큰 풍경'],
 ps:{subj:'Walks into the frame',b3:'Size unclear',a3:'Small person, huge sea'},
 x:'끝없는 바다나 거대한 절벽도 사진에 담으면 그 크기가 잘 느껴지지 않습니다. 비교할 것이 없기 때문입니다. 이럴 때 함께 간 친구가 멀리 걸어가게 하고, 사람이 작게 나오도록 찍어 보세요. 보는 사람은 사람의 키를 알기 때문에, 그 옆의 바다와 하늘이 얼마나 큰지 바로 느낍니다. 사람은 삼분할 선 위에 두고, 밝은 옷을 입으면 작아도 눈에 잘 띕니다.',
 k:'사람 대신 자동차, 작은 배, 벤치처럼 크기를 아는 물건도 같은 역할을 합니다.',
 xe:'Even an endless sea or a towering cliff doesn’t look big in a photo, because there is nothing to compare it to. Have your travel companion walk off into the distance and shoot so they come out small. Viewers know how tall a person is, so they instantly feel how big the sea and sky around them are. Put the person on a third line; bright clothes stand out even when small.',
 ke:'Instead of a person, any object of known size, like a car, a small boat or a bench, does the same job.',
 f:[['bg','phone','Wide sea'],['phone','b3','Before'],{n:['b3','How big is it?']},{n:['subj','Walk away, stay small']},['subj','phone','Light'],['phone','a3','After','push'],{n:['a3','Scale at a glance']}]},
{t:'인증샷: 사람과 명소를 나눈다',te:'Travel shots: person and landmark side by side',se:'Standing in front of the landmark hides it. Put the person on one third and the landmark on the other.',s:'명소 바로 앞에 서면 명소가 가려진다. 사람은 한쪽 1/3, 명소는 반대쪽에 둔다.',...pair(3),
 m:['인증샷','사람 왼쪽 · 명소 오른쪽','둘 다 또렷','서로 가리지 않게'],
 ps:{subj:'Step to the left',b4:'Landmark hidden',a4:'Both in view'},
 x:'여행지 인증샷에서 가장 흔한 실수는 명소 바로 앞 한가운데에 서는 것입니다. 사람이 크게 나오면서 정작 등대나 탑이 머리 뒤에 가려집니다. 사람은 화면 왼쪽 1/3 선에, 명소는 오른쪽에 오도록 찍는 사람이 옆으로 한두 걸음 움직이세요. 사람이 명소 쪽을 바라보거나 손으로 가리키면 두 대상이 이어져 이야기가 생깁니다. 찍는 사람이 무릎을 굽혀 조금 낮게 찍으면 사람과 명소가 함께 길고 크게 보입니다.',
 k:'사람을 전신으로 넣고 싶다면 발끝이 잘리지 않게 화면 아래에 조금 여유를 둡니다. 0.5배보다 1배가 사람 비율이 자연스럽습니다.',
 xe:'The most common mistake in travel shots is standing dead center right in front of the landmark. The person comes out big, and the lighthouse or tower ends up hidden behind their head. The photographer should take a step or two sideways so the person is on the left third line and the landmark on the right. If the person looks toward the landmark or points at it, the two connect and a story appears. Shooting a little low, from bent knees, makes both the person and the landmark look taller.',
 ke:'For a full-body shot, leave a little room at the bottom so the feet aren’t cut off. 1× keeps the person’s proportions more natural than 0.5×.',
 f:[['bg','phone','Lighthouse'],['subj','phone','Light'],['phone','b4','Before'],{n:['b4','Lighthouse hidden']},{n:['phone','Step right · person left']},['phone','a4','After','push'],{n:['a4','Person + landmark']}]},
{t:'하늘이 하얗게 날아가면 HDR',te:'White sky? Let HDR help',se:'A camera can’t hold a bright sky and darker land at once. HDR merges several exposures to keep both.',s:'카메라는 밝은 하늘과 어두운 땅을 한 번에 담기 어렵다. HDR은 밝기가 다른 사진을 합쳐 둘 다 살린다.',...pair(4),
 m:['HDR','HDR 켜기 · 하늘 탭','하늘 · 구름이 살아남','밝은 곳과 어두운 곳 함께'],
 ps:{phone:'HDR on',b5:'Sky blown white',a5:'Clouds kept'},
 x:'맑은 날 하늘은 땅보다 몇 배나 밝습니다. 카메라가 땅에 밝기를 맞추면 하늘은 하얗게 날아가고, 하늘에 맞추면 땅이 검게 묻힙니다. 다이내믹 레인지가 부족하기 때문입니다. 요즘 스마트폰은 HDR로 밝기가 다른 여러 장을 순식간에 찍어 하늘은 어두운 장에서, 땅은 밝은 장에서 가져와 합칩니다. 기본으로 켜져 있지만, 하늘이 계속 하얗다면 화면에서 하늘 쪽을 누르고 밝기 막대를 살짝 내리세요.',
 k:'하늘이 하얗게 날아간 부분은 정보가 남아 있지 않아 나중에 고쳐도 살아나지 않습니다. 어두운 부분은 나중에 밝혀도 어느 정도 살아나므로, 애매하면 조금 어둡게 찍습니다.',
 xe:'On a clear day the sky is several times brighter than the land. If the camera exposes for the land, the sky blows out to white; if it exposes for the sky, the land sinks into black. The dynamic range isn’t wide enough. Today’s phones use HDR: they take several frames of different brightness in an instant and merge them, taking the sky from a darker frame and the land from a brighter one. It is on by default, but if the sky keeps coming out white, tap the sky on screen and nudge the brightness bar down a little.',
 ke:'A blown-out white sky has no detail left, so editing can’t bring it back. Dark areas can be brightened later to some extent, so when in doubt, shoot a little dark.',
 f:[['bg','phone','Bright sky, darker land'],{n:['phone','One exposure']},['phone','b5','Before'],{n:['b5','White sky']},{n:['phone','HDR: 3 frames merged']},['phone','a5','After','push'],{n:['a5','Sky and land both']}]},
{t:'넓은 풍경은 0.5배 광각',te:'Wide views: switch to 0.5×',se:'If the whole view won’t fit, don’t back away: switch to the ultra-wide lens.',s:'풍경이 다 안 들어오면 뒤로 물러서지 말고 초광각으로 바꾼다.',...pair(5),
 m:['초광각','0.5배 버튼','전체가 들어옴','넓게는 0.5배'],
 ps:{phone:'1× → 0.5×',b6:'Only part fits',a6:'Whole valley'},
 x:'눈은 아주 넓게 보지만, 스마트폰의 기본 1배 렌즈는 그보다 좁게 담습니다. 계곡이나 광장, 큰 건물 앞에서 다 들어오지 않을 때 뒤로 물러설 곳이 없다면 0.5배(초광각) 버튼을 누르세요. 같은 자리에서 훨씬 넓게 담깁니다. 다만 초광각은 화면 가장자리를 늘려 보이게 하므로, 사람이나 반듯한 건물은 가운데 쪽에 두고, 폰을 위아래로 기울이지 않고 수평으로 들어야 건물이 기울어 보이지 않습니다.',
 k:'훨씬 넓게 담고 싶다면 파노라마 모드로 폰을 천천히 옆으로 돌리며 찍습니다. 움직이는 사람이 있으면 몸이 끊겨 보일 수 있습니다.',
 xe:'Your eyes see very wide, but a phone’s main 1× lens takes in less. In front of a valley, a plaza or a big building, if it won’t all fit and there is no room to back up, press the 0.5× (ultra-wide) button. From the same spot it fits much more. But the ultra-wide stretches the edges of the frame, so keep people and straight buildings toward the middle, and hold the phone level rather than tilting it up or down so buildings don’t look like they’re leaning.',
 ke:'To go even wider, use Panorama mode and turn the phone slowly sideways. People moving through the scene may come out chopped up.',
 f:[['bg','phone','Wide valley'],{n:['phone','1×: too tight']},['phone','b6','Before'],{n:['b6','Only part fits']},{n:['phone','Tap 0.5×']},['phone','a6','After','push'],{n:['a6','Whole view, same spot']}]},
{t:'야경은 폰을 고정하고 야간 모드',te:'Night views: brace the phone, use Night mode',se:'Night mode keeps the shutter open for seconds. Any hand shake turns lights into smears, so brace the phone.',s:'야간 모드는 몇 초 동안 빛을 모은다. 손이 흔들리면 불빛이 번지니 폰을 어딘가에 기댄다.',...pair(6),
 m:['야간 모드','난간에 기대고 3초','선명한 불빛','숨 참고 3초'],
 ps:{phone:'Night mode · 3 s',b7:'Smeared lights',a7:'Sharp city lights'},
 x:'밤에는 빛이 아주 적어서, 스마트폰의 야간 모드는 1–3초, 삼각대에 놓으면 그 이상 빛을 모아 여러 장을 합칩니다. 이 몇 초 동안 손이 조금만 흔들려도 불빛이 줄처럼 번지고 건물이 흐려집니다. 난간이나 벽, 가방 위에 폰을 기대고, 양손으로 잡고 팔꿈치를 몸에 붙이세요. 화면에 뜨는 초 숫자가 끝날 때까지 폰을 움직이지 않습니다. 셔터 대신 3초 타이머를 쓰면 누를 때의 흔들림도 없어집니다.',
 k:'유리창 너머 야경은 실내 불빛이 비쳐 들어가기 쉽습니다. 폰을 유리에 바짝 대거나, 손이나 옷으로 렌즈 주변을 가리면 반사가 사라집니다.',
 xe:'There is very little light at night, so a phone’s Night mode gathers light for 1–3 seconds (longer on a tripod) and merges several frames. During those seconds even a small shake smears lights into streaks and blurs buildings. Brace the phone on a railing, a wall or a bag, hold it with both hands and tuck your elbows in. Don’t move the phone until the seconds counter on screen runs out. Using the 3-second timer instead of tapping the shutter removes the shake from pressing too.',
 ke:'Night views through a window easily pick up reflections of indoor lights. Press the phone right up to the glass, or shade around the lens with your hand or sleeve, and the reflection disappears.',
 f:[['bg','phone','City at night'],{n:['phone','Handheld, 2 s']},['phone','b7','Before'],{n:['b7','Light streaks']},{n:['phone','On a railing · timer']},['phone','a7','After','push'],{n:['a7','Sharp and bright']}]}];
const MLAB=['방법','이렇게 해 보세요','좋아지는 점','한 줄 요약'];
""" + _SPACE2


FOOD = PRACTICE_ICONS + r"""
const SCALE=.8;
const NODES={bg:{t:'win',l:'창가 빛',e:'Window light',tile:'g',d:'창으로 들어오는 낮의 빛. 음식 사진에서 가장 좋은 조명이다.',de:'Daylight coming through a window: the best light for food photos.'},
 subj:{t:'plt',l:'음식',e:'The dish',tile:'a',d:'이 레슨에서 찍는 파스타, 케이크, 커피.',de:'The pasta, cake and coffee we photograph in this lesson.'},
 phone:{t:'ph',l:'스마트폰',e:'Phone camera',tile:'w',d:'높이와 각도, 밝기만 바꿔 같은 음식을 다르게 찍는다.',de:'We change only the height, angle and brightness to shoot the same food differently.'},
 b1:{t:'cmp',tag:'x',scene:'food',warm:.3,dark:.28,l:'고치기 전',e:'Before',tile:'b',d:'노란 천장 조명 아래. 어둡고 누렇게 나왔다.',de:'Under yellow ceiling lights: dark and yellowish.'},
 a1:{t:'cmp',tag:'o',scene:'food',win:1,l:'고친 뒤',e:'After',tile:'b',d:'창가 자리로 옮겨 색이 맑고 밝다.',de:'Moved to a window seat: clear, bright colors.'},
 b2:{t:'cmp',tag:'x',scene:'food',dish:'cake',l:'고치기 전',e:'Before',tile:'b',d:'케이크를 위에서 찍어 그냥 흰 동그라미로 보인다.',de:'Cake shot from directly above: it looks like a plain white circle.'},
 a2:{t:'cmp',tag:'o',scene:'food',view:'side',dish:'cake',px:45,pr:22,l:'고친 뒤',e:'After',tile:'b',d:'45°로 찍어 층과 크림이 보인다.',de:'Shot at 45°: the layers and cream show.'},
 b3:{t:'cmp',tag:'x',scene:'food',clutter:1,l:'고치기 전',e:'Before',tile:'b',d:'폰, 영수증, 열쇠, 휴지가 함께 찍혔다.',de:'A phone, receipt, keys and napkin all made it into the shot.'},
 a3:{t:'cmp',tag:'o',scene:'food',px:40,cup:[72,16],fork:1,l:'고친 뒤',e:'After',tile:'b',d:'치우고 포크와 커피 한 잔만 남겼다.',de:'Cleared away, leaving just a fork and a cup of coffee.'},
 b4:{t:'cmp',tag:'x',scene:'food',z:.55,l:'고치기 전',e:'Before',tile:'b',d:'멀리서 찍어 테이블 모서리와 바닥까지 보인다.',de:'Shot from far: the table edge and floor show.'},
 a4:{t:'cmp',tag:'o',scene:'food',z:1.6,zx:45,zy:30,l:'고친 뒤',e:'After',tile:'b',d:'다가가서 음식이 화면을 꽉 채웠다.',de:'Moved closer: the food fills the frame.'},
 b5:{t:'cmp',tag:'x',scene:'food',cup:[74,46],dark:.34,l:'고치기 전',e:'Before',tile:'b',d:'자동 밝기 그대로라 어둡고 칙칙하다.',de:'Left on auto brightness: dark and dull.'},
 a5:{t:'cmp',tag:'o',scene:'food',cup:[74,46],warm:.07,l:'고친 뒤',e:'After',tile:'b',d:'밝기를 올리고 살짝 따뜻하게 보정했다.',de:'Brightness raised and warmed slightly.'},
 b6:{t:'cmp',tag:'x',scene:'food',hand:1,l:'고치기 전',e:'Before',tile:'b',d:'위에서 찍다가 내 폰과 손 그림자가 음식에 드리웠다.',de:'Shooting from above, my phone and hand cast a shadow on the food.'},
 a6:{t:'cmp',tag:'o',scene:'food',win:1,l:'고친 뒤',e:'After',tile:'b',d:'빛을 옆에 두고 자리를 바꿔 그림자가 사라졌다.',de:'Moved so the light comes from the side: no shadow.'},
 b7:{t:'cmp',tag:'x',scene:'food',view:'side',busy:1,cup:[45,48],l:'고치기 전',e:'Before',tile:'b',d:'컵이 한가운데, 뒤의 손님과 조명이 또렷하다.',de:'The cup is dead center, and the people and lamps behind are sharp.'},
 a7:{t:'cmp',tag:'o',scene:'food',view:'side',busy:1,bb:2.2,cup:[60,50],l:'고친 뒤',e:'After',tile:'b',d:'컵을 1/3 선에 두고 인물 모드로 뒤를 흐렸다.',de:'Cup on a third line, background blurred with Portrait mode.'}};
""" + PAIRS + r"""
const STEPS=[
{t:'창가 자리에 앉는다',te:'Sit by the window',se:'Yellow ceiling lights make food dull and orange. Soft daylight from a window shows its real colors.',s:'노란 천장 조명은 음식을 누렇고 칙칙하게 만든다. 창으로 들어오는 부드러운 낮빛이 제 색을 보여 준다.',...pair(0),
 m:['자연광','창가 자리 · 플래시 끄기','맑은 색 · 밝음','음식은 창가에서'],
 ps:{bg:'Daylight',b1:'Dark, yellow',a1:'Clear, bright'},
 x:'음식 사진은 자리를 고를 때부터 시작됩니다. 식당 안쪽의 노란 조명 아래에서는 사진이 어둡고, 하얀 접시와 채소까지 누렇게 물듭니다. 낮이라면 창가 자리에 앉으세요. 창으로 들어오는 빛은 크고 부드러워 음식의 색과 윤기가 살아납니다. 직사광선이 테이블에 바로 떨어지면 그림자가 너무 진하니, 얇은 커튼이 있거나 해가 직접 들지 않는 창이 가장 좋습니다. 플래시는 음식을 번들거리게 하니 끕니다.',
 k:'창을 음식의 옆이나 뒤쪽에 두면 소스와 크림의 윤기가 반짝입니다. 창을 등지고 앉으면 내 몸이 빛을 가립니다.',
 xe:'A good food photo starts with choosing your seat. Under the yellow lights deep inside a restaurant, photos come out dark, and even white plates and vegetables turn yellowish. In the daytime, sit by a window. Window light is large and soft, bringing out the food’s colors and gloss. If direct sunlight falls straight onto the table the shadows get too strong, so a window with a sheer curtain, or one the sun doesn’t shine straight through, is best. Turn off the flash; it makes food look greasy.',
 ke:'With the window beside or behind the food, sauces and cream sparkle. Sit with your back to the window and your body blocks the light.',
 f:[{n:['phone','Yellow ceiling light']},['subj','phone','Light'],['phone','b1','Before'],{n:['b1','Dark, yellowish']},{n:['subj','Move to the window']},['bg','subj','Soft daylight','push'],['subj','phone','Light'],['phone','a1','After','push'],{n:['a1','True colors']}]},
{t:'음식에 맞는 각도를 고른다',te:'Pick the right angle',se:'Flat foods look best from directly above; tall foods and drinks look best from about 45°.',s:'납작한 음식은 바로 위에서, 높이가 있는 음식과 음료는 45°쯤에서 찍는다.',...pair(1),
 m:['촬영 각도','높은 음식은 45°','층 · 높이가 보임','납작하면 위, 높으면 옆'],
 ps:{phone:'Top → 45°',b2:'Just a circle',a2:'Layers show'},
 x:'같은 음식도 어느 높이에서 찍느냐에 따라 전혀 달라 보입니다. 피자, 비빔밥, 브런치 한 상처럼 납작하고 위에서 봐야 예쁜 음식은 폰을 테이블과 나란히 들고 바로 위에서 찍습니다. 이렇게 위에서 내려다본 사진을 플랫레이라고 합니다. 케이크, 버거, 음료처럼 높이가 있는 음식은 위에서 찍으면 그냥 동그라미가 됩니다. 앉은 눈높이쯤, 45° 정도에서 찍어야 층과 높이, 크림이 보입니다.',
 k:'위에서 찍을 때는 격자를 켜고 폰이 테이블과 평행한지 확인합니다. 아이폰은 바로 위를 향하면 화면 가운데에 십자 두 개가 나타나 겹치면 수평입니다.',
 xe:'The same dish looks completely different depending on the height you shoot from. Flat foods that look best from above, such as pizza, bibimbap or a brunch spread, should be shot from directly overhead with the phone held parallel to the table. This top-down style is called a flat lay. Foods with height, such as cake, burgers and drinks, turn into plain circles from above. Shoot from about seated eye level, around 45°, to show their layers, height and cream.',
 ke:'When shooting from above, turn on the grid and check that the phone is parallel to the table. On an iPhone pointing straight down, two crosshairs appear in the middle of the screen; when they overlap, it is level.',
 f:[['subj','phone','Strawberry cake'],{n:['phone','From directly above']},['phone','b2','Before'],{n:['b2','Plain white circle']},{n:['phone','Lower to 45°']},['phone','a2','After','push'],{n:['a2','Layers and cream']}]},
{t:'테이블부터 치운다',te:'Clear the table first',se:'Phones, receipts and crumpled napkins pull attention. Remove them and keep one or two props that fit.',s:'폰, 영수증, 구겨진 휴지가 시선을 뺏는다. 치우고 어울리는 소품 한두 개만 남긴다.',...pair(2),
 m:['정리','치우고 소품 하나','음식이 주인공','빼고, 하나만 더하기'],
 ps:{subj:'Fork + coffee only',b3:'Clutter everywhere',a3:'Clean, one prop'},
 x:'사진을 찍을 때는 음식만 보이지만, 찍고 나서 보면 테이블 위의 휴대폰, 영수증, 열쇠, 물티슈가 눈에 먼저 들어옵니다. 찍기 전에 화면 가장자리까지 훑어보고 음식과 상관없는 것은 화면 밖으로 치우세요. 그다음 포크, 커피 한 잔, 작은 꽃처럼 음식과 어울리는 소품을 한두 개만 곁들이면 장면에 이야기가 생깁니다. 소품은 음식보다 작고 색이 차분한 것을 고릅니다.',
 k:'접시를 화면 한가운데보다 조금 옆으로 두고, 소품을 반대쪽 모서리에 걸치면 자연스럽습니다. 소품이 화면 밖으로 살짝 잘려도 괜찮습니다.',
 xe:'When you take the photo you see only the food, but afterwards the phone, receipt, keys and wet wipes on the table jump out first. Before shooting, scan all the way to the edges of the frame and move anything unrelated out of it. Then add just one or two props that suit the food, such as a fork, a cup of coffee or a small flower, and the scene starts to tell a story. Pick props smaller and calmer in color than the food.',
 ke:'Place the plate a little off center and let a prop sit in the opposite corner; it looks natural. It is fine if a prop is slightly cut off by the edge.',
 f:[['subj','phone','Pasta'],{n:['phone','Phone, receipt in frame']},['phone','b3','Before'],{n:['b3','Eye goes to clutter']},{n:['subj','Clear · add fork + coffee']},['subj','phone','Light','push'],['phone','a3','After','push'],{n:['a3','Food is the star']}]},
{t:'가까이 다가가 채운다',te:'Get close and fill the frame',se:'From far away the table edge and floor sneak in. Move closer until the food fills the frame.',s:'멀리서 찍으면 테이블 모서리와 바닥이 들어온다. 음식이 화면을 채울 때까지 다가간다.',...pair(3),
 m:['채우기','반 뼘 앞으로','질감 · 먹음직스러움','접시가 화면 가득'],
 ps:{phone:'Closer: 25 cm',b4:'Floor and edges',a4:'Food fills it'},
 x:'음식 사진이 심심해 보이는 가장 흔한 이유는 너무 멀리서 찍었기 때문입니다. 테이블 모서리, 의자, 바닥이 함께 들어오면 음식이 작아지고 어수선해집니다. 폰을 음식 쪽으로 반 뼘쯤 다가가, 접시가 화면을 가득 채우거나 접시 가장자리가 조금 잘릴 정도까지 가까이 찍어 보세요. 면발의 결, 소스의 윤기, 빵의 기공 같은 질감이 보여야 먹음직스럽습니다.',
 k:'너무 가까우면 초점이 맞지 않습니다. 아이폰 프로는 자동으로 접사 모드로 바뀌고, 다른 폰은 1배에서 초점이 안 맞으면 조금 물러나 2배로 찍습니다.',
 xe:'The most common reason a food photo looks dull is shooting from too far away. When the table edge, chairs and floor sneak in, the food gets small and the scene messy. Move the phone about half a hand-span closer, until the plate fills the frame or its rim is slightly cut off. Food looks delicious when you can see texture: the strands of noodles, the gloss of sauce, the holes in bread.',
 ke:'Too close and it won’t focus. iPhone Pro models switch to macro automatically; on other phones, if 1× won’t focus, back off a little and shoot at 2×.',
 f:[['subj','phone','Light'],{n:['phone','From 60 cm']},['phone','b4','Before'],{n:['b4','Edges, floor, small']},{n:['phone','Closer · 25 cm']},['phone','a4','After','push'],{n:['a4','Texture shows']}]},
{t:'밝게, 조금 따뜻하게',te:'Brighter and a little warmer',se:'Phones often expose food a bit dark. Raise brightness, and add only a little warmth.',s:'폰은 음식을 조금 어둡게 찍기 쉽다. 밝기를 올리고, 따뜻함은 아주 조금만 더한다.',...pair(4),
 m:['밝기 보정','☀ +0.3~0.7','생기 · 식욕','밝게, 과하지 않게'],
 ps:{phone:'Exposure +0.7',b5:'Dark and dull',a5:'Bright, appetizing'},
 x:'하얀 접시나 밝은 테이블이 많으면 폰은 화면이 너무 밝다고 판단해 사진을 어둡게 찍습니다. 그러면 음식이 칙칙하고 덜 맛있어 보입니다. 찍을 때 음식을 누르고 해 모양 막대를 조금 올리거나, 찍은 뒤 사진 앱의 "편집"에서 노출이나 밝기를 올리세요. 그다음 "따뜻함"이나 "색온도"를 아주 조금만 올리면 음식이 먹음직스러워집니다. 너무 노랗게 하면 오히려 오래된 음식처럼 보입니다.',
 k:'흰 접시가 회색이 아니라 하얗게 보일 때까지 밝히는 것이 기준입니다. 필터는 강도를 낮춰 쓰면 자연스럽습니다.',
 xe:'With lots of white plates or a bright table in view, the phone decides the scene is too bright and makes the photo darker. Then the food looks dull and less tasty. Tap the food and nudge the sun-shaped bar up while shooting, or raise exposure or brightness under “Edit” in the photos app afterwards. Then raise “Warmth” or “Color temperature” just a little and the food looks more appetizing. Push it too yellow and it starts to look stale.',
 ke:'A good rule: brighten until the white plate looks white, not gray. Filters look natural when you lower their strength.',
 f:[['subj','phone','Light'],{n:['phone','Auto: too dark']},['phone','b5','Before'],{n:['b5','Dull, gray plate']},{n:['phone','Tap · ☀ up · warmth +']},['phone','a5','After','push'],{n:['a5','Fresh and bright']}]},
{t:'내 그림자를 피한다',te:'Keep your own shadow off the food',se:'Shooting from above, your phone and hand can cast a shadow. Keep the light to the side or opposite you.',s:'위에서 찍으면 폰과 손이 그림자를 드리운다. 빛이 옆이나 맞은편에서 오게 자리를 잡는다.',...pair(5),
 m:['그림자','빛을 옆에 두고 서기','고른 밝기','빛은 옆에서'],
 ps:{bg:'Light from the side',b6:'Phone shadow',a6:'Even light'},
 x:'플랫레이로 바로 위에서 찍을 때, 빛이 내 등 뒤에서 오면 폰과 손, 머리의 그림자가 그대로 음식 위에 떨어집니다. 사진의 한쪽이 어둡게 가려지고 색도 탁해집니다. 빛이 오는 창이 음식의 옆이나 맞은편에 오도록 내가 서는 자리를 바꾸세요. 자리를 바꿀 수 없다면 폰을 조금 더 높이 들고 2배로 찍으면 그림자가 음식에서 멀어집니다.',
 k:'흰 냅킨이나 메뉴판을 그림자 쪽에 세워 두면 빛이 되돌아와 어두운 부분이 밝아집니다. 작은 반사판 역할입니다.',
 xe:'When you shoot a flat lay straight down with the light coming from behind you, the shadows of your phone, hand and head fall right onto the food. One side of the photo gets darkened and the colors turn murky. Change where you stand so the window the light comes from is beside the food or across from you. If you can’t move, hold the phone a little higher and shoot at 2×, which moves the shadow away from the food.',
 ke:'Stand a white napkin or a menu up on the shadow side and it bounces light back, brightening the dark area. It works like a small reflector.',
 f:[{n:['bg','Light behind me']},['subj','phone','Light'],['phone','b6','Before'],{n:['b6','Shadow on the plate']},{n:['phone','Light to the side']},['bg','subj','Side light','push'],['phone','a6','After','push'],{n:['a6','Shadow gone']}]},
{t:'카페 음료는 1/3에, 뒤는 흐리게',te:'Café drinks: on a third, background soft',se:'A cup dead center with a busy café behind looks like a snapshot. Move it to a third and blur the room.',s:'한가운데 놓인 컵과 어수선한 카페 배경은 기록 사진처럼 보인다. 컵을 1/3에 두고 뒤를 흐린다.',...pair(6),
 m:['분위기','컵 1/3 · 인물 모드','컵이 주인공 · 분위기는 남김','흐린 배경, 또렷한 컵'],
 ps:{phone:'Portrait mode',b7:'Busy, centered',a7:'Soft café mood'},
 x:'카페 음료는 컵 높이쯤에서 옆으로 찍어야 모양과 라테 아트, 잔의 질감이 보입니다. 컵을 한가운데에 두기보다 오른쪽이나 왼쪽 1/3 선에 두고, 나머지 공간에 창이나 조명을 남기면 카페의 분위기가 함께 담깁니다. 뒤의 손님과 소품이 또렷하면 어수선하니, 인물 모드(사물에도 됩니다)로 배경을 흐리세요. 조명의 동그란 빛망울이 생겨 분위기가 살아납니다.',
 k:'다른 손님이 알아볼 수 있게 찍히지 않도록, 뒤에 사람이 있다면 배경을 충분히 흐리거나 각도를 바꿉니다.',
 xe:'Shoot café drinks from the side at about cup height to show the shape, latte art and texture of the cup. Instead of putting the cup in the center, place it on the left or right third line and leave the window or lamps in the remaining space, so the café’s mood comes along. Sharp customers and clutter behind look messy, so blur the background with Portrait mode (it works on objects too). Lamps turn into round glowing dots and the mood comes alive.',
 ke:'So other customers can’t be recognized, blur the background well or change the angle when people are behind you.',
 f:[['bg','phone','Café behind'],['subj','phone','Latte'],{n:['phone','Cup centered']},['phone','b7','Before'],{n:['b7','Busy snapshot']},{n:['phone','Cup on 1/3 · Portrait']},['phone','a7','After','push'],{n:['a7','Soft café mood']}]}];
const MLAB=['방법','이렇게 해 보세요','좋아지는 점','한 줄 요약'];
""" + _SPACE2

out.update({
    "composition": lesson(TPL, title="구도 잡는 법", h1="같은 자리에서 더 좋은 사진을 찍는 법",
                          lead="설정을 바꾸지 않아도 무엇을 어디에 둘지로 사진이 달라집니다. 친구 한 명을 스마트폰으로 찍으며 삼분할, 수평선, 배경 정리, 선, 액자, 앵글, 다가가기를 7단계 Before / After로 비교해 보세요. 한눈에 보려면 <a href=\"composition-guide\" style=\"color:inherit\">한 장으로 보는 구도 12</a>와 <a href=\"duo-guide\" style=\"color:inherit\">둘이 함께 찍는 12장면</a>을 함께 보세요.",
                          aria="구도 잡는 법 구성도", note="스마트폰 기능 이름은 기종과 버전에 따라 조금씩 다를 수 있습니다.",
                          rtitle="Composition", data=COMPOSITION),
    "portrait": lesson(TPL, title="인물 사진 잘 찍기", h1="친구를 더 예쁘게 찍는 법",
                       lead="좋은 인물 사진은 빛과 거리, 타이밍에서 나옵니다. 친구 한 명을 스마트폰으로 찍으며 그늘, 역광, 인물 모드, 렌즈 고르기, 연사, 단체 사진, 실내 창가 빛을 7단계 Before / After로 비교해 보세요.",
                       aria="인물 사진 구성도", note="스마트폰 기능 이름과 조작은 기종과 버전에 따라 조금씩 다를 수 있습니다.",
                       rtitle="Portraits", data=PORTRAIT),
    "travel": lesson(TPL, title="풍경·여행 사진", h1="여행지의 풍경을 그대로 담는 법",
                     lead="눈으로 본 감동이 사진에서 줄어드는 데는 이유가 있습니다. 골든 아워, 전경, 크기 비교, 인증샷, HDR, 초광각, 야경을 7단계 Before / After로 비교해 보세요.",
                     aria="풍경·여행 사진 구성도", note="스마트폰 기능 이름과 조작은 기종과 버전에 따라 조금씩 다를 수 있습니다.",
                     rtitle="Landscape & Travel", data=TRAVEL),
    "food": lesson(TPL, title="음식·카페 사진", h1="음식을 먹음직스럽게 찍는 법",
                   lead="같은 접시도 자리와 각도, 밝기에 따라 맛있어 보이기도 하고 아니기도 합니다. 창가 빛, 각도, 테이블 정리, 가까이, 밝기 보정, 그림자, 카페 음료를 7단계 Before / After로 비교해 보세요.",
                   aria="음식·카페 사진 구성도", note="스마트폰 기능 이름과 조작은 기종과 버전에 따라 조금씩 다를 수 있습니다.",
                   rtitle="Food & Café", data=FOOD),
})
