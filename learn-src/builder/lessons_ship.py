# Executed by build_one.py / build_lessons.py: encryption, CI/CD, URL shortener and news feed lessons.
# ICONS defines custom isometric drawings (DEV_EXTRA) shared by the four lessons.

ICONS = r"""
const DEV_EXTRA=(n,s)=>{let g='',top;const f1=v=>(+v).toFixed(1),PAL=p=>[`url(#t-${p})`,`var(--${p}3)`,`var(--${p}4)`],
 T=(u,v)=>`translate(${f1(u-v)} ${f1((u+v)*ISO)})`,PAPER=['var(--w1)','var(--w2)','var(--w3)'],STEEL=['#a7b1ba','#7d8891','#626c75'],
 FR=['#e3e8ec','#c4ccd2','#9ea9b2'],
 KEY=(x,y,k,c)=>`<g transform="translate(${f1(x)} ${f1(y)})"><path class="ol" d="M${f1(k*.2)} ${f1(-k*.08)}H${f1(k*1.25)}V${f1(k*.27)}H${f1(k*1.12)}V${f1(k*.08)}H${f1(k*1.04)}V${f1(k*.21)}H${f1(k*.92)}V${f1(k*.08)}H${f1(k*.2)}Z" fill="${c}"/>`+
  `<circle class="ol" r="${f1(k*.3)}" fill="${c}"/><circle class="ol" r="${f1(k*.11)}" fill="var(--bg)"/><path d="M${f1(-k*.2)} ${f1(-k*.1)}A${f1(k*.22)} ${f1(k*.22)} 0 0 1 ${f1(k*.04)} ${f1(-k*.21)}" stroke="#fff" stroke-opacity=".75" stroke-width="1.4" fill="none" stroke-linecap="round"/></g>`,
 LOCK=(x,y,w,c)=>{const h=w*.78,r=w*.3,sh=`M${f1(-r)} 0V${f1(-h*.3)}A${f1(r)} ${f1(r)} 0 0 1 ${f1(r)} ${f1(-h*.3)}V0`;
  return `<g transform="translate(${f1(x)} ${f1(y)})"><path d="${sh}" fill="none" stroke="var(--ol)" stroke-width="${f1(w*.26)}"/><path d="${sh}" fill="none" stroke="#d9dfe4" stroke-width="${f1(w*.14)}"/>`+
   `<rect class="ol" x="${f1(-w/2)}" y="0" width="${f1(w)}" height="${f1(h)}" rx="${f1(w*.13)}" fill="${c}"/><circle cx="0" cy="${f1(h*.38)}" r="${f1(w*.1)}" fill="#3a2a10"/><path d="M${f1(-w*.05)} ${f1(h*.4)}h${f1(w*.1)}l${f1(w*.03)} ${f1(h*.32)}h${f1(-w*.16)}z" fill="#3a2a10"/></g>`},
 CYL=(x,y,r,h,p)=>`<path class="ol" d="M${f1(x-r)} ${f1(y-h)}V${f1(y)}A${f1(r)} ${f1(r*ISO)} 0 0 0 ${f1(x+r)} ${f1(y)}V${f1(y-h)}Z" fill="url(#s-${p})"/><ellipse class="ol" cx="${f1(x)}" cy="${f1(y-h)}" rx="${f1(r)}" ry="${f1(r*ISO)}" fill="url(#t-${p})"/>`;
 if(n.t==='kp'){const U=s*.42,V=s*.04,Z=s*.56,z0=s*.07,W=2*U,k=s*.31;
  const lf=`<rect x="${f1(W*.05)}" y="${f1(Z*.06)}" width="${f1(W*.9)}" height="${f1(Z*.88)}" rx="3" fill="var(--w1)" stroke="var(--ol)" stroke-width=".8"/>`+
   [.3,.7].map(y=>`<circle cx="${f1(W*.13)}" cy="${f1(Z*y)}" r="${f1(s*.018)}" fill="var(--m4)"/>`).join('')+KEY(W*.24,Z*.3,k,'#2ee58a')+KEY(W*.24,Z*.7,k,'#ffc233');
  g=csh(s*.32,s*.14)+box(s*.36,s*.13,z0,0,METAL)+box(U,V,Z,z0,FR,{lf});top=-(U+V)*ISO-Z-z0}
 else if(n.t==='cert'){const U=s*.36,V=s*.03,Z=s*.46,z0=s*.07,W=2*U,cx=W*.76,cy=Z*.64,sr=Z*.13;
  const lf=`<rect x="${f1(W*.05)}" y="${f1(Z*.07)}" width="${f1(W*.9)}" height="${f1(Z*.86)}" rx="2" fill="none" stroke="var(--b4)" stroke-width="1.4"/>`+
   `<rect x="${f1(W*.14)}" y="${f1(Z*.17)}" width="${f1(W*.72)}" height="${f1(Z*.12)}" rx="1.5" fill="var(--b4)"/>`+
   [[.42,.5],[.55,.42],[.68,.3]].map(([y,w])=>`<rect x="${f1(W*.14)}" y="${f1(Z*y)}" width="${f1(W*w)}" height="${f1(Z*.06)}" rx="1" fill="var(--m3)"/>`).join('')+
   `<path class="ol" d="M${f1(cx-sr*.7)} ${f1(cy)}L${f1(cx-sr*.95)} ${f1(cy+sr*1.75)}L${f1(cx-sr*.45)} ${f1(cy+sr*1.4)}L${f1(cx-sr*.1)} ${f1(cy+sr*1.8)}L${f1(cx)} ${f1(cy)}Z" fill="#e5484d"/>`+
   `<path class="ol" d="M${f1(cx+sr*.7)} ${f1(cy)}L${f1(cx+sr*.95)} ${f1(cy+sr*1.75)}L${f1(cx+sr*.45)} ${f1(cy+sr*1.4)}L${f1(cx+sr*.1)} ${f1(cy+sr*1.8)}L${f1(cx)} ${f1(cy)}Z" fill="#e5484d"/>`+
   `<circle class="ol" cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(sr)}" fill="#ffc233"/><path d="M${f1(cx-sr*.45)} ${f1(cy)}l${f1(sr*.32)} ${f1(sr*.35)}l${f1(sr*.6)} ${f1(-sr*.6)}" fill="none" stroke="#7a4a00" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>`;
  g=csh(s*.3,s*.12)+box(s*.26,s*.1,z0,0,METAL)+box(U,V,Z,z0,PAPER,{lf});top=-(U+V)*ISO-Z-z0}
 else if(n.t==='edb'){const r=s*.34,ry=r*ISO,h=s*.44,b=-h*.5,p=n.p||'b';
  g=`<ellipse class="sh" cx="0" cy="${f1(ry*.4)}" rx="${f1(r*1.15)}" ry="${f1(ry*.9)}"/><path class="ol" d="M${f1(-r)} ${f1(-h)}V0A${f1(r)} ${f1(ry)} 0 0 0 ${f1(r)} 0V${f1(-h)}Z" fill="url(#s-${p})"/>`+
   `<path class="ol" d="M${f1(-r)} ${f1(b)}A${f1(r)} ${f1(ry)} 0 0 0 ${f1(r)} ${f1(b)}" fill="none" opacity=".5"/><ellipse class="ol" cx="0" cy="${f1(-h)}" rx="${f1(r)}" ry="${f1(ry)}" fill="url(#t-${p})"/>`+
   LOCK(0,-h*.36,s*.19,'#ffc233');top=-h-ry}
 else if(n.t==='vault'){const U=s*.36,V=s*.24,Z=s*.54,W=2*U,cx=W*.4,cy=Z*.5,R=Z*.24,hx=W*.76;
  let lf=`<rect x="${f1(W*.08)}" y="${f1(Z*.08)}" width="${f1(W*.84)}" height="${f1(Z*.84)}" rx="3" fill="#8b97a0" stroke="var(--ol)" stroke-width="1"/>`+
   [.24,.76].map(y=>`<rect x="${f1(W*.04)}" y="${f1(Z*(y-.06))}" width="${f1(W*.07)}" height="${f1(Z*.12)}" rx="1" fill="#d9dfe4" stroke="var(--ol)" stroke-width=".8"/>`).join('')+
   `<circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(R)}" fill="#e3e8ec" stroke="var(--ol)" stroke-width="1.2"/>`;
  for(let i=0;i<12;i++){const a=i*Math.PI/6;lf+=`<path d="M${f1(cx+Math.cos(a)*R*.72)} ${f1(cy+Math.sin(a)*R*.72)}L${f1(cx+Math.cos(a)*R*.9)} ${f1(cy+Math.sin(a)*R*.9)}" stroke="#55616b" stroke-width="${i%3?1:1.8}"/>`}
  lf+=`<circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(R*.42)}" fill="#9ea9b2" stroke="var(--ol)" stroke-width="1"/><path d="M${f1(cx)} ${f1(cy)}L${f1(cx)} ${f1(cy-R*.6)}" stroke="#e5484d" stroke-width="1.8" stroke-linecap="round"/>`;
  for(const a of [-90,30,150]){const t=a*Math.PI/180,ex=hx+Math.cos(t)*Z*.13,ey=cy+Math.sin(t)*Z*.13;lf+=`<path d="M${f1(hx)} ${f1(cy)}L${f1(ex)} ${f1(ey)}" stroke="var(--ol)" stroke-width="2.6" stroke-linecap="round"/><circle cx="${f1(ex)}" cy="${f1(ey)}" r="${f1(s*.022)}" fill="#ffc233" stroke="var(--ol)" stroke-width=".8"/>`}
  lf+=`<circle cx="${f1(hx)}" cy="${f1(cy)}" r="${f1(s*.025)}" fill="#d9dfe4" stroke="var(--ol)" stroke-width=".8"/>`;
  const rf=LED(V*.4,Z*.18,s*.022,'#2ee58a')+[.4,.52,.64].map(y=>`<path d="M${f1(V*.3)} ${f1(Z*y)}H${f1(V*1.6)}" stroke="#2e353b" stroke-width="1.6" stroke-linecap="round"/>`).join('');
  g=csh(U,V)+box(U,V,Z,0,STEEL,{lf,rf});top=-(U+V)*ISO-Z}
 else if(n.t==='kms'){const U=s*.34,V=s*.26,Z=s*.2;
  const tp=`<rect x="${f1(-U*.82)}" y="${f1(-V*.72)}" width="${f1(U*1.64)}" height="${f1(V*1.44)}" rx="3" fill="#2a3138"/>`+KEY(-U*.4,-V*.08,s*.28,'#ffc233');
  const lf=[.15,.28,.41].map((x,i)=>LED(2*U*x,Z*.5,s*.02,i===2?'#f5a300':'#2ee58a')).join('')+`<rect x="${f1(2*U*.55)}" y="${f1(Z*.38)}" width="${f1(2*U*.34)}" height="${f1(Z*.24)}" rx="1" fill="#15191c"/>`;
  g=csh(U,V)+box(U,V,Z,0,DARK,{top:tp,lf});top=-(U+V)*ISO-Z}
 else if(n.t==='pipe'){const U=s*.56,V=s*.18,Z=s*.1,c=s*.12,ch=s*.18,st=[['b',-U*.62],['a',0],['g',U*.62]];
  let tp=`<rect x="${f1(-U)}" y="${f1(-V*.6)}" width="${f1(2*U)}" height="${f1(V*1.2)}" fill="#2a3138"/>`;
  for(let i=0;i<9;i++)tp+=`<path d="M${f1(-U*.92+i*U*.22)} ${f1(-V*.38)}l${f1(U*.06)} ${f1(V*.38)}l${f1(-U*.06)} ${f1(V*.38)}" fill="none" stroke="#6b7680" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>`;
  let lf='';for(let i=0;i<7;i++)lf+=`<circle cx="${f1(2*U*(.08+i*.14))}" cy="${f1(Z*.5)}" r="${f1(Z*.28)}" fill="#55616b" stroke="var(--ol)" stroke-width=".8"/>`;
  g=csh(U,V)+box(U,V,Z,0,DARK,{top:tp,lf});
  const gl={b:`<path d="M${f1(-c*.3)} ${f1(-c*.4)}L${f1(-c*.6)} 0L${f1(-c*.3)} ${f1(c*.4)}M${f1(c*.3)} ${f1(-c*.4)}L${f1(c*.6)} 0L${f1(c*.3)} ${f1(c*.4)}"/>`,
   a:`<path d="M${f1(-c*.5)} 0L${f1(-c*.12)} ${f1(c*.4)}L${f1(c*.55)} ${f1(-c*.42)}"/>`,g:`<path d="M${f1(-c*.5)} ${f1(-c*.5)}H${f1(c*.5)}V${f1(c*.5)}H${f1(-c*.5)}ZM0 ${f1(-c*.5)}V${f1(c*.5)}"/>`};
  for(const [p,u] of st)g+=`<g transform="${T(u,0)}">`+box(c,c,ch,Z,PAL(p),{top:`<g fill="none" stroke="var(--ol)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${gl[p]}</g>`,rf:LED(c,ch*.5,s*.02,'#2ee58a')})+'</g>';
  top=(-U*.62-2*c)*ISO-Z-ch}
 else if(n.t==='split'){const U=s*.36,V=s*.3,Z=s*.12,ex=U*.72,ey=V*.58;
  const tp=`<rect x="${f1(-U*.86)}" y="${f1(-V*.82)}" width="${f1(U*1.72)}" height="${f1(V*1.64)}" rx="3" fill="#2a3138"/>`+
   `<path d="M${f1(-U*.72)} 0H${f1(-U*.2)}" stroke="#e9eef2" stroke-width="${f1(s*.07)}" stroke-linecap="round"/>`+
   `<path d="M${f1(-U*.22)} 0C${f1(U*.2)} 0 ${f1(U*.15)} ${f1(-ey)} ${f1(ex)} ${f1(-ey)}" fill="none" stroke="#5b9cf0" stroke-width="${f1(s*.055)}" stroke-linecap="round"/>`+
   `<path d="M${f1(-U*.22)} 0C${f1(U*.2)} 0 ${f1(U*.15)} ${f1(ey)} ${f1(ex)} ${f1(ey)}" fill="none" stroke="#2ee58a" stroke-width="${f1(s*.055)}" stroke-linecap="round"/>`+
   `<circle cx="${f1(-U*.2)}" cy="0" r="${f1(s*.05)}" fill="#ffc233" stroke="var(--ol)" stroke-width="1"/>`;
  const lf=LED(2*U*.2,Z*.5,s*.02,'#5b9cf0')+LED(2*U*.32,Z*.5,s*.02,'#2ee58a');
  g=csh(U,V)+box(U,V,Z,0,DARK,{top:tp,lf});top=-(U+V)*ISO-Z}
 else if(n.t==='dash'){const U=s*.4,V=s*.03,Z=s*.42,z0=s*.2,W=2*U;
  const P=[[.1,.74],[.22,.68],[.34,.72],[.46,.62],[.58,.66],[.7,.56],[.82,.6],[.9,.5]];
  let lf=`<rect x="${f1(W*.04)}" y="${f1(Z*.06)}" width="${f1(W*.92)}" height="${f1(Z*.88)}" rx="2" fill="url(#mscr)"/>`;
  for(const y of [.3,.5,.7])lf+=`<path d="M${f1(W*.08)} ${f1(Z*y)}H${f1(W*.92)}" stroke="#2a3a46" stroke-width="1"/>`;
  lf+=`<path d="M${f1(W*.08)} ${f1(Z*.32)}H${f1(W*.92)}" stroke="#e5484d" stroke-width="1.4" stroke-dasharray="4 3"/>`+
   `<path d="${P.map(([x,y],i)=>(i?'L':'M')+f1(W*x)+' '+f1(Z*y)).join('')}" fill="none" stroke="#2ee58a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>`+
   `<circle cx="${f1(W*.9)}" cy="${f1(Z*.5)}" r="${f1(s*.022)}" fill="#2ee58a"/>`+[.12,.2].map((x,i)=>`<rect x="${f1(W*x)}" y="${f1(Z*.12)}" width="${f1(W*.06)}" height="${f1(Z*.08)}" rx="1" fill="${i?'#ffc233':'#5b9cf0'}"/>`).join('');
  g=csh(s*.3,s*.2)+box(s*.22,s*.16,s*.035,0,DARK)+box(s*.04,s*.03,z0-s*.035,s*.035,DARK)+box(U,V,Z,z0,['#2b3137','#1e2328','#15181b'],{lf});top=-(U+V)*ISO-Z-z0}
 else if(n.t==='flag'){const U=s*.3,V=s*.16,Z=s*.22,W=2*U,pu=-U*.55,pv=-V*.4,px=pu-pv,py=(pu+pv)*ISO-Z,ph=s*.44,fw=s*.27,fh=s*.15,fy=py-ph;
  const tg=(x,on)=>`<rect x="${f1(W*x)}" y="${f1(Z*.28)}" width="${f1(W*.3)}" height="${f1(Z*.44)}" rx="${f1(Z*.22)}" fill="${on?'#2ee58a':'#9ea9b2'}" stroke="var(--ol)" stroke-width="1"/><circle cx="${f1(W*(on?x+.22:x+.08))}" cy="${f1(Z*.5)}" r="${f1(Z*.17)}" fill="#fff" stroke="var(--ol)" stroke-width="1"/>`;
  g=csh(U,V)+box(U,V,Z,0,PAL('w'),{lf:tg(.12,1)+tg(.56,0)})+`<path class="mast" d="M${f1(px)} ${f1(py)}V${f1(fy)}"/>`+
   `<path class="ol" d="M${f1(px)} ${f1(fy)}C${f1(px+fw*.35)} ${f1(fy-fh*.28)} ${f1(px+fw*.65)} ${f1(fy+fh*.28)} ${f1(px+fw)} ${f1(fy)}V${f1(fy+fh)}C${f1(px+fw*.65)} ${f1(fy+fh*1.28)} ${f1(px+fw*.35)} ${f1(fy+fh*.72)} ${f1(px)} ${f1(fy+fh)}Z" fill="#2ee58a"/>`+
   `<circle class="ol" cx="${f1(px)}" cy="${f1(fy-s*.02)}" r="${f1(s*.025)}" fill="#ffc233"/>`;top=fy-s*.12}
 else if(n.t==='link'){const U=s*.28,Z=s*.1,cy=-Z-s*.4,lw=s*.4,lh=s*.19,a=-28,dx=s*.145,dy=s*.078;
  const ring=(x,y,c,front)=>[[`var(--ol)`,s*.1],[c,s*.06]].map(([k,w])=>`<rect x="${f1(-lw/2)}" y="${f1(-lh/2)}" width="${f1(lw)}" height="${f1(lh)}" rx="${f1(lh/2)}" fill="none" stroke="${k}" stroke-width="${f1(w)}" transform="translate(${f1(x)} ${f1(y)}) rotate(${a})"/>`).join('');
  const clip=`<clipPath id="lk${n.e.length}"><rect x="${f1(-s*.09)}" y="${f1(cy-s*.16)}" width="${f1(s*.18)}" height="${f1(s*.16)}"/></clipPath>`;
  g=csh(U,U)+box(U,U,Z,0,PAL(n.p||'g'),{top:`<ellipse cx="0" cy="0" rx="${f1(U*.6)}" ry="${f1(U*.6)}" fill="#fff" opacity=".35"/>`})+
   `<ellipse cx="0" cy="${f1(-Z-s*.02)}" rx="${f1(s*.22)}" ry="${f1(s*.07)}" class="sh"/>`+ring(-dx,cy+dy,'#5b9cf0')+ring(dx,cy-dy,'#2ee58a')+
   `<defs>${clip}</defs><g clip-path="url(#lk${n.e.length})">${ring(-dx,cy+dy,'#5b9cf0')}</g>`;top=cy-s*.18}
 else if(n.t==='idgen'){const U=s*.24,V=s*.22,Z=s*.36,W=2*U;
  const lf=`<rect x="${f1(W*.1)}" y="${f1(Z*.12)}" width="${f1(W*.8)}" height="${f1(Z*.32)}" rx="2" fill="#15191c" stroke="var(--ol)" stroke-width=".8"/>`+
   `<text x="${f1(W*.5)}" y="${f1(Z*.29)}" style="font:700 ${f1(s*.13)}px 'Space Grotesk',monospace;fill:#2ee58a;text-anchor:middle;dominant-baseline:central">${n.num||'125'}</text>`+
   `<rect x="${f1(W*.28)}" y="${f1(Z*.62)}" width="${f1(W*.44)}" height="${f1(Z*.09)}" rx="1.5" fill="#15191c"/>`;
  const tk=`<g transform="${T(-U*.1,0)}">`+box(s*.13,s*.012,s*.16,Z,PAPER,{lf:`<path d="M${f1(s*.04)} ${f1(s*.05)}H${f1(s*.22)}M${f1(s*.04)} ${f1(s*.09)}H${f1(s*.16)}" stroke="var(--m4)" stroke-width="1.3" stroke-linecap="round"/>`})+'</g>';
  g=csh(U,V)+box(U,V,Z,0,PAL('v'),{lf,rf:LED(V*.5,Z*.25,s*.022,'#2ee58a')})+tk;top=-(U+V)*ISO-Z-s*.2}
 else if(n.t==='mem'){const U=s*.34,V=s*.22,Z=s*.2,W=2*U;let tp='';
  for(let i=0;i<4;i++)for(let j=0;j<2;j++)tp+=`<rect x="${f1(-U*.78+i*U*.4)}" y="${f1(-V*.66+j*V*.7)}" width="${f1(U*.3)}" height="${f1(V*.56)}" rx="1.5" fill="#2a3138"/>`;
  const lf=`<path class="ol" d="M${f1(W*.55)} ${f1(Z*.1)}L${f1(W*.4)} ${f1(Z*.56)}H${f1(W*.5)}L${f1(W*.44)} ${f1(Z*.92)}L${f1(W*.63)} ${f1(Z*.42)}H${f1(W*.53)}L${f1(W*.6)} ${f1(Z*.1)}Z" fill="#fff"/>`;
  g=csh(U,V)+box(U,V,Z,0,PAL('a'),{top:tp,lf,rf:LED(V*.5,Z*.5,s*.02,'#2ee58a')+LED(V*1,Z*.5,s*.02,'#2ee58a')});top=-(U+V)*ISO-Z}
 else if(n.t==='tray'){const U=s*.44,V=s*.22,Z=s*.07,cv=s*.16,ch=s*.22,p=n.p||'v';
  g=csh(U,V)+box(U,V,Z,0,PAL(p));
  [-1.5,-.5,.5,1.5].forEach((k,i)=>{const hot=i===3,c=hot?'#ffc233':'#f6f8fa';
   const rf=`<path d="M${f1(cv*.15)} ${f1(ch*.15)}L${f1(cv)} ${f1(ch*.55)}L${f1(cv*1.85)} ${f1(ch*.15)}" fill="none" stroke="${hot?'#7a4a00':'#8b97a0'}" stroke-width="1.3" stroke-linejoin="round"/>`;
   g+=`<g transform="${T(k*U*.55,0)}">`+box(s*.02,cv,ch,Z,[c,hot?'#f0a843':'#d6dce1',c],{rf})+'</g>'});
  top=(-U*.55*1.5-s*.02-cv)*ISO-Z-ch}
 else if(n.t==='bars'){const U=s*.38,V=s*.3,Z=s*.05,b=s*.06,H=[.14,.22,.18,.34],C=['b','g','a','v'];
  let tp='';for(const y of [-.4,0,.4])tp+=`<path d="M${f1(-U*.9)} ${f1(V*y)}H${f1(U*.9)}" stroke="var(--m3)" stroke-width="1"/>`;
  g=csh(U,V)+box(U,V,Z,0,PAPER,{top:tp});
  H.forEach((h,i)=>{g+=`<g transform="${T(-U*.6+i*U*.4,0)}">`+box(b,b,s*h,Z,PAL(C[i]))+'</g>'});
  top=Math.min(...H.map((h,i)=>(-U*.6+i*U*.4-2*b)*ISO-Z-s*h))}
 else if(n.t==='feed'){const U=s*.25,V=s*.025,Z=s*.54,z0=s*.06,W=2*U,o=s*.1,cs=['#5b9cf0','#2ee58a','#ffc233'];
  const card=(y,c)=>`<rect x="${f1(W*.09)}" y="${f1(y)}" width="${f1(W*.82)}" height="${f1(Z*.26)}" rx="2" fill="var(--w1)" stroke="var(--ol)" stroke-width=".8"/>`+
   `<circle cx="${f1(W*.24)}" cy="${f1(y+Z*.075)}" r="${f1(Z*.042)}" fill="${c}"/><rect x="${f1(W*.36)}" y="${f1(y+Z*.058)}" width="${f1(W*.46)}" height="${f1(Z*.034)}" rx="1" fill="var(--m4)"/>`+
   `<rect x="${f1(W*.17)}" y="${f1(y+Z*.14)}" width="${f1(W*.66)}" height="${f1(Z*.085)}" rx="1" fill="${c}" opacity=".55"/>`;
  g=csh(s*.34,s*.22)+box(s*.3,s*.22,z0,0,METAL);
  [-1,0,1].forEach(k=>{const lf=`<rect x="${f1(W*.05)}" y="${f1(Z*.04)}" width="${f1(W*.9)}" height="${f1(Z*.92)}" rx="2" fill="var(--w2)"/>`+
    (k===1?[.07,.38,.69].map((y,i)=>card(Z*y,cs[i])).join(''):`<rect x="${f1(W*.09)}" y="${f1(Z*.07)}" width="${f1(W*.82)}" height="${f1(Z*.12)}" rx="2" fill="var(--a3)"/>`);
   g+=`<g transform="${T(0,k*o)}">`+box(U,V,Z,z0,PAL(n.p||'a'),{lf})+'</g>'});
  top=(-U-V-o)*ISO-Z-z0}
 else if(n.t==='fan'){const U=s*.34,Z=s*.13,R=U*.74,N=8,cs=['#86afe8','#8fdbb5','#ffc976','#c0b1f3'];let tp='';
  for(let i=0;i<N;i++){const a=i*Math.PI*2/N,c=Math.cos(a),q=Math.sin(a),w=U*.09,tx=c*R*.72,ty=q*R*.72;
   tp+=`<path d="M${f1(c*U*.2)} ${f1(q*U*.2)}L${f1(tx)} ${f1(ty)}M${f1(tx-c*w-q*w*.7)} ${f1(ty-q*w+c*w*.7)}L${f1(tx)} ${f1(ty)}L${f1(tx-c*w+q*w*.7)} ${f1(ty-q*w-c*w*.7)}" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`+
    `<circle class="olt" cx="${f1(c*R)}" cy="${f1(q*R)}" r="${f1(U*.1)}" fill="${cs[i%4]}"/>`}
  tp+=`<circle class="ol" cx="0" cy="0" r="${f1(U*.17)}" fill="#ffc233"/>`;
  g=csh(U,U)+box(U,U,Z,0,PAL(n.p||'v'),{top:tp,rf:LED(U*.5,Z*.5,s*.02,'#2ee58a')+LED(U*.9,Z*.5,s*.02,'#2ee58a')});top=-2*U*ISO-Z}
 else if(n.t==='net'){const U=s*.4,Z=s*.05,L=s*.13,P=(u,v)=>[(u-v)*s,(u+v)*s*ISO-Z-L],
   N=[[0,0,'#ffc233',.085],[-.26,-.18,'#86afe8',.06],[.2,-.26,'#8fdbb5',.06],[.28,.12,'#c0b1f3',.06],[-.08,.3,'#86afe8',.06],[-.3,.12,'#8fdbb5',.06]],E=[[0,1],[0,2],[0,3],[0,4],[0,5],[1,2],[3,4],[1,5]];
  g=csh(U,U)+box(U,U,Z,0,PAL(n.p||'b'));
  g+=N.map(q=>{const A=P(q[0],q[1]);return `<path d="M${f1(A[0])} ${f1(A[1]+L)}V${f1(A[1])}" stroke="var(--ol)" stroke-width="1" opacity=".35"/>`}).join('');
  g+=`<path d="${E.map(([a,b])=>{const A=P(N[a][0],N[a][1]),B=P(N[b][0],N[b][1]);return `M${f1(A[0])} ${f1(A[1])}L${f1(B[0])} ${f1(B[1])}`}).join('')}" stroke="var(--ol)" stroke-width="1.8" fill="none"/>`;
  g+=N.slice().sort((a,b)=>(a[0]+a[1])-(b[0]+b[1])).map(q=>{const A=P(q[0],q[1]),r=s*q[3];return `<circle class="ol" cx="${f1(A[0])}" cy="${f1(A[1])}" r="${f1(r)}" fill="${q[2]}"/><circle cx="${f1(A[0]-r*.35)}" cy="${f1(A[1]-r*.35)}" r="${f1(r*.3)}" fill="#fff" opacity=".7"/>`}).join('');
  top=-2*U*ISO-Z-L}
 else if(n.t==='globe'){const r=s*.3,cy=-s*.52,z=s*.08;
  g=csh(s*.24,s*.24)+box(s*.22,s*.22,z,0,METAL)+box(s*.035,s*.035,s*.16,z,['#d9dfe4','#aab4bc','#8a959e'])+
   `<circle class="ol" cx="0" cy="${f1(cy)}" r="${f1(r)}" fill="url(#t-b)"/>`+
   `<g fill="none" stroke="var(--b4)" stroke-width="1.3"><ellipse cx="0" cy="${f1(cy)}" rx="${f1(r*.42)}" ry="${f1(r)}"/><ellipse cx="0" cy="${f1(cy)}" rx="${f1(r)}" ry="${f1(r*.3)}"/>`+
   `<path d="M${f1(-r*.86)} ${f1(cy-r*.5)}Q0 ${f1(cy-r*.36)} ${f1(r*.86)} ${f1(cy-r*.5)}M${f1(-r*.86)} ${f1(cy+r*.5)}Q0 ${f1(cy+r*.64)} ${f1(r*.86)} ${f1(cy+r*.5)}M0 ${f1(cy-r)}V${f1(cy+r)}"/></g>`+
   `<ellipse cx="0" cy="${f1(cy)}" rx="${f1(r*1.42)}" ry="${f1(r*.4)}" fill="none" stroke="#f29a00" stroke-width="1.8" stroke-dasharray="5 4" transform="rotate(-16 0 ${f1(cy)})"/>`+
   [[-1.3,.18],[1.2,-.5],[.35,.42]].map(([x,y])=>`<circle class="ol" cx="${f1(r*x)}" cy="${f1(cy+r*y)}" r="${f1(s*.04)}" fill="#ffc233"/>`).join('');top=cy-r-s*.04}
 else if(n.t==='shards'){const Z=s*.05,rr=s*.12,h=s*.22,d=s*.16,C=[['b',-d,-d],['g',d,-d],['v',-d,d],['a',d,d]];
  g=csh(s*.36,s*.36)+box(s*.36,s*.36,Z,0,DARK);
  for(const [p,u,v] of C)g+=CYL(u-v,(u+v)*ISO-Z,rr,h,p);
  top=-2*d*ISO-Z-h-rr*ISO}
 else return null;
 return {g,top}};
"""

GAP = r"""
STEPS.forEach(st=>{const o=[],last={};let t=0;for(const it of st.f){if(it&&it.n){const id=it.n[0];if(last[id]!=null&&t-last[id]<2100){const w=2100-(t-last[id]);o.push({w});t+=w}last[id]=t;t+=700}else if(it&&it.w)t+=it.w;else t+=900;o.push(it)}st.f=o});
"""

ENCRYPTION = ICONS + r"""
const SCALE=.8;
const NODES={user:{t:'mon',scr:'https://',l:'브라우저',e:'Browser',tile:'w'},web:{t:'srv',chip:'TLS',l:'웹 서버',e:'Web server',tile:'g'},kp:{t:'kp',l:'서버 키 쌍',e:'Key pair',tile:'a'},ca:{t:'cert',l:'인증 기관',e:'Certificate authority',tile:'b'},db:{t:'edb',l:'암호화된 DB',e:'Encrypted DB',tile:'m'},vault:{t:'vault',l:'비밀 저장소',e:'Secrets manager',tile:'v'},kms:{t:'kms',l:'키 관리 서비스',e:'KMS',tile:'a'}};
const LAND={user:[0,.5],ca:[.22,0],web:[.5,.55],kp:[.2,1],vault:[.76,0],db:[.76,1],kms:[1,.5]};
const PORT={user:[.14,0],ca:[.86,0],web:[.5,.33],kp:[.12,.6],vault:[.88,.6],db:[.26,1],kms:[.76,1]};
const ZONES=[];
const ALL=[['user','web'],['ca','web'],['web','kp'],['web','db'],['web','vault'],['vault','kms'],['db','kms']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const STEPS=[
{t:'같은 열쇠로 잠그고 연다',te:'Symmetric: one shared key',se:'With symmetric encryption, the same secret key locks and unlocks the data.',s:'대칭 암호는 같은 비밀 키 하나로 데이터를 잠그고 푼다.',show:['user','web'],e:act(['user','web']),m:['브라우저 ↔ 서버','1 GB에 약 1초','주고받는 데이터','같은 열쇠 두 벌'],
 ps:{user:'Key K · AES-256',web:'Key K · AES-256'},
 x:'암호화는 누구나 읽을 수 있는 평문을, 키가 없으면 읽을 수 없는 암호문으로 바꾸는 일입니다. 대칭 암호(예: AES)는 잠글 때와 풀 때 같은 키를 씁니다. 예를 들어 "카드번호 1234"를 256비트 키로 AES 암호화하면 "9f3a…c71e" 같은 뜻 없는 바이트가 되고, 같은 키가 있어야만 원래대로 되돌릴 수 있습니다. 요즘 CPU에는 AES 전용 명령이 있어 1초에 수 GB를 처리할 만큼 빠릅니다. 문제는 하나입니다. 처음 만나는 두 컴퓨터가 이 키를 어떻게 몰래 나눠 가질까요?',
 k:'256비트 키의 경우의 수는 약 10의 77제곱입니다. 세상의 모든 컴퓨터로 하나씩 맞혀 봐도 우주의 나이보다 오래 걸리므로, 안전성은 알고리즘보다 키를 지키는 데 달려 있습니다.',
 f:[{n:['user','Card 1234 (plaintext)']},{n:['user','AES-256 + key K']},['user','web','9f3a…c71e','push'],{n:['web','Key K → Card 1234']},{n:['user','How to share K safely?']}]},
{t:'공개 키와 개인 키',te:'Public-key: a matched key pair',se:'Anyone can lock with the public key, but only the private key can unlock.',s:'공개 키로는 누구나 잠글 수 있지만, 여는 것은 짝인 개인 키만 할 수 있다.',show:['user','web','kp'],e:act(['web','kp'],['user','web']),m:['서버 키 쌍','대칭보다 수백 배 느림','처음 정하는 키','우편함 투입구'],
 ps:{kp:'Private key: secret',web:'Shares public key',user:'Has public key'},
 x:'공개 키 암호(예: RSA, 타원곡선 암호)는 서로 짝이 맞는 두 개의 키를 씁니다. 공개 키는 이름처럼 누구에게나 나눠 주고, 개인 키는 서버만 깊이 숨겨 둡니다. 공개 키로 잠근 데이터는 짝인 개인 키로만 열 수 있어서, 우편함 투입구처럼 누구나 넣을 수는 있지만 꺼낼 수 있는 사람은 열쇠 주인뿐입니다. 반대로 개인 키로 만든 서명은 공개 키로 누구나 확인할 수 있어서, "정말 이 서버가 보냈다"는 증명에도 씁니다. 대신 대칭 암호보다 수백 배 이상 느려서 큰 데이터를 직접 암호화하지는 않습니다.',
 k:'그래서 실제로는 둘을 섞어 씁니다. 느린 공개 키 방식은 처음에 대칭 키를 안전하게 정하고 상대를 확인하는 데만 쓰고, 그 뒤의 데이터는 빠른 대칭 키로 암호화합니다.',
 f:[{n:['kp','Public + private key']},['kp','web','Public key'],['web','user','Public key (anyone)','ack'],{n:['user','Lock with public key']},['user','web','Locked box','push'],['web','kp','Open with private key'],{n:['kp','Private key never leaves']}]},
{t:'인증서로 신분을 증명한다',te:'Certificates prove who the server is',se:'A certificate authority signs the server\'s public key, and the browser checks that signature.',s:'인증 기관이 서버의 공개 키에 서명해 주고, 브라우저는 그 서명을 확인한다.',show:['user','web','kp','ca'],e:act(['ca','web'],['user','web']),m:['인증 기관 → 서버','발급은 수십 초','도메인 ↔ 공개 키','도장 찍힌 신분증'],
 ps:{ca:'Signed: zuply.kr',web:'Cert valid 90 days',user:'Trusts ~150 root CAs'},
 x:'공개 키만 받아서는 그것이 진짜 zuply.kr의 키인지, 중간에 끼어든 공격자의 키인지 알 수 없습니다. 그래서 서버는 인증 기관(CA, 예: Let\'s Encrypt)에게 도메인 주인임을 증명하고, "이 공개 키는 zuply.kr의 것"이라는 문서에 서명을 받습니다. 이것이 인증서이고, 보통 90일에서 1년 동안 유효합니다. 브라우저와 운영체제에는 믿을 만한 CA 약 150곳의 공개 키가 미리 들어 있어서, 인증서의 서명을 그 자리에서 검증합니다. 도메인이 다르거나 기간이 지났거나 서명이 맞지 않으면 브라우저는 "연결이 비공개로 설정되어 있지 않습니다" 경고를 띄웁니다.',
 k:'자물쇠 아이콘은 "착한 사이트"라는 뜻이 아니라 "주소창의 도메인과 지금 대화하는 서버가 일치하고, 대화가 암호화된다"는 뜻입니다. 피싱 사이트도 자기 도메인의 인증서는 받을 수 있습니다.',
 f:[['web','ca','Sign my public key'],{n:['ca','Check domain owner']},['ca','web','Certificate · 90 days','ack'],['web','user','Certificate','push'],{n:['user','Signed by a trusted CA?']},{n:['user','zuply.kr · valid']}]},
{t:'HTTPS 핸드셰이크',te:'The TLS 1.3 handshake',se:'In one round trip, the browser checks the certificate and both sides agree on a fresh session key.',s:'한 번의 왕복으로 인증서를 확인하고, 양쪽이 새 세션 키를 정한다.',show:['user','web','kp','ca'],e:act(['user','web'],['web','kp']),m:['브라우저 ↔ 서버','왕복 1번 · 약 10 ms','오가는 모든 요청','암호로 하는 악수'],
 ps:{user:'Session key ready',web:'Session key ready',kp:'Signs the handshake'},
 x:'https://로 접속하면 본문을 보내기 전에 TLS 핸드셰이크가 먼저 일어납니다. 브라우저가 ClientHello에 자기가 쓸 수 있는 암호 방식과 키 교환용 임시 값을 담아 보내면, 서버는 ServerHello와 자기 임시 값, 인증서, 그리고 개인 키로 만든 서명을 돌려줍니다. 양쪽은 서로의 임시 값을 섞는 계산(ECDHE)으로, 선 위로는 한 번도 오가지 않은 같은 세션 키를 각자 만들어 냅니다. TLS 1.3에서는 이 과정이 왕복 한 번이면 끝나서, 가까운 서버라면 약 10 ms면 됩니다. 이후의 모든 요청과 응답은 이 세션 키로 AES 암호화되어 오갑니다.',
 k:'세션 키는 연결마다 새로 만들고 끝나면 버립니다. 그래서 나중에 서버의 개인 키가 유출되더라도, 예전에 몰래 녹화해 둔 대화는 풀 수 없습니다. 이것을 전방 비밀성(forward secrecy)이라고 합니다.',
 f:[['user','web','ClientHello + share A','push'],['web','kp','Sign handshake'],['web','user','ServerHello + share B + cert','ack'],{n:['user','Cert OK · signature OK']},{n:['user','A + B → session key']},{n:['web','A + B → same key']},['user','web','GET / (encrypted)','push'],['web','user','200 OK (encrypted)','ack']]},
{t:'해시와 암호화는 다르다',te:'Hashing vs encryption',se:'Encryption can be undone with the key. A hash is one-way, so you can only compare.',s:'암호화는 키로 되돌릴 수 있고, 해시는 되돌릴 수 없어 비교만 한다.',show:['user','web','db'],e:act(['user','web'],['web','db']),m:['웹 서버 → DB','해시 1번에 약 0.1초','비밀번호 · 주소','지문과 금고'],
 ps:{web:'bcrypt + AES',db:'Hash + ciphertext'},
 x:'암호화는 키만 있으면 원래 값으로 되돌릴 수 있어서, 배송 주소나 카드번호처럼 나중에 다시 읽어야 하는 값에 씁니다. 해시(hash)는 어떤 입력이든 고정된 길이의 지문으로 바꾸는 한 방향 계산이라, 키도 없고 되돌릴 방법도 없습니다. 예를 들어 SHA-256으로 "hello"를 해시하면 언제나 "2cf24d…"로 시작하는 64자리 값이 나오고, 한 글자만 바꿔도 전혀 다른 값이 됩니다. 비밀번호는 다시 읽을 필요가 없으니 bcrypt나 Argon2처럼 일부러 느린 해시로만 저장하고, 로그인 때 입력값을 같은 방식으로 해시해 비교합니다. 한 번에 0.1초가 걸리는 해시라면, DB를 훔친 공격자가 후보 10억 개를 맞혀 보는 데 수년이 걸립니다.',
 k:'"비밀번호를 암호화해서 저장한다"는 말은 사실 위험 신호입니다. 되돌릴 수 있다면 키를 훔친 사람도 모든 비밀번호를 되돌릴 수 있습니다. 비밀번호 찾기가 원래 비밀번호를 그대로 보여 준다면 해시로 저장하지 않았다는 뜻입니다.',
 f:[['user','web','pw: sunny-day-7','push'],{n:['web','bcrypt → $2b$12$Qk…']},['web','db','Store hash only'],{n:['db','Hash: one-way']},['user','web','Address: Seoul …'],{n:['web','AES → can decrypt later']},['web','db','Store ciphertext'],{n:['db','Cipher: reversible']}]},
{t:'저장된 데이터도 잠근다',te:'Encryption at rest with a KMS',se:'Disks and databases are encrypted with a data key, and that data key is locked by a master key in the KMS.',s:'디스크와 DB는 데이터 키로 암호화하고, 데이터 키는 KMS의 마스터 키로 다시 잠근다.',show:['web','db','kms'],e:act(['web','db'],['db','kms']),m:['DB ↔ KMS','시작할 때 한 번','디스크 · 백업','열쇠를 넣은 봉투'],
 ps:{db:'Encrypted at rest',kms:'Master key in HSM',web:'Gets decrypted rows'},
 x:'HTTPS는 "이동 중"인 데이터를 지키고, 디스크에 "저장된" 데이터는 따로 지켜야 합니다. 저장 시 암호화(encryption at rest)를 켜면 DB 파일, 백업, 디스크가 모두 AES-256으로 암호화되어, 누군가 디스크를 통째로 들고 가도 읽을 수 없습니다. 이때 쓰는 데이터 키는 KMS(Key Management Service)의 마스터 키로 한 번 더 잠가 DB 옆에 두는데, 이를 봉투 암호화(envelope encryption)라고 합니다. DB가 켜질 때 잠긴 데이터 키를 KMS에 보내면, KMS는 권한을 확인하고 기록을 남긴 뒤 메모리에서만 쓸 데이터 키를 돌려줍니다. 마스터 키 자체는 전용 보안 장비(HSM) 밖으로 절대 나오지 않습니다.',
 k:'키를 데이터 바로 옆에 두면 자물쇠 옆에 열쇠를 걸어 둔 셈입니다. KMS를 쓰면 누가 언제 어떤 키를 썼는지 남고, 권한을 끊는 순간 그 데이터는 아무도 읽을 수 없게 됩니다.',
 f:[{n:['db','Disk: AES-256']},{n:['kms','Master key stays in HSM']},['db','kms','Unwrap data key'],{n:['kms','Allowed? · logged']},['kms','db','Data key (memory only)','ack'],['web','db','SELECT address'],['db','web','Decrypted row','ack']]},
{t:'비밀번호와 API 키는 코드 밖에',te:'Keep secrets out of code',se:'Apps fetch API keys and DB passwords from a secrets manager at startup, and the values are rotated regularly.',s:'앱은 API 키와 DB 비밀번호를 비밀 저장소에서 받아 쓰고, 값은 주기적으로 바꾼다.',show:['web','db','vault','kms'],e:act(['web','vault'],['vault','kms'],['web','db']),m:['앱 ↔ 비밀 저장소','30일마다 자동 교체','API 키 · DB 비밀번호','열쇠 보관함'],
 ps:{vault:'db-password v12',kms:'Encrypts the secrets',web:'Secret in memory only',db:'Password rotated'},
 x:'코드에 DB_PASSWORD="hunter2" 같은 줄을 적어 두면, 저장소가 공개되거나 노트북을 잃어버리는 순간 비밀도 함께 새어 나갑니다. 실제로 공개 저장소에 올라간 클라우드 키는 몇 분 안에 자동 수집 봇에게 발견되곤 합니다. 그래서 비밀 값은 비밀 저장소(예: AWS Secrets Manager, HashiCorp Vault)에 넣고, 앱은 시작할 때 자기 권한으로 필요한 값만 받아 메모리에 둡니다. 비밀 저장소는 값을 KMS 키로 암호화해 보관하고 누가 언제 읽었는지 기록합니다. DB 비밀번호를 30일마다 자동으로 바꾸도록(rotation) 해 두면, 혹시 새어 나간 값도 곧 쓸모가 없어집니다.',
 k:'가장 좋은 비밀은 사람이 아예 보지 않는 비밀입니다. 자동 교체를 해 두면 개발자도 운영 DB 비밀번호를 모르기 때문에, 퇴사자나 유출된 메모를 걱정할 일이 줄어듭니다.',
 f:[{n:['web','No secrets in code']},['web','vault','Get db-password'],['vault','kms','Decrypt secret'],['kms','vault','OK','ack'],{n:['vault','Allowed: web · logged']},['vault','web','db-password (v12)','ack'],['web','db','Connect','push'],{n:['vault','Rotate every 30 days']}]}];
""" + GAP + r"""
const MLAB=['지금 일하는 곳','걸리는 시간','보호하는 것','비유'];
"""

CICD = ICONS + r"""
const SCALE=.74;
const NODES={dev:{t:'mon',scr:'git push',l:'개발자',e:'Developer',tile:'w'},ci:{t:'pipe',l:'CI 파이프라인',e:'CI pipeline',tile:'v'},reg:{t:'ctrs',l:'이미지 저장소',e:'Image registry',tile:'b'},stg:{t:'srv',chip:'STG',l:'스테이징',e:'Staging',tile:'a'},lb:{t:'split',l:'로드밸런서',e:'Load balancer',tile:'g'},blue:{t:'srv',chip:'v1',l:'블루 (v1)',e:'Blue · v1',tile:'b'},green:{t:'srv',chip:'v2',l:'그린 (v2)',e:'Green · v2',tile:'g'},mon:{t:'dash',l:'모니터링',e:'Monitoring',tile:'m'},flag:{t:'flag',l:'기능 플래그',e:'Feature flags',tile:'a'}};
const LAND={dev:[0,0],ci:[.3,0],reg:[.62,0],stg:[.96,0],mon:[0,.62],blue:[.24,1],lb:[.5,.68],green:[.76,1],flag:[1,.56]};
const PORT={dev:[.12,0],ci:[.68,0],reg:[.22,.3],stg:[.82,.3],mon:[.14,.58],flag:[.86,.6],lb:[.52,.8],blue:[.14,1],green:[.86,1]};
const ZONES=[];
const ALL=[['dev','ci'],['ci','reg'],['reg','stg'],['reg','green'],['lb','blue'],['lb','green'],['lb','mon'],['flag','green']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const PROD=['reg','lb','blue','green','mon'];
const STEPS=[
{t:'푸시하면 CI가 시작된다',te:'Push → CI builds and tests',se:'Every push starts a pipeline that builds the code and runs all the tests automatically.',s:'코드를 올릴 때마다 파이프라인이 자동으로 빌드하고 테스트를 돌린다.',show:['dev','ci'],e:act(['dev','ci']),m:['CI 파이프라인','약 4분','커밋 a1f9','자동 품질 검사대'],
 ps:{dev:'Commit a1f9',ci:'1,200/1,200 passed'},
 x:'CI(Continuous Integration, 지속적 통합)는 여러 사람이 고친 코드를 자주 합치면서, 합칠 때마다 기계가 자동으로 검사하게 하는 방식입니다. 개발자가 git push를 하면 GitHub Actions 같은 도구가 깨끗한 새 컴퓨터를 빌려 코드를 받아 오고, 문법 검사(lint), 빌드, 단위 테스트 1,200개를 차례로 실행합니다. 처음 올린 커밋 a1f8은 87번 테스트가 실패해 빨간불이 켜졌고, main 브랜치에 합쳐지지 못했습니다. 개발자가 버그를 고쳐 a1f9를 다시 올리자 약 4분 만에 모든 테스트가 통과했습니다. 덕분에 "내 컴퓨터에서는 됐는데" 같은 문제가 합치기 전에 드러납니다.',
 k:'변경을 작게, 자주 합칠수록 문제를 찾기 쉽습니다. 한 달 치 변경을 한꺼번에 합치면 어느 줄이 문제인지 찾는 데만 며칠이 걸릴 수 있습니다.',
 f:[['dev','ci','git push · a1f8','push'],{n:['ci','Test #87 failed']},['ci','dev','Merge blocked','ack'],['dev','ci','git push · a1f9 (fix)','push'],{n:['ci','Lint · build · 1,200 tests']},['ci','dev','All green · 4 min','ack']]},
{t:'한 번 만든 이미지를 어디서나',te:'Build once: a container image',se:'CI packages the app into a container image tagged with the commit and stores it in a registry.',s:'CI는 앱을 커밋 번호가 붙은 컨테이너 이미지로 묶어 이미지 저장소에 올린다.',show:['dev','ci','reg'],e:act(['ci','reg']),m:['CI → 이미지 저장소','약 1분','이미지 shop:a1f9','밀키트 포장'],
 ps:{ci:'Built shop:a1f9',reg:'shop:a1f9 · 180 MB'},
 x:'테스트를 통과하면 CI는 앱과 필요한 라이브러리, 실행 환경을 하나의 컨테이너 이미지로 묶습니다. 이 결과물을 아티팩트(artifact)라고 부르고, "shop:a1f9"처럼 커밋 번호를 이름표로 붙여 이미지 저장소(registry)에 올립니다. 크기는 보통 100~300 MB이고, 여기서는 180 MB입니다. 이후 스테이징과 운영 서버는 코드를 다시 빌드하지 않고 이 똑같은 이미지를 받아 실행합니다. 그래서 테스트한 것과 실제로 배포되는 것이 한 비트도 다르지 않습니다.',
 k:'이미지에 커밋 번호가 붙어 있으니 "지금 운영에서 도는 코드가 정확히 무엇인지" 언제든 알 수 있고, 문제가 생기면 이전 번호의 이미지로 곧바로 되돌릴 수 있습니다.',
 f:[{n:['ci','docker build']},['ci','reg','shop:a1f9 · 180 MB','push'],{n:['reg','a1f9, a1f8, a1f7 …']}]},
{t:'스테이징에서 리허설',te:'Staging: a dress rehearsal',se:'The image runs first in staging, a copy of production, where end-to-end tests click through real flows.',s:'이미지는 운영과 똑같이 꾸민 스테이징에서 먼저 돌며, 실제 흐름을 처음부터 끝까지 시험받는다.',show:['dev','ci','reg','stg'],e:act(['reg','stg']),m:['스테이징','약 8분','같은 이미지 a1f9','본공연 전 리허설'],
 ps:{reg:'shop:a1f9',stg:'a1f9 · 40/40 E2E'},
 x:'스테이징(staging)은 운영과 같은 설정, 같은 종류의 DB와 네트워크를 갖춘 리허설 무대입니다. 저장소에서 shop:a1f9 이미지를 받아 띄운 뒤, 자동화된 E2E 테스트가 실제 사용자처럼 "회원가입 → 장바구니 → 결제"를 끝까지 눌러 봅니다. 단위 테스트가 부품 하나하나를 본다면, E2E 테스트는 조립을 마친 차를 실제로 몰아 보는 셈입니다. 시나리오 40개가 약 8분 동안 모두 통과하면 운영으로 내보낼 준비가 끝납니다. 여기까지 자동으로 가져다 놓는 것을 Continuous Delivery, 운영 배포까지 자동으로 하는 것을 Continuous Deployment라고 하며, 둘 다 줄여서 CD라고 부릅니다.',
 k:'스테이징은 운영의 "복사본"이어야 의미가 있습니다. 설정이나 데이터 크기가 크게 다르면, 스테이징에서 멀쩡하던 변경이 운영에서 터지기 쉽습니다.',
 f:[['reg','stg','Pull shop:a1f9'],{n:['stg','Running a1f9']},{n:['stg','Sign-up ✓ cart ✓ pay ✓']},{n:['stg','40/40 scenarios passed']}]},
{t:'블루-그린 배포',te:'Blue-green: switch all at once',se:'Version 2 starts next to version 1, and the load balancer moves all traffic in one flip.',s:'v2를 v1 옆에 따로 띄워 두고, 로드밸런서가 트래픽을 한 번에 옮긴다.',show:PROD,e:act(['reg','green'],['lb','blue'],['lb','green']),m:['로드밸런서','전환 1초 미만','v1 · v2 두 벌','무대 두 개'],
 ps:{lb:'100% → green',blue:'v1 · standby',green:'v2 · 100% traffic'},
 x:'블루-그린(blue-green) 배포는 운영 환경을 두 벌 준비합니다. 지금 사용자를 받는 블루(v1)는 그대로 두고, 옆의 그린에 새 이미지 v2를 띄워 상태 검사(health check)를 통과할 때까지 기다립니다. 준비가 끝나면 로드밸런서 설정 하나만 바꿔 트래픽 100%를 그린으로 옮기는데, 이 전환은 1초도 걸리지 않습니다. 문제가 보이면 다시 블루로 돌리면 되니 롤백도 똑같이 빠릅니다. 대신 전환하는 동안 서버를 두 배로 띄워 두어야 해서 그 시간만큼 비용이 두 배가 됩니다.',
 k:'사용자 입장에서는 서버가 내려가는 순간이 없습니다. 다만 DB는 블루와 그린이 함께 쓰므로, DB 구조를 바꿀 때는 v1과 v2가 둘 다 동작하도록 여러 단계로 나눠 바꿉니다.',
 f:[{n:['blue','v1 · 100% traffic']},['reg','green','Deploy shop:a1f9','push'],{n:['green','Health check ✓']},{n:['lb','Switch blue → green']},['lb','green','100% traffic','push'],{n:['blue','Standby for rollback']}]},
{t:'카나리 배포: 조금씩 늘린다',te:'Canary: 5% → 50% → 100%',se:'Send 5% of users to v2, compare error rates, then widen to 50% and 100%.',s:'사용자 5%만 v2로 보내 오류율을 비교하고, 괜찮으면 50%, 100%로 늘린다.',show:PROD,e:act(['lb','blue'],['lb','green'],['lb','mon']),m:['로드밸런서 ↔ 모니터링','약 20~30분','v2 비율 5→50→100%','탄광의 카나리아'],
 ps:{lb:'v2: 5 → 50 → 100%',green:'v2 · 100% traffic',mon:'Error rate 0.2%',blue:'v1 · 0% traffic'},
 x:'카나리(canary) 배포라는 이름은 옛날 광부들이 카나리아를 먼저 탄광에 데려가 유독 가스를 알아챘던 데서 왔습니다. 새 버전 v2를 서버 몇 대에만 올리고, 로드밸런서는 요청의 5%만 v2로 보냅니다. 모니터링은 v1과 v2의 오류율과 응답 시간을 나란히 비교하는데, 10분 동안 v2의 오류율이 0.2%로 v1과 같다면 50%로, 다시 10분 뒤 100%로 늘립니다. 혹시 문제가 있더라도 피해는 처음 5%의 사용자에게만 갑니다. 블루-그린보다 느리지만, 실제 사용자 트래픽으로 조심스럽게 확인할 수 있습니다.',
 k:'"괜찮다"의 기준은 배포 전에 숫자로 정해 둡니다. 예를 들어 오류율 1% 미만, 느린 쪽 1% 요청의 응답 시간(p99) 300 ms 미만처럼 정해 두면, 사람이 아니라 시스템이 판단할 수 있습니다.',
 f:[['lb','green','5% → v2','push'],['lb','mon','v1 0.2% · v2 0.2%'],{n:['mon','v2 healthy · 10 min']},['lb','green','50% → v2','push'],{n:['mon','Still 0.2%']},['lb','green','100% → v2','push'],{n:['blue','v1 retired']}]},
{t:'문제가 보이면 자동으로 되돌린다',te:'Automatic rollback',se:'When v2\'s error rate jumps past the limit, traffic goes back to v1 without waiting for a human.',s:'v2의 오류율이 기준을 넘으면, 사람을 기다리지 않고 트래픽을 v1으로 돌려보낸다.',show:PROD,e:act(['lb','blue'],['lb','green'],['lb','mon']),st:{green:'dead'},m:['모니터링 → 로드밸런서','약 1분','v1으로 복귀','비상 브레이크'],
 ps:{mon:'Alert: v2 errors 4%',lb:'Rolled back · v2 0%',green:'v2 failed · 0%',blue:'v1 · 100% again'},
 x:'만약 v2에 결제 버그가 숨어 있었다면 어떻게 될까요? 5%를 v2로 보내자마자 결제 API의 오류율이 0.2%에서 4%로 뛰었습니다. 미리 정한 기준(1%)을 3분 연속 넘자 모니터링이 경보를 울리고, 배포 도구는 자동으로 v2로 가는 비율을 0%로 되돌립니다. v1이 아직 그대로 떠 있으니 되돌리는 데는 1분이면 충분하고, 영향을 받은 사람은 5% 사용자의 몇 분뿐입니다. 이후 개발자는 로그를 보고 원인을 고쳐 다시 파이프라인을 태웁니다.',
 k:'롤백이 쉬워야 배포가 두렵지 않습니다. 하루에 수십 번 배포하는 회사들은 실수를 안 하는 것이 아니라, 실수를 빨리 알아채고 빨리 되돌리는 장치를 갖추고 있습니다.',
 f:[['lb','green','5% → v2','push'],['lb','mon','v2 errors 4%'],{n:['mon','4% > 1% for 3 min']},['mon','lb','Roll back!','ack'],{n:['lb','v2: 5% → 0%']},['lb','blue','100% → v1','push'],{n:['green','v2 drained']}]},
{t:'배포와 공개를 나눈다',te:'Feature flags: deploy ≠ release',se:'New code ships switched off behind a flag, then you turn it on for chosen users without a new deploy.',s:'새 기능은 플래그 뒤에 꺼진 채 배포되고, 다시 배포하지 않고 원하는 사용자에게만 켤 수 있다.',show:['lb','green','mon','flag'],e:act(['flag','green'],['lb','green'],['lb','mon']),m:['기능 플래그 → 서버','몇 초','새 결제 화면 10%','조명 스위치'],
 ps:{flag:'newCheckout: 10%',green:'v2 · new code off',mon:'Conversion +3%'},
 x:'기능 플래그(feature flag)는 코드 안에 "if (flags.newCheckout) { 새 결제 화면 } else { 옛 화면 }" 같은 스위치를 넣어 두는 방법입니다. 새 결제 화면 코드는 운영에 이미 배포되어 있지만, 플래그가 꺼져 있어 아무도 보지 못합니다. 그다음 플래그 서비스에서 "사내 직원만", "사용자 10%만"처럼 대상을 골라 켜면, 서버는 몇 초 안에 바뀐 값을 받아 반영합니다. 문제가 생기면 다시 배포할 필요 없이 스위치만 끄면 1초 만에 옛 화면으로 돌아갑니다. 이렇게 "코드를 내보내는 배포"와 "사용자에게 보여 주는 공개"를 따로 움직일 수 있습니다.',
 k:'다 쓴 플래그는 꼭 지워야 합니다. 플래그가 수백 개 쌓이면 어떤 조합이 실제로 켜져 있는지 아무도 모르는, 또 다른 위험이 됩니다.',
 f:[{n:['green','New checkout: shipped, off']},['flag','green','newCheckout: staff','push'],{n:['green','Staff see new page']},['flag','green','newCheckout: 10%','push'],['lb','mon','Conversion +3%'],{n:['flag','Kill switch ready']}]}];
""" + GAP + r"""
const MLAB=['지금 일하는 곳','걸리는 시간','배포되는 것','비유'];
"""

URLSHORT = ICONS + r"""
const SCALE=.8;
const NODES={user:{t:'ph',l:'사용자',e:'User',tile:'a'},api:{t:'link',l:'단축 서비스',e:'Shortener service',tile:'g'},idg:{t:'idgen',num:'125',l:'ID 발급기',e:'ID generator',tile:'v'},cache:{t:'mem',l:'캐시',e:'Cache · Redis',tile:'a'},db:{t:'shards',l:'링크 DB',e:'Link DB',tile:'b'},q:{t:'tray',p:'m',l:'클릭 큐',e:'Click queue',tile:'m'},stats:{t:'bars',l:'클릭 통계',e:'Click analytics',tile:'w'}};
const LAND={user:[0,.5],api:[.34,.5],idg:[.12,0],cache:[.7,0],db:[1,.5],q:[.62,1],stats:[1,1]};
const PORT={user:[.14,0],idg:[.86,0],api:[.5,.32],cache:[.13,.62],db:[.87,.62],q:[.2,1],stats:[.8,1]};
const ZONES=[];
const ALL=[['user','api'],['api','idg'],['api','cache'],['api','db'],['api','q'],['q','stats']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const SHOW=['user','api','idg','cache','db','q','stats'];
const STEPS=[
{t:'무엇을 만들지 먼저 정한다',te:'Requirements first',se:'Make long URLs short, redirect fast, keep links for years, and count clicks.',s:'긴 주소를 짧게 만들고, 빠르게 이동시키고, 오래 보관하고, 클릭 수를 센다.',show:SHOW,e:act(...ALL),m:['설계 단계','이동 10 ms 이내','가용성 99.99%','번지수 안내판'],
 ps:{api:'Shorten + redirect',db:'Keep links 5 years',stats:'Clicks per link'},
 x:'설계를 시작할 때는 그림보다 요구 사항을 먼저 적습니다. 기능 요구 사항은 네 가지입니다. 긴 URL을 넣으면 zup.ly/aB3x9Kq 같은 짧은 주소를 돌려주고, 짧은 주소로 들어오면 원래 주소로 보내 주고, 원하면 만료일을 정할 수 있고, 클릭 수를 볼 수 있어야 합니다. 비기능 요구 사항도 정합니다. 이동은 10 ms 안에 끝나야 하고, 서비스는 99.99% 살아 있어야 하며, 만든 링크는 5년 동안 그대로 동작하고, 짧은 주소는 다음 것을 추측하기 어려워야 합니다.',
 k:'요구 사항을 좁힐수록 설계가 단순해집니다. 예를 들어 "만든 링크는 수정할 수 없다"고 정하면, 한번 쓴 값이 바뀌지 않으니 캐시를 마음껏 쓸 수 있습니다.',
 f:[{n:['user','Long URL → short']},{n:['api','zup.ly/aB3x9Kq']},{n:['cache','Redirect < 10 ms']},{n:['db','Keep 5 years']},{n:['stats','Count clicks']}]},
{t:'봉투 뒷면 계산',te:'Napkin math',se:'100 million new links a month means about 40 writes and 4,000 reads per second.',s:'한 달에 새 링크 1억 개면 초당 쓰기 약 40번, 읽기 약 4,000번이다.',show:SHOW,e:act(['user','api'],['api','cache'],['api','db']),m:['설계 단계','—','쓰기 40/s · 읽기 4,000/s','장보기 전 계산'],
 ps:{api:'~40 writes/s',cache:'~4,000 reads/s',db:'~3 TB in 5 years'},
 x:'대략적인 숫자를 먼저 구해 두면 어떤 부품이 필요한지 보입니다. 새 링크가 한 달에 1억 개라면 1억 ÷ (30일 × 86,400초)로 초당 약 40개를 쓰고, 읽기가 쓰기의 100배라면 초당 약 4,000번 이동이 일어납니다. 사람이 몰리는 시간에는 평균의 10배를 잡아 쓰기 400번, 읽기 4만 번을 견딜 수 있어야 합니다. 5년이면 링크가 60억 개이고 하나에 약 500바이트(긴 주소, 만든 사람, 날짜)이니 저장 공간은 약 3 TB입니다. 3 TB는 서버 한 대에도 들어가지만, 초당 4만 번의 읽기와 장애 대비를 생각하면 여러 대로 나누는 편이 안전합니다.',
 k:'읽기가 쓰기보다 100배 많다는 사실이 설계의 방향을 정합니다. 쓰는 쪽은 단순하게 두고, 읽는 쪽에 캐시와 복제를 집중합니다.',
 f:[{n:['user','100M new links / month']},{n:['api','≈ 40 writes/s · peak 400']},{n:['cache','≈ 4,000 reads/s · peak 40K']},{n:['db','6B links × 500 B ≈ 3 TB']}]},
{t:'짧은 코드 만들기: base62',te:'Unique IDs and base62 codes',se:'A unique number from the ID generator is written in base62, and 7 characters cover 3.5 trillion links.',s:'ID 발급기가 준 고유 번호를 62진수로 바꾸면, 7글자로 약 3.5조 개를 표현한다.',show:['user','api','idg'],e:act(['api','idg']),m:['서비스 ↔ ID 발급기','1 ms 미만','62⁷ ≈ 3.5조','번호표 뽑기'],
 ps:{idg:'Next range: 201–300',api:'ID 125 → "21"'},
 x:'짧은 코드는 숫자 0–9, 소문자 a–z, 대문자 A–Z의 62가지 글자로 씁니다(base62). 7글자면 62의 7제곱, 약 3.5조 개를 만들 수 있으니 60억 개의 링크에는 넉넉합니다. 가장 단순한 방법은 링크마다 겹치지 않는 번호를 받아 62진수로 바꾸는 것으로, 예를 들어 번호 125는 62 × 2 + 1이므로 "21"이 됩니다. 서버마다 ID 발급기에서 번호 100개(또는 1,000개)씩 묶음을 미리 받아 두면, 매번 묻지 않아도 되고 서버끼리 번호가 겹칠 일도 없습니다. 순서대로 나온 코드는 다음 링크를 짐작하기 쉬우므로, 번호를 한 번 섞는 변환을 거친 뒤 62진수로 바꾸기도 합니다.',
 k:'긴 URL을 해시해서 앞 7글자를 쓰는 방법도 있지만, 서로 다른 주소가 같은 코드를 갖는 충돌이 생기면 DB를 확인하고 다시 만들어야 합니다. 고유 번호 방식에는 그런 충돌이 처음부터 없습니다.',
 f:[['api','idg','Need a block of IDs'],['idg','api','Range 101–200','ack'],{n:['idg','Next: 201']},{n:['api','ID 125']},{n:['api','125 = 2×62 + 1 → "21"']},{n:['api','62^7 ≈ 3.5 trillion']}]},
{t:'쓰기 경로: 링크 만들기',te:'Write path: create a link',se:'The service checks the URL, takes an ID, saves code → long URL, and returns the short link.',s:'주소를 검사하고 ID로 코드를 만든 뒤, "코드 → 긴 주소"를 저장하고 짧은 주소를 돌려준다.',show:['user','api','idg','db'],e:act(['user','api'],['api','db']),m:['사용자 → 서비스 → DB','약 20 ms','초당 약 40개','주소록에 한 줄'],
 ps:{user:'Got zup.ly/aB3x9Kq',api:'~20 ms per link',db:'aB3x9Kq → long URL'},
 x:'사용자가 POST /links 요청에 긴 주소 "https://shop.example.com/sale/winter?utm=…"을 담아 보냅니다. 단축 서비스는 먼저 주소 형식이 올바른지, 위험한 사이트 목록에 없는지 검사합니다. 그다음 미리 받아 둔 번호 묶음에서 번호 하나를 꺼내 7글자 코드 "aB3x9Kq"를 만들고, DB에 코드, 긴 주소, 만든 사람, 만든 날, 만료일을 한 줄로 저장합니다. 마지막으로 "zup.ly/aB3x9Kq"를 돌려주면 끝나고, 전체 과정은 약 20 ms입니다. 같은 긴 주소가 다시 들어올 때 새 코드를 줄지, 기존 코드를 돌려줄지도 미리 정해 둡니다.',
 k:'코드가 DB의 기본 키(primary key)가 되므로, 같은 코드가 두 번 저장되려 하면 실패하도록 고유 제약을 걸어 둡니다. 어떤 버그가 있어도 링크 두 개가 한 코드를 나눠 갖지 않게 하는 마지막 안전장치입니다.',
 f:[['user','api','POST /links · long URL','push'],{n:['api','Valid · not on blocklist']},{n:['idg','Local range: no call']},{n:['api','New code: aB3x9Kq']},['api','db','aB3x9Kq → shop.example…'],['db','api','Saved','ack'],['api','user','zup.ly/aB3x9Kq','ack']]},
{t:'읽기 경로: 301과 302',te:'Redirect path: 301 vs 302',se:'GET /aB3x9Kq returns a redirect. A 301 is remembered by browsers; a 302 brings every click back to us.',s:'짧은 주소로 오면 원래 주소로 보내 준다. 301은 브라우저가 기억하고, 302는 클릭마다 우리를 거친다.',show:['user','api','db'],e:act(['user','api'],['api','db']),m:['사용자 ↔ 서비스','약 5~10 ms','초당 약 4,000번','길 안내 표지판'],
 ps:{api:'aB3x9Kq → 302',user:'Redirected to shop',db:'Lookup by code'},
 x:'누군가 zup.ly/aB3x9Kq를 누르면 브라우저는 GET /aB3x9Kq를 보냅니다. 서비스는 코드로 긴 주소를 찾아, 본문 대신 "Location: https://shop.example.com/…"이라는 헤더를 담은 리다이렉트 응답을 보내고, 브라우저는 그 주소로 다시 이동합니다. 301(Moved Permanently)을 쓰면 브라우저가 결과를 기억해 다음 클릭부터는 우리 서버에 오지 않으므로, 부하는 줄지만 클릭을 셀 수 없습니다. 302(Found)를 쓰면 클릭마다 우리를 거치므로 부하는 늘지만 모든 클릭을 셀 수 있고, 링크를 막거나 만료시킨 것도 바로 반영됩니다. 클릭 통계가 상품의 핵심이라면 302를 고릅니다.',
 k:'없는 코드라면 404를, 만료되었거나 막힌 링크라면 410(Gone)을 돌려줍니다. 410을 받은 검색 엔진은 그 주소를 더 이상 찾지 않습니다.',
 f:[['user','api','GET /aB3x9Kq','push'],['api','db','Find aB3x9Kq'],['db','api','shop.example.com/…','ack'],['api','user','302 · Location: shop…','ack'],{n:['user','Browser → shop.example']},{n:['api','301 = cached, no count']}]},
{t:'뜨거운 링크는 캐시에',te:'Cache the hot links',se:'A few links get most of the clicks, so a Redis cache answers 90% of redirects from memory.',s:'클릭은 소수의 링크에 몰리므로, Redis 캐시가 이동 요청의 90%를 메모리에서 바로 답한다.',show:['user','api','cache','db'],e:act(['user','api'],['api','cache'],['api','db']),m:['서비스 ↔ 캐시','약 1 ms','적중률 90%','자주 쓰는 물건은 책상 위에'],
 ps:{cache:'Hit rate 90%',db:'Only ~400 reads/s',api:'Redirect in ~1 ms'},
 x:'링크 클릭은 고르게 퍼지지 않습니다. 이벤트 문자나 인기 게시물에 붙은 링크 몇천 개가 전체 클릭의 대부분을 차지하고, 오래된 링크는 거의 눌리지 않습니다. 그래서 서비스는 먼저 Redis 캐시에서 코드를 찾고, 없을 때만 DB에서 읽어 캐시에 24시간 동안 넣어 둡니다(cache-aside). 메모리가 차면 가장 오래 안 쓰인 링크부터 비웁니다(LRU). 캐시 적중률이 90%라면 초당 4,000번의 읽기 중 DB까지 가는 것은 400번뿐이고, 대부분의 응답은 약 1 ms 만에 끝납니다.',
 k:'하루에 눌리는 링크가 2,000만 개, 하나에 500바이트라면 캐시는 10 GB면 충분합니다. 링크는 만든 뒤 바뀌지 않으니, 캐시가 오래된 값을 줄 걱정도 거의 없습니다.',
 f:[['user','api','GET /aB3x9Kq','push'],['api','cache','Get aB3x9Kq'],['cache','api','Hit · shop…','ack'],['api','user','302','ack'],['user','api','GET /Zq81mPc','push'],['api','cache','Get Zq81mPc'],{n:['cache','Miss']},['api','db','Find Zq81mPc'],['api','cache','Set · 24 h']]},
{t:'DB 고르기와 나누기',te:'Choosing and sharding the DB',se:'Every lookup is by code, so a key-value store fits; the 3 TB is split across shards by a hash of the code.',s:'조회는 언제나 코드로 하므로 키-값 저장소가 잘 맞고, 3 TB는 코드의 해시로 여러 샤드에 나눈다.',show:['user','api','cache','db'],e:act(['api','db']),m:['서비스 ↔ 링크 DB','약 3~5 ms','샤드 4개 × 750 GB','책장을 여러 개로'],
 ps:{db:'4 shards × 750 GB',api:'Key = short code',cache:'Misses go to DB'},
 x:'이 서비스가 DB에 묻는 질문은 언제나 "코드 aB3x9Kq의 긴 주소는?" 하나뿐입니다. 테이블끼리 조인할 일도, 복잡한 트랜잭션도 없으니 DynamoDB나 Cassandra 같은 키-값 저장소가 잘 맞고, 익숙한 MySQL이나 PostgreSQL을 샤딩해 써도 됩니다. 5년 치 3 TB를 샤드 4개에 나누면 샤드 하나에 약 750 GB입니다. 어느 샤드에 넣을지는 hash(코드) % 4처럼 코드의 해시로 정해 데이터와 요청을 고르게 퍼뜨리고, 샤드마다 복제본 2개를 두어 한 대가 고장 나도 이동이 멈추지 않게 합니다.',
 k:'만든 날짜로 샤드를 나누면 새 링크가 모두 마지막 샤드에 몰려 그 한 대만 뜨거워집니다. 고르게 섞이는 해시 키가 이런 쏠림을 막아 줍니다.',
 f:[['api','db','Get aB3x9Kq'],{n:['db','hash(aB3x9Kq) % 4 = 2']},{n:['db','Shard 2 · 750 GB']},['db','api','shop.example.com/…','ack'],{n:['db','+2 replicas per shard']}]},
{t:'클릭은 큐로, 나쁜 링크는 막는다',te:'Clicks via a queue, abuse and expiry',se:'Each click becomes an event in a queue for analytics, while expired or harmful links get a 410.',s:'클릭은 큐에 이벤트로 넣어 따로 집계하고, 만료되거나 악성인 링크는 410으로 막는다.',show:SHOW,e:act(['user','api'],['api','q'],['q','stats']),m:['서비스 → 큐 → 통계','통계는 1분 늦게','클릭 이벤트 4,000/s','영수증은 나중에 정리'],
 ps:{q:'~4,000 events/s',stats:'aB3x9Kq: 18,204',api:'Expired → 410'},
 x:'이동 응답을 보내기 전에 통계를 DB에 바로 쓰면, 초당 4,000번의 쓰기가 이동 속도를 늦춥니다. 그래서 서비스는 "aB3x9Kq, 14:02:07, 한국, 모바일" 같은 클릭 이벤트를 큐(예: Kafka)에 넣어 두고 곧바로 302를 돌려줍니다. 집계 작업자는 큐에서 이벤트를 모아 1분마다 링크별 클릭 수를 더해 통계 저장소에 씁니다. 만료일이 지난 링크에는 410을 돌려주고 밤마다 한꺼번에 정리합니다. 악성 사이트로 보내는 링크는 만들 때와 신고가 들어올 때 검사해 막고, 한 사람이 1분에 링크를 수백 개씩 만들지 못하게 처리율 제한도 겁니다.',
 k:'클릭 수는 1분 늦게 반영되어도 괜찮지만, 이동은 한순간도 늦으면 안 됩니다. 급한 일과 덜 급한 일을 큐로 갈라놓는 것이 이 단계의 핵심입니다.',
 f:[['user','api','GET /aB3x9Kq','push'],['api','q','Click event','push'],['api','user','302','ack'],['q','stats','Batch · every 1 min'],{n:['stats','aB3x9Kq: 18,204 clicks']},['user','api','GET /old42Xy','push'],['api','user','410 Gone · expired','ack'],{n:['api','Limit: 100 new links/min']}]}];
""" + GAP + r"""
const MLAB=['지금 일하는 곳','걸리는 시간','핵심 숫자','비유'];
"""

NEWSFEED = ICONS + r"""
const SCALE=.74;
const NODES={author:{t:'ph',l:'글쓴이',e:'Author · Mina',tile:'a'},celeb:{t:'ph',c:'#ffc233',l:'유명인',e:'Celebrity',tile:'a'},post:{t:'srv',chip:'P',l:'글 서비스',e:'Post service',tile:'g'},fan:{t:'fan',l:'팬아웃 작업자',e:'Fan-out workers',tile:'v'},follow:{t:'net',l:'팔로우 그래프',e:'Follow graph',tile:'b'},feedc:{t:'feed',l:'피드 캐시',e:'Feed cache',tile:'a'},feedsvc:{t:'srv',chip:'F',l:'피드 서비스',e:'Feed service',tile:'w'},reader:{t:'ph',c:'#c9b8ff',l:'읽는 사람',e:'Reader · Joon',tile:'b'},cdn:{t:'globe',l:'CDN',e:'CDN · media',tile:'m'}};
const LAND={author:[0,0],celeb:[0,0],post:[.33,0],fan:[.66,0],follow:[1,.46],cdn:[0,.5],reader:[0,1],feedsvc:[.33,1],feedc:[.66,1]};
const PORT={author:[.12,0],celeb:[.12,0],post:[.56,0],fan:[.88,.28],follow:[.72,.52],cdn:[.12,.5],feedsvc:[.36,.8],feedc:[.88,.95],reader:[.12,1]};
const ZONES=[];
const ALL=[['author','post'],['celeb','post'],['post','fan'],['fan','follow'],['fan','feedc'],['reader','feedsvc'],['feedsvc','feedc'],['feedsvc','post'],['feedsvc','follow'],['author','cdn'],['reader','cdn']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const SHOW=['author','post','fan','follow','feedc','feedsvc','reader','cdn'];
const STEPS=[
{t:'요구 사항과 숫자',te:'Requirements and numbers',se:'300 million daily users open the feed 10 times a day: about 35,000 feed reads and 600 new posts per second.',s:'하루 3억 명이 피드를 10번씩 열면 초당 읽기 약 35,000번, 새 글은 초당 약 600개다.',show:SHOW,e:act(...ALL),m:['설계 단계','피드 0.2초 이내','읽기 35,000/s · 쓰기 600/s','신문 배달'],
 ps:{feedsvc:'~35,000 reads/s',post:'~600 posts/s',follow:'200 followers avg'},
 x:'뉴스 피드는 내가 팔로우한 사람들의 새 글을 모아 보여 주는 화면입니다. 기능은 글쓰기, 피드 보기, 중요한 글 먼저 보여 주기, 끝없는 스크롤이고, 피드는 0.2초 안에 떠야 합니다. 하루 활성 사용자가 3억 명이고 한 사람이 하루 10번 피드를 열면 하루 30억 번, 초당 약 35,000번 읽습니다. 글은 하루 5,000만 개, 초당 약 600개가 올라오고 한 사람의 평균 팔로워는 200명입니다. 읽기가 쓰기보다 약 60배 많으니, 읽기를 빠르게 만드는 쪽에 무게를 둡니다.',
 k:'"새 글이 팔로워의 피드에 몇 초 늦게 떠도 되는가?"를 먼저 정해야 합니다. 몇 초의 지연을 허락하면, 글을 미리 퍼뜨려 두는 비동기 설계를 쓸 수 있습니다.',
 f:[{n:['reader','300M daily users']},{n:['feedsvc','35K feed reads/s']},{n:['post','600 new posts/s']},{n:['follow','Avg 200 followers']},{n:['feedc','Feed in < 200 ms']}]},
{t:'글을 올린다',te:'Writing a post',se:'The post service saves the post, answers the author, and hands a "new post" job to the fan-out workers.',s:'글 서비스는 글을 저장해 바로 답하고, "새 글" 작업을 팬아웃 작업자에게 넘긴다.',show:['author','post','fan','follow','feedc'],e:act(['author','post'],['post','fan']),m:['글쓴이 → 글 서비스','약 50 ms','글 번호 9381','우체국 접수'],
 ps:{author:'Posted in ~50 ms',post:'post 9381 saved',fan:'Job: fan out 9381'},
 x:'민아가 "제주도 여행 첫날!"이라는 글을 올리면, 글 서비스는 글에 고유 번호 9381을 붙여 글 DB에 저장합니다. 사진은 글 본문과 따로 저장소에 올리고 글에는 주소만 적는데, 이 부분은 마지막 단계에서 다룹니다. 저장이 끝나면 민아에게 바로 "게시 완료"를 돌려주고, 팔로워들에게 알리는 일은 메시지 큐에 넣어 팬아웃 작업자에게 맡깁니다. 덕분에 팔로워가 200명이든 2만 명이든 민아가 기다리는 시간은 약 50 ms로 같습니다.',
 k:'글 자체는 한 곳에만 저장하고, 피드에는 글 번호만 퍼뜨립니다. 글을 고치거나 지워도 한 곳만 바꾸면 모든 피드에 반영됩니다.',
 f:[['author','post','"Day 1 in Jeju!"','push'],{n:['post','Saved · post 9381']},['post','author','Posted','ack'],['post','fan','New post 9381','push'],{n:['fan','Job queued']}]},
{t:'쓸 때 퍼뜨리기 (푸시)',te:'Fan-out on write (push)',se:'Workers look up the author\'s 200 followers and add the post ID to each follower\'s feed cache.',s:'작업자가 팔로워 200명을 찾아, 각자의 피드 캐시에 글 번호를 넣어 둔다.',show:['author','post','fan','follow','feedc'],e:act(['post','fan'],['fan','follow'],['fan','feedc']),m:['작업자 → 피드 캐시','몇 초 안에','캐시 쓰기 12만/s','집집마다 신문 넣기'],
 ps:{follow:'Mina: 200 followers',fan:'120K cache writes/s',feedc:'500 IDs per user'},
 x:'팬아웃 작업자는 팔로우 그래프에서 민아의 팔로워 200명을 가져옵니다. 그리고 팔로워마다 Redis에 있는 피드 캐시 목록의 맨 앞에 9381을 끼워 넣습니다. 피드 캐시는 사용자마다 최근 글 번호 500개 정도만 들고 있는 목록으로, 번호 하나가 8바이트이니 한 사람당 4 KB, 3억 명이면 약 1.2 TB입니다. 초당 600개의 글이 평균 200명에게 퍼지니 초당 12만 번의 캐시 쓰기가 일어나지만, 작업자를 늘려 나눠 처리하면 됩니다. 글을 쓰는 순간 미리 일을 해 두는 방식이라 "푸시(push) 모델"이라고 부릅니다.',
 k:'쓰는 비용을 조금 더 내고 읽는 비용을 거의 없애는 거래입니다. 하루 30억 번의 피드 열기가 미리 만든 목록을 꺼내기만 하면 됩니다.',
 f:[['fan','follow','Followers of Mina?'],['follow','fan','200 user IDs','ack'],['fan','feedc','9381 → Joon','push'],['fan','feedc','9381 → Sora','push'],['fan','feedc','9381 → … ×198','push'],{n:['feedc','200 feeds updated']}]},
{t:'피드 열기: 미리 만든 목록',te:'Reading a precomputed feed',se:'The feed service reads 20 post IDs from the cache, fetches those posts, and returns the page in about 50 ms.',s:'피드 서비스는 캐시에서 글 번호 20개를 꺼내 내용을 붙여, 약 50 ms 만에 돌려준다.',show:['post','feedc','feedsvc','reader'],e:act(['reader','feedsvc'],['feedsvc','feedc'],['feedsvc','post']),m:['피드 서비스 ↔ 캐시','약 50 ms','글 번호 20개','미리 싸 둔 도시락'],
 ps:{feedc:'Joon: 500 post IDs',feedsvc:'Page ready ~50 ms',reader:'Sees post 9381'},
 x:'준이 앱을 열면 피드 서비스는 준의 피드 캐시에서 맨 앞 글 번호 20개를 읽습니다. 번호만으로는 화면을 그릴 수 없으니, 글 서비스에 번호 20개를 한 번에 보내 본문, 글쓴이 이름, 좋아요 수를 받아 옵니다. 지워진 글이나 준이 차단한 사람의 글은 이때 걸러냅니다. 캐시 조회 1 ms에 글 정보 조회 10~20 ms를 더해도 약 50 ms면 첫 화면이 완성됩니다. 피드를 열 때 "누가 무엇을 썼나"를 찾아다닐 필요가 전혀 없습니다.',
 k:'인기 있는 글은 수많은 피드에 동시에 들어 있습니다. 글 본문을 따로 캐시해 두면 같은 글을 수만 번 DB에서 읽지 않아도 됩니다.',
 f:[['reader','feedsvc','GET /feed','push'],['feedsvc','feedc','Top 20 IDs for Joon'],['feedc','feedsvc','9381, 9377, …','ack'],['feedsvc','post','Get 20 posts'],['post','feedsvc','Posts + likes','ack'],['feedsvc','reader','Feed page 1','ack']]},
{t:'읽을 때 모으기 (풀)',te:'Fan-out on read (pull)',se:'The other way: at read time, gather recent posts from everyone you follow and merge them.',s:'반대 방법: 피드를 열 때 팔로우한 사람들의 최근 글을 모아 합친다.',show:['post','follow','feedsvc','reader'],e:act(['reader','feedsvc'],['feedsvc','follow'],['feedsvc','post']),m:['피드 서비스 ↔ 그래프 · 글','약 400 ms','조회 300번','그때그때 장보기'],
 ps:{follow:'Joon follows 300',feedsvc:'Merging 300 lists',reader:'Waits ~400 ms'},
 x:'풀(pull) 모델은 미리 퍼뜨리지 않습니다. 준이 피드를 열면 그제야 팔로우 그래프에서 준이 팔로우하는 300명을 찾고, 그 300명의 최근 글을 모아 시간순으로 합친 뒤 20개를 잘라 보여 줍니다. 글을 쓸 때는 할 일이 거의 없고, 피드를 거의 열지 않는 사람을 위해 캐시를 채워 둘 필요도 없습니다. 하지만 열 때마다 300명 분의 조회와 정렬이 필요해 응답이 수백 ms로 늘어나고, 초당 35,000번 열리면 DB가 버티기 어렵습니다. 그래서 보통은 푸시가 유리하고, 풀은 특별한 경우에 씁니다.',
 k:'푸시는 "쓰기가 무겁고 읽기가 가벼운" 방식, 풀은 "쓰기가 가볍고 읽기가 무거운" 방식입니다. 서비스의 읽기와 쓰기 비율이 어느 쪽을 고를지 알려 줍니다.',
 f:[['reader','feedsvc','GET /feed','push'],['feedsvc','follow','Who does Joon follow?'],['follow','feedsvc','300 accounts','ack'],['feedsvc','post','Recent posts × 300'],{n:['feedsvc','Merge + sort 300 lists']},['feedsvc','reader','Feed (slow · ~400 ms)','ack']]},
{t:'유명인 문제와 하이브리드',te:'The celebrity problem → hybrid',se:'Pushing one star\'s post into 50 million feeds is too slow, so star posts are pulled at read time and merged in.',s:'팔로워 5,000만 명에게 푸시하면 너무 느리므로, 유명인의 글만 읽을 때 끌어와 섞는다.',show:['celeb','post','fan','follow','feedc','feedsvc','reader'],e:act(['celeb','post'],['post','fan'],['reader','feedsvc'],['feedsvc','feedc'],['feedsvc','post']),m:['피드 서비스','약 60 ms','기준: 팔로워 10만 명','배달 대신 포장'],
 ps:{celeb:'50M followers',fan:'Stars: no fan-out',feedsvc:'Push + pull merged'},
 x:'팔로워가 5,000만 명인 가수가 글 하나를 올리면, 푸시 모델에서는 피드 캐시 쓰기가 5,000만 번 일어납니다. 작업자가 초당 10만 번 쓴다 해도 8분이 넘게 걸리고, 그동안 다른 사람들의 글은 뒤에서 기다려야 합니다. 그래서 대부분의 서비스는 둘을 섞습니다. 팔로워가 일정 수(예: 10만 명) 이상인 계정은 푸시하지 않고, 피드를 열 때 내가 팔로우하는 유명인 몇 명의 최근 글만 따로 가져와 캐시의 목록과 합칩니다. 보통 사람은 푸시, 유명인은 풀인 셈입니다.',
 k:'한 사람이 팔로우하는 유명인은 많아야 수십 명이라, 읽을 때 끌어오는 비용이 작습니다. 무거운 일을 "누가, 몇 번 하게 되는지" 따져서 나누는 것이 핵심입니다.',
 f:[['celeb','post','New song out!','push'],{n:['fan','50M writes ≈ 8 min']},{n:['post','Star: skip fan-out']},['reader','feedsvc','GET /feed','push'],['feedsvc','feedc','Pushed IDs'],['feedsvc','post','Recent star posts'],{n:['feedsvc','Merge pushed + pulled']},['feedsvc','reader','Feed','ack']]},
{t:'순서 정하기와 커서',te:'Ranking and cursor pagination',se:'Candidate posts are scored and sorted, and the next page is asked for with a cursor, not a page number.',s:'후보 글에 점수를 매겨 정렬하고, 다음 페이지는 페이지 번호 대신 커서로 요청한다.',show:['post','feedc','feedsvc','reader'],e:act(['reader','feedsvc'],['feedsvc','feedc']),m:['피드 서비스 ↔ 앱','페이지당 약 50 ms','후보 500개 → 20개','책갈피'],
 ps:{feedc:'5 new posts on top',feedsvc:'Ranked 500 → top 20',reader:'cursor = 9377'},
 x:'시간순만으로는 친한 친구의 글이 묻히기 쉬워서, 많은 서비스가 후보 글 수백 개에 점수를 매겨 정렬합니다. 점수는 얼마나 최근 글인지, 좋아요와 댓글이 얼마나 빨리 붙는지, 내가 그 사람과 얼마나 자주 주고받았는지 같은 신호를 섞어 계산합니다. 스크롤을 내려 다음 20개를 가져올 때 "page=2"처럼 번호로 요청하면, 그사이 새 글 5개가 맨 앞에 끼어들어 이미 본 글 5개가 다시 나옵니다. 그래서 "9377 다음부터 20개"처럼 마지막으로 본 위치를 커서(cursor)로 넘깁니다. 커서 방식은 새 글이 들어와도 겹치거나 빠지는 글이 없고, 아주 깊이 내려가도 느려지지 않습니다.',
 k:'커서는 보통 서버가 만든 알아보기 어려운 문자열(예: "eyJpZCI6OTM3N30")로 주고, 앱은 그 값을 그대로 돌려보내기만 합니다. 그래서 서버가 내부 방식을 바꿔도 앱을 고칠 필요가 없습니다.',
 f:[['feedsvc','feedc','500 candidates'],{n:['feedsvc','Score: recency · likes · friends']},['feedsvc','reader','Page 1 · next=9377','ack'],{n:['reader','Scroll down']},{n:['feedc','5 new posts arrive']},['reader','feedsvc','GET /feed?cursor=9377','push'],['feedsvc','reader','Page 2 · no repeats','ack']]},
{t:'사진과 영상은 CDN으로',te:'Photos and videos through a CDN',se:'Media is uploaded once and served from CDN servers near each reader; the feed carries only URLs.',s:'사진과 영상은 한 번 올린 뒤 읽는 사람 가까운 CDN에서 내려주고, 피드에는 주소만 담는다.',show:['author','post','cdn','feedsvc','reader'],e:act(['author','cdn'],['reader','cdn'],['reader','feedsvc']),m:['앱 ↔ CDN','약 20 ms','4 MB → 300 KB','동네 물류 창고'],
 ps:{author:'Uploaded 4 MB',cdn:'Cached near readers',reader:'640 px · 300 KB'},
 x:'사진 한 장은 2~5 MB로, 글 본문보다 수천 배 큽니다. 그래서 앱은 사진을 글 서비스가 아니라 객체 저장소(예: S3)에 직접 올리고, 처리 작업이 작은 썸네일부터 원본까지 여러 크기로 줄여 둡니다. 피드에는 "cdn.zuply.kr/p/9381_640.jpg" 같은 주소만 들어가고, 읽는 사람의 앱은 그 주소로 가장 가까운 CDN 서버에서 사진을 받습니다. 서울 사용자는 서울의 CDN 서버에서 약 20 ms 만에 받고, 원본 저장소까지 가는 일은 처음 한 번뿐입니다. 휴대폰 화면 폭에 맞춘 640픽셀 사진은 300 KB 정도라, 원본보다 데이터를 10분의 1 넘게 아낄 수 있습니다.',
 k:'피드 서버가 큰 파일을 직접 나르지 않으니, 피드 서버 몇십 대로도 초당 35,000번의 요청을 감당할 수 있습니다. 무거운 짐은 그 일을 가장 잘하는 곳에 맡깁니다.',
 f:[['author','cdn','jeju.jpg · 4 MB','push'],{n:['cdn','160 / 640 / 1080 px']},['reader','feedsvc','GET /feed','push'],['feedsvc','reader','post 9381 + image URL','ack'],['reader','cdn','GET 9381_640.jpg'],['cdn','reader','Image · 300 KB','ack']]}];
""" + GAP + r"""
const MLAB=['지금 일하는 곳','걸리는 시간','핵심 숫자','비유'];
"""

out.update({
    "encryption": lesson(TPL, title="암호화와 비밀 관리", h1="데이터는 어떻게 비밀을 지킬까",
                         lead="자물쇠 아이콘 뒤에서는 무슨 일이 일어날까요? 대칭 키와 공개 키, 인증서와 TLS 핸드셰이크, 해시, 저장 시 암호화와 KMS, 비밀 저장소까지 7단계로 따라가 보세요.",
                         aria="암호화와 비밀 관리 구성도", note="시간과 숫자는 설명을 위한 대략값이며, 키와 값은 예시입니다.",
                         rtitle="Encryption & Secrets", data=ENCRYPTION),
    "cicd": lesson(TPL, title="CI/CD와 배포", h1="코드는 어떻게 안전하게 배포될까",
                   lead="git push 한 번이 운영 서버까지 가는 길. 자동 테스트, 컨테이너 이미지, 스테이징, 블루-그린, 카나리, 자동 롤백, 기능 플래그를 7단계로 따라가 보세요.",
                   aria="CI/CD 배포 흐름도", note="시간과 비율은 흔히 쓰는 설정 예시입니다.",
                   rtitle="CI/CD & Deployments", data=CICD),
    "urlshort": lesson(TPL, title="URL 단축기 설계", h1="짧은 주소 서비스를 설계해 보자",
                       lead="긴 주소를 zup.ly/aB3x9Kq로 줄여 주는 서비스를 처음부터 설계합니다. 요구 사항, 숫자 계산, base62, 301과 302, 캐시, 샤딩, 클릭 통계를 8단계로 따라가 보세요.",
                       aria="URL 단축 서비스 구성도", note="트래픽과 용량은 설계 연습을 위한 가정입니다.",
                       rtitle="Design a URL Shortener", data=URLSHORT),
    "newsfeed": lesson(TPL, title="뉴스 피드 설계", h1="피드는 어떻게 0.2초 만에 뜰까",
                       lead="팔로우한 사람들의 새 글이 한 화면에 모이기까지. 푸시와 풀, 유명인 문제, 피드 캐시, 순위와 커서, CDN을 8단계로 따라가 보세요.",
                       aria="뉴스 피드 구성도", note="사용자 수와 트래픽은 설계 연습을 위한 가정입니다.",
                       rtitle="Design a News Feed", data=NEWSFEED),
})
