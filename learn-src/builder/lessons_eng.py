# Engineering-practice lessons: authorization, testing, high- & low-level design.
# Executed by build_one.py / build_lessons.py. ENG_ICONS holds the custom isometric drawings.

ENG_ICONS = r"""
const DEV_EXTRA=(n,s)=>{let g='',top;const f1=v=>(+v).toFixed(1),OL='var(--ol)',
 PAL=p=>[`url(#t-${p})`,`var(--${p}3)`,`var(--${p}4)`],PAPER=['#ffffff','#eef2f5','#d3dbe1'],WOOD=['#e2b378','#c08a4e','#9c6c38'],
 KRAFT=['#dcae74','#c9975c','#b07d45'],STEEL=['#d9dfe4','#aab4bc','#8a959e'],
 T=(u,v)=>`translate(${f1(u-v)} ${f1((u+v)*ISO)})`,Pt=(u,v,z=0)=>[u-v,(u+v)*ISO-z],
 TX=(x,y,sz,c,t)=>`<text x="${f1(x)}" y="${f1(y)}" style="font:700 ${f1(sz)}px 'Space Grotesk',sans-serif;fill:${c};text-anchor:middle;dominant-baseline:central">${t}</text>`,
 LEG=(a,b,w,c='#aab4bc')=>{const d=`M${f1(a[0])} ${f1(a[1])}L${f1(b[0])} ${f1(b[1])}`;return `<path d="${d}" stroke="${OL}" stroke-width="${f1(w+2.4)}" stroke-linecap="round"/><path d="${d}" stroke="${c}" stroke-width="${f1(w)}" stroke-linecap="round"/>`},
 CHK=(x,y,k,c='#1f9d55')=>`<path d="M${f1(x-k)} ${f1(y)}l${f1(k*.7)} ${f1(k*.7)}l${f1(k*1.3)} ${f1(-k*1.4)}" fill="none" stroke="${c}" stroke-width="${f1(Math.max(1.3,k*.5))}" stroke-linecap="round" stroke-linejoin="round"/>`;
 // person with a role badge on a lanyard
 if(n.t==='usr'){const c=n.c||'#3c82e0',hc=n.h||'#3a2a1f',hy=-s*.6,hr=s*.135,sw=s*.27,sy=-s*.4,bc=n.bc||'#ffc233';
  g=`<ellipse class="sh" cx="0" cy="${f1(s*.03)}" rx="${f1(s*.32)}" ry="${f1(s*.11)}"/>`+
   `<rect class="ol" x="${f1(-s*.045)}" y="${f1(hy+hr*.7)}" width="${f1(s*.09)}" height="${f1(sy-hy-hr*.6)}" fill="#e8b48a"/>`+
   `<path class="ol" d="M${f1(-sw)} 0V${f1(sy+s*.12)}C${f1(-sw)} ${f1(sy)} ${f1(-sw*.6)} ${f1(sy-s*.03)} 0 ${f1(sy-s*.03)}C${f1(sw*.6)} ${f1(sy-s*.03)} ${f1(sw)} ${f1(sy)} ${f1(sw)} ${f1(sy+s*.12)}V0Z" fill="${c}"/>`+
   `<path d="M${f1(s*.07)} ${f1(sy-s*.028)}C${f1(sw*.7)} ${f1(sy-s*.02)} ${f1(sw)} ${f1(sy+s*.02)} ${f1(sw)} ${f1(sy+s*.12)}V0H${f1(s*.09)}Z" fill="#000" opacity=".16"/>`+
   `<path d="M${f1(-s*.075)} ${f1(sy-s*.026)}L0 ${f1(sy+s*.07)}L${f1(s*.075)} ${f1(sy-s*.026)}" fill="#fff" stroke="${OL}" stroke-width="1.2" stroke-linejoin="round"/>`+
   `<path d="M${f1(-s*.06)} ${f1(sy-s*.01)}L${f1(-s*.03)} ${f1(sy+s*.17)}M${f1(s*.06)} ${f1(sy-s*.01)}L${f1(s*.03)} ${f1(sy+s*.17)}" stroke="#1b2a22" stroke-width="1.4" fill="none"/>`;
  const bw=s*.24,bh=s*.15,by=sy+s*.16;
  g+=`<rect class="ol" x="${f1(-bw/2)}" y="${f1(by)}" width="${f1(bw)}" height="${f1(bh)}" rx="${f1(s*.02)}" fill="#fff"/><rect x="${f1(-bw/2+1)}" y="${f1(by+1)}" width="${f1(bw-2)}" height="${f1(bh*.32)}" rx="${f1(s*.015)}" fill="${bc}"/>`+
   TX(0,by+bh*.66,s*.075,'#1b2a22',n.chip||'');
  g+=`<ellipse class="ol" cx="0" cy="${f1(hy)}" rx="${f1(hr)}" ry="${f1(hr*1.12)}" fill="#f2c29b"/>`+
   `<path d="M${f1(hr*.2)} ${f1(hy-hr*1.08)}A${f1(hr)} ${f1(hr*1.12)} 0 0 1 ${f1(hr*.2)} ${f1(hy+hr*1.1)}Q${f1(hr*.5)} ${f1(hy)} ${f1(hr*.2)} ${f1(hy-hr*1.08)}Z" fill="#c98a62" opacity=".4"/>`+
   `<path class="ol" d="M${f1(-hr*1.04)} ${f1(hy+hr*.15)}C${f1(-hr*1.2)} ${f1(hy-hr*1.5)} ${f1(hr*1.2)} ${f1(hy-hr*1.5)} ${f1(hr*1.04)} ${f1(hy+hr*.15)}Q${f1(hr*.75)} ${f1(hy-hr*.5)} ${f1(-hr*.05)} ${f1(hy-hr*.58)}Q${f1(-hr*.75)} ${f1(hy-hr*.5)} ${f1(-hr*1.04)} ${f1(hy+hr*.15)}Z" fill="${hc}"/>`+
   `<circle cx="${f1(-hr*.38)}" cy="${f1(hy+hr*.12)}" r="${f1(s*.015)}" fill="#1b2a22"/><circle cx="${f1(hr*.38)}" cy="${f1(hy+hr*.12)}" r="${f1(s*.015)}" fill="#1b2a22"/>`+
   `<path d="M${f1(-hr*.3)} ${f1(hy+hr*.55)}Q0 ${f1(hy+hr*.8)} ${f1(hr*.3)} ${f1(hy+hr*.55)}" fill="none" stroke="#a5553a" stroke-width="1.4" stroke-linecap="round"/>`;
  g=`<g transform="scale(1.12)">${g}</g>`;return {g,top:(hy-hr*1.4)*1.12}}
 // a fan of three standing documents, the front one locked
 if(n.t==='docs'){const U=s*.24,V=s*.02,Z=s*.48,z0=s*.06,W=2*U,o=s*.1,cs=['#f5a300','#2ebd6b','#3c82e0'];
  g=csh(s*.34,s*.22)+box(s*.34,s*.2,z0,0,METAL);
  [-1,0,1].forEach((k,i)=>{let lf=`<rect x="${f1(W*.1)}" y="${f1(Z*.08)}" width="${f1(W*.5)}" height="${f1(Z*.08)}" rx="1" fill="${cs[i]}"/>`+
    `<path d="M${f1(W*.8)} 0L${f1(W)} ${f1(Z*.13)}H${f1(W*.8)}Z" fill="#c4ccd2" stroke="${OL}" stroke-width=".8" stroke-linejoin="round"/>`;
   if(k===1){lf+=[.26,.36,.46,.56].map((y,j)=>`<rect x="${f1(W*.1)}" y="${f1(Z*y)}" width="${f1(W*(j%2?.55:.78))}" height="${f1(Z*.04)}" rx="1" fill="#b9c2c9"/>`).join('');
    if(n.lock){const lx=W*.72,ly=Z*.74,lw=W*.26,lh=Z*.16,r=lw*.3;
     lf+=`<path d="M${f1(lx-r)} ${f1(ly)}V${f1(ly-lh*.35)}A${f1(r)} ${f1(r)} 0 0 1 ${f1(lx+r)} ${f1(ly-lh*.35)}V${f1(ly)}" fill="none" stroke="${OL}" stroke-width="${f1(s*.045)}"/><path d="M${f1(lx-r)} ${f1(ly)}V${f1(ly-lh*.35)}A${f1(r)} ${f1(r)} 0 0 1 ${f1(lx+r)} ${f1(ly-lh*.35)}V${f1(ly)}" fill="none" stroke="#d9dfe4" stroke-width="${f1(s*.022)}"/>`+
      `<rect class="ol" x="${f1(lx-lw/2)}" y="${f1(ly)}" width="${f1(lw)}" height="${f1(lh)}" rx="${f1(lw*.12)}" fill="#ffc233"/><circle cx="${f1(lx)}" cy="${f1(ly+lh*.45)}" r="${f1(lw*.1)}" fill="#7a4a00"/>`}}
   g+=`<g transform="${T(0,k*o)}">`+box(U,V,Z,z0,PAPER,{lf})+'</g>'});
  return {g,top:(-U-V-o)*ISO-Z-z0}}
 // policy check: a shield with a tick on a small control box
 if(n.t==='shd'){const U=s*.3,V=s*.22,Zb=s*.12,w=s*.38,h=s*.46,c=n.c||'#2ebd6b',cy=-Zb-s*.07-h/2;
  const sp=k=>`M0 ${f1(cy-h/2*k)}L${f1(w/2*k)} ${f1(cy-h*.34*k)}V${f1(cy+h*.02*k)}C${f1(w/2*k)} ${f1(cy+h*.28*k)} ${f1(w*.22*k)} ${f1(cy+h*.44*k)} 0 ${f1(cy+h/2*k)}C${f1(-w*.22*k)} ${f1(cy+h*.44*k)} ${f1(-w/2*k)} ${f1(cy+h*.28*k)} ${f1(-w/2*k)} ${f1(cy+h*.02*k)}V${f1(cy-h*.34*k)}Z`;
  g=csh(U,V)+box(U,V,Zb,0,DARK,{top:`<rect x="${f1(-U*.7)}" y="${f1(-V*.25)}" width="${f1(U*1.4)}" height="${f1(V*.5)}" rx="2" fill="#15191c"/>`,
    lf:LED(2*U*.15,Zb*.5,s*.02,'#2ee58a')+LED(2*U*.27,Zb*.5,s*.02,'#2ee58a')+LED(2*U*.39,Zb*.5,s*.02,'#e5484d')})+
   `<g transform="${T(0,0)}">${box(s*.07,s*.05,s*.07,Zb,STEEL)}</g>`+
   `<path class="ol" d="${sp(1)}" fill="${c}"/><path d="M0 ${f1(cy-h/2)}L${f1(w/2)} ${f1(cy-h*.34)}V${f1(cy+h*.02)}C${f1(w/2)} ${f1(cy+h*.28)} ${f1(w*.22)} ${f1(cy+h*.44)} 0 ${f1(cy+h/2)}Z" fill="#000" opacity=".14"/>`+
   `<path d="${sp(.8)}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.4"/>`+
   `<path d="M${f1(-w*.2)} ${f1(cy+h*.02)}L${f1(-w*.04)} ${f1(cy+h*.17)}L${f1(w*.22)} ${f1(cy-h*.14)}" fill="none" stroke="#fff" stroke-width="${f1(Math.max(2.4,s*.055))}" stroke-linecap="round" stroke-linejoin="round"/>`;
  return {g,top:cy-h/2}}
 // audit log: a thick open ledger with ruled pages, ticks and a cross
 if(n.t==='book'){const U=s*.36,V=s*.27,Zc=s*.035,Zp=s*.08,c=n.c||'#7c5cff',pu=U*.94,pv=V*.9;
  let tp=`<rect x="${f1(-pu)}" y="${f1(-pv)}" width="${f1(pu*2)}" height="${f1(pv*2)}" fill="#fbfcfd"/><path d="M${f1(-pu)} 0H${f1(pu)}" stroke="#9ea9b2" stroke-width="1.6"/>`;
  for(let j=0;j<4;j++){const x=-pu*.78+j*pu*.42;tp+=`<path d="M${f1(x)} ${f1(-pv*.82)}V${f1(-pv*.12)}" stroke="#b9c2c9" stroke-width="1.6" stroke-linecap="round"/>`;
   const ok=j!==2;tp+=`<circle cx="${f1(x)}" cy="${f1(pv*.2)}" r="${f1(s*.03)}" fill="${ok?'#2ebd6b':'#e5484d'}"/><path d="M${f1(x)} ${f1(pv*.36)}V${f1(pv*.82)}" stroke="#b9c2c9" stroke-width="1.6" stroke-linecap="round"/>`}
  tp+=`<path d="M${f1(-pu*.3)} 0V${f1(pv*1.25)}" stroke="#e5484d" stroke-width="${f1(s*.04)}"/>`;
  let pg='';for(let i=1;i<5;i++)pg+=`<path d="M0 ${f1(Zp*i/5)}H${f1(2*pu)}" stroke="#c4ccd2" stroke-width=".8"/>`;
  g=csh(U,V)+box(U,V,Zc,0,[c,c,c])+box(pu,pv,Zp,Zc,['#fbfcfd','#eef2f5','#dfe5ea'],{top:tp,lf:pg,rf:pg});
  return {g,top:-(U+V)*ISO-Zc-Zp}}
 // function block with f(x) on top
 if(n.t==='fx'){const U=s*.27,V=s*.27,Z=s*.3,W=2*U,p=n.p||'v';
  const lf=TX(W*.2,Z*.5,Z*.62,'#fff','{')+TX(W*.8,Z*.5,Z*.62,'#fff','}')+
   [[.3,.36,'#ffc233'],[.48,.28,'#2ee58a'],[.66,.32,'#fff']].map(([y,w,cl])=>`<rect x="${f1(W*.32)}" y="${f1(Z*y)}" width="${f1(W*w)}" height="${f1(Z*.08)}" rx="1" fill="${cl}"/>`).join('');
  g=csh(U,V)+box(U,V,Z,0,PAL(p),{top:TX(0,0,s*.17,'var(--ink)','f(x)'),lf,rf:LED(V*.5,Z*.3,s*.022,'#2ee58a')});
  return {g,top:-(U+V)*ISO-Z}}
 // unit tests: three test tubes in a wooden rack
 if(n.t==='tube'){const U=s*.36,V=s*.13,Zr=s*.09,tr=s*.062,th=s*.48,cs=n.cs||['#2ebd6b','#2ebd6b','#2ebd6b'];
  const tube=(u,c)=>{const [x,y]=Pt(u,0,Zr),y0=y-th,yb=y-s*.01,lv=y-th*.5,ti=tr-1.3;
   return `<g transform="translate(${f1(x)} 0)"><path class="ol" d="M${f1(-tr)} ${f1(y0)}V${f1(yb-tr)}A${f1(tr)} ${f1(tr)} 0 0 0 ${f1(tr)} ${f1(yb-tr)}V${f1(y0)}Z" fill="#eef6fb"/>`+
    `<path d="M${f1(-ti)} ${f1(lv)}V${f1(yb-tr)}A${f1(ti)} ${f1(ti)} 0 0 0 ${f1(ti)} ${f1(yb-tr)}V${f1(lv)}Z" fill="${c}"/><ellipse cx="0" cy="${f1(lv)}" rx="${f1(ti)}" ry="${f1(ti*.38)}" fill="#fff" opacity=".45"/>`+
    `<circle cx="${f1(-tr*.25)}" cy="${f1(lv+th*.18)}" r="${f1(tr*.18)}" fill="#fff" opacity=".7"/><circle cx="${f1(tr*.25)}" cy="${f1(lv+th*.3)}" r="${f1(tr*.12)}" fill="#fff" opacity=".7"/>`+
    `<path d="M${f1(-tr*.55)} ${f1(y0+th*.1)}V${f1(lv-th*.05)}" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/>`+
    `<ellipse class="ol" cx="0" cy="${f1(y0)}" rx="${f1(tr*1.18)}" ry="${f1(tr*.42)}" fill="#fff"/></g>`};
  const post=u=>`<g transform="${T(u,0)}">${box(s*.03,V*.55,th*.3,Zr,WOOD)}</g>`;
  g=csh(U,V)+box(U,V,Zr,0,WOOD)+post(-U+s*.03)+[-U*.6,0,U*.6].map((u,i)=>tube(u,cs[i])).join('')+post(U-s*.03)+box(U,V*.55,s*.035,Zr+th*.3,WOOD);
  return {g,top:Pt(-U*.6,0,Zr)[1]-th-tr*.5}}
 // end-to-end test: a browser window with a checkout button, a cursor and a tiny robot
 if(n.t==='brw'){const U=s*.38,V=s*.03,Z=s*.44,z0=s*.2,W=2*U;
  let lf=`<rect x="${f1(W*.03)}" y="${f1(Z*.04)}" width="${f1(W*.94)}" height="${f1(Z*.92)}" rx="2" fill="#f6f8fa"/><rect x="${f1(W*.03)}" y="${f1(Z*.04)}" width="${f1(W*.94)}" height="${f1(Z*.17)}" rx="2" fill="#d6dce1"/>`+
   ['#e5484d','#f5a300','#2ebd6b'].map((c,i)=>`<circle cx="${f1(W*(.08+i*.05))}" cy="${f1(Z*.125)}" r="${f1(Z*.03)}" fill="${c}"/>`).join('')+
   `<rect x="${f1(W*.26)}" y="${f1(Z*.08)}" width="${f1(W*.66)}" height="${f1(Z*.09)}" rx="${f1(Z*.045)}" fill="#fff"/>`+
   [.29,.47].map(y=>`<rect x="${f1(W*.08)}" y="${f1(Z*y)}" width="${f1(W*.14)}" height="${f1(Z*.12)}" rx="1" fill="#9fc4f5"/><rect x="${f1(W*.27)}" y="${f1(Z*(y+.015))}" width="${f1(W*.42)}" height="${f1(Z*.04)}" rx="1" fill="#9ea9b2"/><rect x="${f1(W*.27)}" y="${f1(Z*(y+.07))}" width="${f1(W*.22)}" height="${f1(Z*.035)}" rx="1" fill="#c4ccd2"/>`).join('')+
   `<rect x="${f1(W*.5)}" y="${f1(Z*.69)}" width="${f1(W*.4)}" height="${f1(Z*.17)}" rx="${f1(Z*.05)}" fill="#2ebd6b" stroke="${OL}" stroke-width=".8"/><rect x="${f1(W*.58)}" y="${f1(Z*.76)}" width="${f1(W*.24)}" height="${f1(Z*.035)}" rx="1" fill="#fff"/>`;
  const cx=W*.76,cy=Z*.8,k=Z*.3;
  lf+=`<path d="M${f1(cx)} ${f1(cy)}l0 ${f1(k)}l${f1(k*.26)} ${f1(-k*.24)}l${f1(k*.18)} ${f1(k*.34)}l${f1(k*.13)} ${f1(-k*.07)}l${f1(-k*.18)} ${f1(-k*.33)}l${f1(k*.34)} ${f1(-k*.03)}Z" fill="#fff" stroke="#1b2a22" stroke-width="1.2" stroke-linejoin="round"/>`;
  const [rx,ry]=Pt(U*.62,0,z0+Z),ru=s*.075,rz=s*.09;
  const robot=`<g transform="translate(${f1(rx)} ${f1(ry)})">`+box(ru,ru*.8,rz,0,STEEL,{lf:`<circle cx="${f1(ru*.6)}" cy="${f1(rz*.45)}" r="${f1(s*.016)}" fill="#2ee58a"/><circle cx="${f1(ru*1.4)}" cy="${f1(rz*.45)}" r="${f1(s*.016)}" fill="#2ee58a"/>`})+
   `<path d="M0 ${f1(-rz-ru*1.8*ISO)}v${f1(-s*.06)}" stroke="#1b2a22" stroke-width="1.4"/>`+LED(0,-rz-ru*1.8*ISO-s*.07,s*.02,'#e5484d')+'</g>';
  g=csh(s*.3,s*.2)+box(s*.22,s*.15,s*.035,0,DARK)+box(s*.04,s*.03,z0-s*.035,s*.035,DARK)+box(U,V,Z,z0,DARK,{lf})+robot;
  return {g,top:ry-rz-ru*1.8*ISO-s*.1}}
 // test pyramid: three stacked layers
 if(n.t==='pyr'){const L=[[s*.42,'g','UNIT'],[s*.3,'b','INTEGRATION'],[s*.18,'a','E2E']],Z=s*.12;
  g=csh(s*.42,s*.42);L.forEach(([u,p,t],i)=>{const sz=Math.min(Z*.5,2*u*.8/(t.length*.62));
   g+=box(u,u,Z,i*Z,PAL(p),{lf:TX(u,Z*.52,sz,'var(--ink)',t)})});
  return {g,top:-2*s*.18*ISO-3*Z}}
 // fake service: a cardboard cut-out of a server with a FAKE tape
 if(n.t==='fake'){const U=s*.24,V=s*.018,Z=s*.56,z0=s*.04,W=2*U;
  const lf=`<rect x="${f1(W*.12)}" y="${f1(Z*.08)}" width="${f1(W*.76)}" height="${f1(Z*.78)}" rx="2" fill="#5b6670" stroke="${OL}" stroke-width=".8"/>`+
   [.16,.3,.44].map(y=>`<rect x="${f1(W*.2)}" y="${f1(Z*y)}" width="${f1(W*.44)}" height="${f1(Z*.08)}" rx="1" fill="#2a3138"/><circle cx="${f1(W*.76)}" cy="${f1(Z*(y+.04))}" r="${f1(s*.018)}" fill="#2ee58a"/>`).join('')+
   `<g transform="rotate(-16 ${f1(W*.5)} ${f1(Z*.7)})"><rect x="${f1(-W*.04)}" y="${f1(Z*.62)}" width="${f1(W*1.08)}" height="${f1(Z*.15)}" fill="#ffc233" stroke="${OL}" stroke-width=".8"/>${TX(W*.5,Z*.695,Z*.1,'#1b2a22',n.chip||'FAKE')}</g>`;
  g=csh(s*.3,s*.12)+box(s*.3,s*.1,z0,0,WOOD)+`<g transform="${T(0,-s*.07)}">${box(s*.025,s*.06,Z*.6,z0,KRAFT)}</g>`+box(U,V,Z,z0,KRAFT,{lf});
  return {g,top:-(U+V)*ISO-Z-z0}}
 // CI: a conveyor belt with packages passing under a scanner arch
 if(n.t==='belt'){const U=s*.48,V=s*.17,Z=s*.12,W=2*U,ah=s*.34;
  let tp=`<rect x="${f1(-U)}" y="${f1(-V*.75)}" width="${f1(2*U)}" height="${f1(V*1.5)}" fill="#2a3138"/>`;
  for(let i=0;i<10;i++)tp+=`<path d="M${f1(-U*.95+i*U*.21)} ${f1(-V*.75)}V${f1(V*.75)}" stroke="#4a525a" stroke-width="1.2"/>`;
  let lf='';for(let i=0;i<6;i++){const x=W*(.09+i*.164);lf+=`<circle cx="${f1(x)}" cy="${f1(Z*.5)}" r="${f1(Z*.32)}" fill="#8b97a0" stroke="${OL}" stroke-width=".8"/><circle cx="${f1(x)}" cy="${f1(Z*.5)}" r="${f1(Z*.09)}" fill="#2a3138"/>`}
  const pk=(u,p,top)=>`<g transform="${T(u,0)}">`+box(s*.09,s*.09,s*.11,Z,PAL(p),{top})+'</g>';
  const post=v=>`<g transform="${T(0,v)}">${box(s*.025,s*.025,ah,Z,STEEL)}</g>`;
  g=csh(U,V)+box(U,V,Z,0,DARK,{top:tp,lf})+pk(-U*.64,'b','')+post(-V*.85)+pk(0,'a',`<path d="M${f1(-s*.09)} 0H${f1(s*.09)}" stroke="#e5484d" stroke-width="2"/>`)+post(V*.85)+
   box(s*.035,V*.85+s*.025,s*.06,Z+ah,DARK,{rf:LED(V*.55,s*.03,s*.02,'#2ee58a')+LED(V*1.25,s*.03,s*.02,'#e5484d')})+
   pk(U*.64,'g',CHK(0,0,s*.04,'#0b5d2e'));
  return {g,top:-(s*.035+V*.85+s*.025)*ISO-Z-ah-s*.06}}
 // release: a rocket on a launch pad
 if(n.t==='rkt'){const pu=s*.3,pz=s*.08,rw=s*.12,rh=s*.56,b=-pz-s*.1,t=b-rh;
  g=csh(pu,pu)+box(pu,pu,pz,0,METAL,{top:`<circle r="${f1(pu*.55)}" fill="none" stroke="#f5a300" stroke-width="2" stroke-dasharray="4 3"/>`});
  if(n.fire!==false)g+=`<path d="M${f1(-rw*.55)} ${f1(b)}Q${f1(-rw*.4)} ${f1(b+s*.08)} 0 ${f1(b+s*.15)}Q${f1(rw*.4)} ${f1(b+s*.08)} ${f1(rw*.55)} ${f1(b)}Z" fill="#ffb020" stroke="${OL}" stroke-width="1"/><path d="M${f1(-rw*.28)} ${f1(b)}Q0 ${f1(b+s*.1)} ${f1(rw*.28)} ${f1(b)}Z" fill="#fff3b0"/>`;
  g+=`<path class="ol" d="M${f1(-rw*.82)} ${f1(b-rh*.3)}L${f1(-rw*1.55)} ${f1(b+s*.02)}L${f1(-rw*.72)} ${f1(b)}Z" fill="#e5484d"/><path class="ol" d="M${f1(rw*.82)} ${f1(b-rh*.3)}L${f1(rw*1.55)} ${f1(b+s*.02)}L${f1(rw*.72)} ${f1(b)}Z" fill="#c93a3f"/>`+
   `<path class="ol" d="M0 ${f1(t)}C${f1(rw)} ${f1(t+rh*.22)} ${f1(rw)} ${f1(t+rh*.5)} ${f1(rw*.78)} ${f1(b)}H${f1(-rw*.78)}C${f1(-rw)} ${f1(t+rh*.5)} ${f1(-rw)} ${f1(t+rh*.22)} 0 ${f1(t)}Z" fill="#f6f8fa"/>`+
   `<path d="M${f1(rw*.15)} ${f1(t+rh*.12)}C${f1(rw*.75)} ${f1(t+rh*.3)} ${f1(rw*.8)} ${f1(t+rh*.6)} ${f1(rw*.62)} ${f1(b)}H${f1(rw*.2)}Z" fill="#000" opacity=".1"/>`+
   `<path class="ol" d="M0 ${f1(t)}C${f1(rw*.48)} ${f1(t+rh*.06)} ${f1(rw*.62)} ${f1(t+rh*.14)} ${f1(rw*.66)} ${f1(t+rh*.22)}H${f1(-rw*.66)}C${f1(-rw*.62)} ${f1(t+rh*.14)} ${f1(-rw*.48)} ${f1(t+rh*.06)} 0 ${f1(t)}Z" fill="#e5484d"/>`+
   `<circle class="ol" cx="0" cy="${f1(t+rh*.45)}" r="${f1(rw*.42)}" fill="#3c82e0"/><circle cx="${f1(-rw*.13)}" cy="${f1(t+rh*.42)}" r="${f1(rw*.13)}" fill="#fff" opacity=".7"/>`+
   `<path d="M${f1(-rw*.9)} ${f1(t+rh*.72)}H${f1(rw*.9)}" stroke="#e5484d" stroke-width="${f1(s*.03)}"/>`+(n.chip?TX(0,t+rh*.86,s*.07,'#1b2a22',n.chip):'');
  return {g,top:t}}
 // requirements: a clipboard with a checklist
 if(n.t==='clip'){const U=s*.26,V=s*.03,Z=s*.52,z0=s*.06,W=2*U,done=n.done==null?2:n.done;
  let lf=`<rect x="${f1(W*.08)}" y="${f1(Z*.1)}" width="${f1(W*.84)}" height="${f1(Z*.84)}" rx="1.5" fill="#fff"/>`;
  [.28,.44,.6,.76].forEach((y,i)=>{const bx=W*.15,bs=Z*.1;lf+=`<rect x="${f1(bx)}" y="${f1(Z*y-bs/2)}" width="${f1(bs)}" height="${f1(bs)}" rx="1" fill="#fff" stroke="#55616b" stroke-width="1"/>`+
    (i<done?CHK(bx+bs*.45,Z*y,bs*.4):'')+`<rect x="${f1(W*.34)}" y="${f1(Z*y-Z*.02)}" width="${f1(W*(i%2?.4:.52))}" height="${f1(Z*.04)}" rx="1" fill="#9ea9b2"/>`});
  lf+=`<rect x="${f1(W*.3)}" y="${f1(-Z*.03)}" width="${f1(W*.4)}" height="${f1(Z*.11)}" rx="2" fill="#aab4bc" stroke="${OL}" stroke-width="1"/><circle cx="${f1(W*.5)}" cy="${f1(Z*.02)}" r="${f1(Z*.02)}" fill="#55616b"/>`;
  g=csh(s*.3,s*.14)+box(s*.3,s*.12,z0,0,DARK)+box(U,V,Z,z0,WOOD,{lf});
  return {g,top:-(U+V)*ISO-Z-z0-Z*.05}}
 // capacity check: a calculator lying flat
 if(n.t==='calc'){const U=s*.34,V=s*.26,Z=s*.09;
  let tp=`<rect x="${f1(-U*.86)}" y="${f1(-V*.84)}" width="${f1(U*1.72)}" height="${f1(V*1.68)}" rx="3" fill="#2a3138"/><rect x="${f1(-U*.8)}" y="${f1(-V*.74)}" width="${f1(U*.5)}" height="${f1(V*1.48)}" rx="2" fill="#9fd8b0" stroke="#15191c" stroke-width="1"/>`;
  for(let i=0;i<4;i++)for(let j=0;j<4;j++){const c=j===3?'#f5a300':i===3&&j<1?'#e5484d':'#5b6670';tp+=`<rect x="${f1(-U*.2+i*U*.26)}" y="${f1(-V*.72+j*V*.37)}" width="${f1(U*.2)}" height="${f1(V*.28)}" rx="1.5" fill="${c}"/>`}
  const lf=`<rect x="${f1(U*.15)}" y="${f1(Z*.3)}" width="${f1(U*.9)}" height="${f1(Z*.4)}" rx="1" fill="#15191c"/>`;
  g=csh(U,V)+box(U,V,Z,0,DARK,{top:tp,lf});
  const [dx,dy]=Pt(-U*.55,0,Z);g+=`<g transform="translate(${f1(dx)} ${f1(dy)}) matrix(1 ${ISO} -1 ${ISO} 0 0) rotate(-90)">${TX(0,0,V*.42,'#15191c',n.num||'600')}</g>`;
  return {g,top:-(U+V)*ISO-Z}}
 // cache: a fast memory block with a lightning bolt
 if(n.t==='cache'){const U=s*.3,V=s*.24,Z=s*.22,W=2*U;let tp='';
  for(let i=0;i<3;i++)for(let j=0;j<2;j++)tp+=`<rect x="${f1(-U*.82+i*U*.57)}" y="${f1(-V*.7+j*V*.76)}" width="${f1(U*.44)}" height="${f1(V*.62)}" rx="1.5" fill="#2a3138"/><path d="M${f1(-U*.78+i*U*.57)} ${f1(-V*.7+j*V*.76+V*.31)}h${f1(U*.36)}" stroke="#e0b450" stroke-width="1"/>`;
  const lf=`<path class="ol" d="M${f1(W*.56)} ${f1(Z*.1)}L${f1(W*.38)} ${f1(Z*.56)}H${f1(W*.5)}L${f1(W*.43)} ${f1(Z*.92)}L${f1(W*.66)} ${f1(Z*.42)}H${f1(W*.54)}L${f1(W*.63)} ${f1(Z*.1)}Z" fill="#fff"/>`;
  g=csh(U,V)+box(U,V,Z,0,PAL('a'),{top:tp,lf,rf:LED(V*.5,Z*.5,s*.02,'#2ee58a')+LED(V*1,Z*.5,s*.02,'#2ee58a')+LED(V*1.5,Z*.5,s*.02,'#f5a300')});
  return {g,top:-(U+V)*ISO-Z}}
 // queue: envelopes lined up on a rail, the next one highlighted
 if(n.t==='que'){const U=s*.46,V=s*.17,Z=s*.06,ev=s*.14,eh=s*.19,p=n.p||'v';
  const tp=`<path d="M${f1(-U*.85)} ${f1(V*.62)}H${f1(U*.72)}" stroke="#fff" stroke-width="2" stroke-linecap="round"/><path d="M${f1(U*.6)} ${f1(V*.45)}L${f1(U*.85)} ${f1(V*.62)}L${f1(U*.6)} ${f1(V*.79)}Z" fill="#fff"/>`;
  g=csh(U,V)+box(U,V,Z,0,PAL(p),{top:tp});
  [-.66,-.22,.22,.66].forEach((k,i)=>{const hot=i===3,c=hot?'#ffc233':'#f6f8fa',W2=2*ev;
   const rf=`<path d="M${f1(W2*.06)} ${f1(eh*.1)}L${f1(ev)} ${f1(eh*.55)}L${f1(W2*.94)} ${f1(eh*.1)}" fill="none" stroke="${hot?'#7a4a00':'#8b97a0'}" stroke-width="1.3" stroke-linejoin="round"/>`;
   g+=`<g transform="${T(k*U,-V*.15)}">`+box(s*.018,ev,eh,Z,[c,hot?'#e0a020':'#d6dce1',c],{rf})+'</g>'});
  return {g,top:(-U*.66-s*.018-ev-V*.15)*ISO-Z-eh}}
 // low-level design: a blueprint board on an easel
 if(n.t==='bp'){const U=s*.36,V=s*.025,Z=s*.44,z0=s*.16,W=2*U;
  let lf=`<rect x="${f1(W*.03)}" y="${f1(Z*.04)}" width="${f1(W*.94)}" height="${f1(Z*.92)}" fill="#2a6fd6"/>`;
  for(let i=1;i<8;i++)lf+=`<path d="M${f1(W*i/8)} ${f1(Z*.04)}V${f1(Z*.96)}" stroke="#fff" stroke-opacity=".16" stroke-width=".8"/>`;
  for(let i=1;i<5;i++)lf+=`<path d="M${f1(W*.03)} ${f1(Z*i/5)}H${f1(W*.97)}" stroke="#fff" stroke-opacity=".16" stroke-width=".8"/>`;
  const bx=(x,y,w,h)=>`<rect x="${f1(W*x)}" y="${f1(Z*y)}" width="${f1(W*w)}" height="${f1(Z*h)}" fill="#2a6fd6" stroke="#fff" stroke-width="1.3"/><path d="M${f1(W*x)} ${f1(Z*(y+h*.32))}H${f1(W*(x+w))}" stroke="#fff" stroke-width="1"/>`+
   [.55,.78].map(f=>`<path d="M${f1(W*(x+w*.12))} ${f1(Z*(y+h*f))}H${f1(W*(x+w*.7))}" stroke="#cfe0ff" stroke-width="1.2" stroke-linecap="round"/>`).join('');
  lf+=`<path d="M${f1(W*.38)} ${f1(Z*.3)}H${f1(W*.58)}M${f1(W*.23)} ${f1(Z*.52)}V${f1(Z*.73)}H${f1(W*.5)}" stroke="#ffc233" stroke-width="1.4" fill="none"/>`+bx(.08,.14,.3,.38)+bx(.58,.1,.34,.34)+bx(.5,.58,.38,.3);
  const ll=LEG(Pt(-U*.6,V,z0+Z*.3),Pt(-U*.85,V+s*.08,0),2.6,'#c08a4e'),lr=LEG(Pt(U*.6,V,z0+Z*.3),Pt(U*.85,V+s*.08,0),2.6,'#c08a4e'),lb=LEG(Pt(0,-V,z0+Z*.85),Pt(0,-s*.24,0),2.6,'#9c6c38');
  g=csh(U,s*.16)+lb+ll+lr+box(U,V,Z,z0,['#1f5fbf','#1a4f9f','#163f80'],{lf})+`<g transform="${T(0,V+s*.03)}">${box(U*1.02,s*.035,s*.025,z0-s*.025,WOOD)}</g>`;
  return {g,top:-(U+V)*ISO-Z-z0}}
 return null};
const SCALE=.8;
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
"""

# notes on the same node stay readable: wait until the previous note has been seen
ENG_GAP = r"""
STEPS.forEach(st=>{const o=[],seen={};let t=0;for(const it of st.f){if(it&&it.n){const id=it.n[0];if(seen[id]!=null&&t-seen[id]<2100){const w=2100-(t-seen[id]);o.push({w});t+=w}seen[id]=t;t+=840}else if(it&&it.w)t+=it.w+140;else t+=1000;o.push(it)}st.f=o});
"""

AUTHZ = ENG_ICONS + r"""
const NODES={ju:{t:'usr',chip:'EDIT',c:'#3c82e0',bc:'#5b9cf0',l:'준호 · 편집자',e:'Juno · editor',tile:'b'},se:{t:'usr',chip:'VIEW',c:'#2ebd6b',h:'#6b3f22',bc:'#8fdbb5',l:'서연 · 열람자',e:'Seoyeon · viewer',tile:'g'},
 app:{t:'mon',scr:'TeamDocs',l:'문서 앱',e:'Docs app',tile:'w'},api:{t:'srv',chip:'API',l:'API 서버',e:'API server',tile:'m'},pol:{t:'shd',l:'권한 검사',e:'Permission check',tile:'a'},
 docs:{t:'docs',lock:1,l:'문서 저장소',e:'Documents',tile:'b'},log:{t:'book',l:'감사 로그',e:'Audit log',tile:'v'},cal:{t:'ph',c:'#ffc233',l:'외부 앱',e:'Calendar app',tile:'a'}};
const LAND={ju:[.03,.05],se:[.04,.95],app:[.26,.5],cal:[.36,1],api:[.56,.6],pol:[.6,.02],log:[.92,.08],docs:[.92,.85]};
const PORT={ju:[.14,0],se:[.86,0],app:[.5,.3],cal:[.14,.46],api:[.5,.6],pol:[.14,.86],docs:[.88,.72],log:[.62,1]};
const ZONES=[];
const ALL=[['ju','app'],['se','app'],['app','api'],['api','pol'],['api','docs'],['pol','log'],['cal','api'],['se','api'],['ju','cal']];
const SHOW=['ju','se','app','api','pol','docs','log','cal'];
const STEPS=[
{t:'로그인 다음에 오는 질문',te:'Who you are vs. what you may do',se:'Logging in proves who you are. Permissions decide what you are allowed to do.',s:'로그인은 "누구인지"를 확인하고, 권한은 "무엇을 해도 되는지"를 정한다.',show:['ju','app','api','pol','docs'],e:act(['ju','app'],['app','api'],['api','pol'],['api','docs']),m:['권한 검사','준호 (편집자)','수정 허용','출입증과 층 권한'],
 ps:{app:'Logged in: Juno',pol:'Edit Q3 plan: OK',docs:'Q3 plan saved'},
 x:'팀 문서 앱 TeamDocs에 준호가 로그인합니다. 로그인은 "정말 준호가 맞는가"를 확인하는 일로, 인증(신분 확인)이라고 부릅니다. 이어서 준호가 "3분기 계획" 문서를 고치려 하면, 서버는 다른 질문을 합니다. "준호가 이 문서를 고쳐도 되는가?" 이 질문에 답하는 것이 인가, 곧 권한(누가 무엇을 할 수 있는지 정한 규칙) 확인입니다.',
 k:'회사 출입증을 떠올려 보세요. 출입증은 내가 누구인지 보여 줄 뿐이고, 몇 층 문이 열리는지는 따로 정해져 있습니다. 인증이 먼저, 인가가 그다음입니다.',
 f:[['ju','app','Log in'],['app','api','ID + password','push'],{n:['api','You are Juno']},['ju','app','Edit "Q3 plan"'],['app','api','PUT /docs/q3','push'],['api','pol','Can Juno edit?'],['pol','api','Yes','ack'],['api','docs','Save','push'],{n:['docs','Q3 plan saved']}]},
{t:'역할로 묶어서 정한다',te:'Roles: admin, editor, viewer',se:'Permissions are attached to roles, and each person simply gets a role. This is called RBAC.',s:'권한은 역할에 붙이고, 사람에게는 역할만 준다. 이것을 RBAC라고 한다.',show:['ju','se','app','api','pol','docs'],e:act(['se','app'],['app','api'],['api','pol'],['api','docs']),m:['권한 검사','서연 (열람자)','읽기만 허용','호텔 카드키'],
 ps:{ju:'Role: editor',se:'Role: viewer',pol:'Viewer edit: denied',docs:'Q3 plan unchanged'},
 x:'사람마다 권한을 하나하나 정하면 금방 엉킵니다. 그래서 권한은 역할(팀에서 맡은 자리)에 붙이고, 사람에게는 역할만 줍니다. TeamDocs에는 관리자, 편집자, 열람자 세 역할이 있습니다. 관리자는 모든 일, 편집자는 읽기와 쓰기, 열람자는 읽기만 할 수 있습니다. 열람자인 서연이 3분기 계획을 읽는 것은 통과하지만, 고치려 하면 검사에서 거절됩니다.',
 k:'호텔 카드키와 같습니다. 손님 카드는 자기 방만, 청소 직원 카드는 모든 객실을 엽니다. 새 직원이 오면 문마다 설정하지 않고 알맞은 카드 한 장만 주면 됩니다.',
 f:[{n:['pol','admin · editor · viewer']},['se','app','Read "Q3 plan"'],['app','api','GET /docs/q3','push'],['api','pol','Viewer may read?'],['pol','api','Yes','ack'],['api','docs','Read'],['docs','api','Q3 plan','ack'],['se','app','Edit "Q3 plan"'],['app','api','PUT /docs/q3','push'],['api','pol','Viewer may edit?'],{n:['pol','No: read only']}]},
{t:'작성자인지도 따진다',te:'Rules about the document itself',se:'Some rules look at details, such as "only the author can open a draft". This is called ABAC.',s:'역할만으로 부족하면 문서의 정보(작성자, 상태)를 보고 정한다. 이것을 ABAC라고 한다.',show:['ju','se','app','api','pol','docs'],e:act(['ju','app'],['se','app'],['app','api'],['api','pol'],['api','docs']),m:['권한 검사','준호 · 서연','작성자만 허용','내 일기장'],
 ps:{docs:'Draft · author: Juno',ju:'Edits own draft: OK',se:'Opens draft: denied'},
 x:'준호가 아직 공개하지 않은 초안 "4분기 아이디어"를 쓰고 있습니다. 팀 규칙은 "초안은 작성자만 열고 고칠 수 있다"입니다. 이 규칙은 역할이 아니라 속성(문서의 상태나 작성자 같은 정보)을 봅니다. 그래서 검사는 "이 문서가 초안이고, 요청한 사람이 작성자인가?"를 따집니다. 준호는 통과하고, 원래 읽기 권한이 있는 서연도 이 초안은 열 수 없습니다.',
 k:'일기장과 같습니다. 가족 모두 책장을 쓸 수 있어도, 일기장은 쓴 사람만 엽니다. 실제 서비스는 역할(RBAC)을 기본으로 두고, 이런 속성 규칙(ABAC)을 더해서 씁니다.',
 f:[{n:['docs','Draft · author: Juno']},['ju','app','Edit draft'],['app','api','PUT /docs/q4','push'],['api','pol','Draft? Author?'],['pol','api','Author: OK','ack'],['api','docs','Save','push'],['se','app','Open draft'],['app','api','GET /docs/q4','push'],['api','pol','Draft? Author?'],{n:['pol','Not the author: no']}]},
{t:'꼭 필요한 만큼만 준다',te:'Least privilege',se:'Give each person only the permissions they need, so a mistake or a stolen account does less harm.',s:'사람마다 꼭 필요한 권한만 준다. 실수나 계정 도용이 생겨도 피해가 작아진다.',show:['se','app','api','pol','docs'],e:act(['se','app'],['app','api'],['api','pol']),m:['권한 검사','서연 계정 (도용됨)','삭제 거절','아르바이트생의 열쇠'],
 ps:{se:'Stolen, but viewer only',pol:'Delete all: denied',docs:'All 120 docs safe'},
 x:'새로 온 서연은 문서를 읽기만 하면 되므로 열람자 역할만 받았습니다. 어느 날 서연의 비밀번호가 새어 나가, 누군가 서연 계정으로 로그인했습니다. 그 사람이 "모든 문서 삭제"를 눌러도, 열람자에게는 삭제 권한이 없어 검사에서 막힙니다. 편하다고 모두에게 관리자 역할을 줬다면 문서 120개를 한꺼번에 잃었을 것입니다. 이렇게 꼭 필요한 권한만 주는 것을 최소 권한 원칙이라고 합니다.',
 k:'아르바이트생에게 가게 열쇠 꾸러미를 통째로 주지 않고, 앞문 열쇠 하나만 주는 것과 같습니다. 맡은 일이 바뀌면 권한도 바로 바꾸고, 쓰지 않는 권한은 거둬들입니다.',
 f:[{n:['se','Password leaked']},['se','app','Delete all docs','push'],['app','api','DELETE /docs','push'],['api','pol','Viewer may delete?'],{n:['pol','No: viewers can\'t']},{n:['docs','120 docs safe']}]},
{t:'버튼을 숨겨도 서버는 확인한다',te:'Check on the server, every time',se:'Hiding a button is not enough. The server checks every request and answers 403 when it is not allowed.',s:'화면에서 버튼을 숨기는 것만으로는 부족하다. 서버가 모든 요청을 확인하고, 안 되면 403으로 답한다.',show:['se','app','api','pol','docs'],e:act(['se','api'],['api','pol']),m:['API 서버','서연 (열람자)','403 거절','뒷문 경비원'],
 ps:{app:'No Delete button',se:'Sent DELETE directly',api:'Replied 403: denied'},
 x:'TeamDocs 화면은 열람자에게 삭제 버튼을 보여 주지 않습니다. 하지만 버튼을 숨긴 것은 화면일 뿐, 서버로 가는 길은 그대로 열려 있습니다. 개발 도구를 쓰면 버튼 없이도 DELETE 요청을 서버에 직접 보낼 수 있습니다. 그래서 서버는 화면을 믿지 않고, 요청이 올 때마다 권한을 다시 확인합니다. 허락되지 않으면 403 Forbidden(누구인지는 알지만 허락할 수 없음)으로 답합니다.',
 k:'401과 403은 다릅니다. 401은 "누구신지 모르니 로그인하세요", 403은 "누구신지는 알지만 이 일은 안 됩니다"라는 뜻입니다. 버튼 숨기기는 친절이고, 서버 검사가 진짜 잠금장치입니다.',
 f:[{n:['app','No Delete button']},['se','api','DELETE /docs/q3','push'],['api','pol','Viewer may delete?'],['pol','api','No','ack'],['api','se','403 Forbidden','ack'],{n:['se','403: not allowed']}]},
{t:'다른 앱에는 범위만 빌려준다',te:'OAuth scopes for other apps',se:'A third-party app gets a token limited to what you approved, such as "read docs" only.',s:'외부 앱에는 비밀번호 대신, 허락한 범위(scope)만 담긴 토큰을 준다.',show:['ju','cal','api','pol','docs'],e:act(['ju','cal'],['cal','api'],['api','pol'],['api','docs']),m:['외부 앱 → API','준호가 허락','읽기만 허용','발레파킹 키'],
 ps:{ju:'Password not shared',cal:'Token: docs.read',pol:'Write: denied'},
 x:'준호가 회의 일정 앱에 TeamDocs를 연결하려 합니다. 일정 앱에 비밀번호를 주면, 그 앱은 준호가 할 수 있는 모든 일을 할 수 있게 됩니다. 그래서 OAuth(다른 앱에 권한의 일부만 빌려주는 표준 방법)를 씁니다. 준호가 "문서 읽기만 허락"을 누르면, 일정 앱은 docs.read 범위만 담긴 토큰(앱용 출입증 문자열)을 받습니다. 이 토큰으로 읽기는 되지만, 고치려 하면 거절됩니다.',
 k:'발레파킹 키와 비슷합니다. 직원은 차를 몰 수 있지만 트렁크는 열 수 없습니다. 준호는 언제든 토큰을 취소해서 연결을 끊을 수 있습니다.',
 f:[['cal','ju','Allow docs.read?'],['ju','cal','Allow (read only)','ack'],['cal','api','Get token'],['api','cal','Token: docs.read','ack'],['cal','api','GET /docs/q3 + token','push'],['api','pol','In scope?'],['pol','api','Read: yes','ack'],['cal','api','PUT /docs/q3 + token','push'],['api','pol','In scope?'],{n:['pol','Write: not in token']}]},
{t:'누가 무엇을 했는지 남긴다',te:'Audit logs',se:'Every allow and every deny goes into an audit log: who, what, when and the result.',s:'허용과 거절을 모두 감사 로그에 남긴다. 누가, 언제, 무엇을, 결과는 어땠는지.',show:SHOW,e:act(['api','pol'],['pol','log']),m:['감사 로그','모든 요청','덧붙이기만 가능','건물 출입 기록부'],
 ps:{pol:'Every decision logged',log:'Q3 edit: Juno 10:02',se:'Delete try: denied'},
 x:'권한 검사는 결정을 내릴 때마다 감사 로그에 한 줄을 씁니다. 한 줄에는 누가, 언제, 무엇을 하려 했는지와 허용인지 거절인지가 들어갑니다. 예를 들면 "10:02 준호, 3분기 계획 수정, 허용"처럼 남습니다. 나중에 "3분기 계획은 누가 바꿨지?" 하고 물으면 로그가 답해 줍니다. 로그는 덧붙이기만 되고 고칠 수 없게 만들어서, 관리자도 흔적을 지우지 못합니다.',
 k:'건물 출입 기록부와 같습니다. 문이 열린 기록뿐 아니라 막힌 기록도 중요합니다. 거절이 갑자기 많아지면 누군가 몰래 시도하고 있다는 신호입니다.',
 f:[{n:['pol','Decision → log']},['pol','log','10:02 Juno edit ✓','push'],['pol','log','10:05 Seoyeon delete ✗','push'],['pol','log','10:07 Calendar read ✓','push'],{n:['log','Append only']},{n:['log','Who changed Q3? Juno']}]}];
const D={ju:['준호는 편집자 역할이라 문서를 읽고 고칠 수 있는 팀원입니다.',"Juno is a teammate with the editor role, so he can read and change documents."],
 se:['서연은 열람자 역할이라 문서를 읽기만 할 수 있는 새 팀원입니다.',"Seoyeon is a new teammate with the viewer role, so she can only read documents."],
 app:['사람들이 문서를 보고 고치는 TeamDocs 화면입니다. 요청을 서버로 보냅니다.',"The TeamDocs screen where people read and edit documents. It sends requests to the server."],
 api:['모든 요청을 받는 서버입니다. 일을 하기 전에 꼭 권한 검사에 물어봅니다.',"The server that receives every request. Before doing anything, it asks the permission check."],
 pol:['역할, 작성자 같은 규칙을 보고 요청을 허용할지 거절할지 정하는 곳입니다.',"Looks at the rules, such as roles and authors, and decides whether to allow or deny a request."],
 docs:['팀의 문서가 저장된 곳입니다. 검사를 통과한 요청만 닿을 수 있습니다.',"Where the team's documents are stored. Only requests that passed the check reach them."],
 log:['허용과 거절을 하나도 빠짐없이 적어 두는 기록장입니다. 고칠 수 없습니다.',"A record of every allow and deny decision. Entries can be added but never changed."],
 cal:['준호가 연결한 외부 일정 앱입니다. 허락받은 범위의 토큰만 가집니다.',"An outside calendar app that Juno connected. It only holds a token for what he approved."]};
const XE=[
["Juno logs in to the team docs app, TeamDocs. Logging in checks that he really is Juno; this is called authentication (proving who you are). Next, Juno tries to edit the “Q3 plan” document, and the server asks a different question: “Is Juno allowed to edit this?” Answering that question is authorization, or checking permissions (the rules about who may do what).",
 "Think of an office badge. The badge only shows who you are; which floors it opens is set separately. Authentication comes first, authorization second."],
["Setting permissions person by person quickly gets messy. So permissions are attached to roles (the position someone holds in the team), and each person just gets a role. TeamDocs has three roles: admin, editor and viewer. Admins can do everything, editors can read and write, and viewers can only read. When Seoyeon, a viewer, reads the Q3 plan she is allowed, but when she tries to edit it the check says no.",
 "It is like hotel key cards. A guest card opens one room, a cleaner's card opens every room. When a new worker joins, you hand over the right card instead of setting up every door."],
["Juno is writing a draft, “Q4 ideas”, that he has not shared yet. The team rule is “only the author can open or edit a draft”. This rule looks at attributes (facts about the document, like its status and author), not at roles. So the check asks: “Is this a draft, and is the person asking its author?” Juno passes, but Seoyeon, who can normally read documents, cannot open this draft.",
 "It is like a diary. Everyone at home can use the bookshelf, but only the writer opens the diary. Real services use roles (RBAC) as the base and add attribute rules (ABAC) on top."],
["Seoyeon only needs to read documents, so she was given just the viewer role. One day her password leaks and someone else logs in as her. Even if that person presses “delete all documents”, viewers have no delete permission, so the check stops it. If everyone had been made an admin for convenience, all 120 documents would have been lost at once. Giving only the permissions that are truly needed is called the principle of least privilege.",
 "It is like giving a part-time worker only the front-door key instead of the whole key ring. When someone's job changes, change their permissions too, and take back the ones nobody uses."],
["The TeamDocs screen does not show a Delete button to viewers. But hiding the button only changes the screen; the road to the server is still open. With developer tools, anyone can send a DELETE request straight to the server without any button. So the server never trusts the screen and checks permissions again on every request. If the action is not allowed, it replies 403 Forbidden (“I know who you are, but you may not do this”).",
 "401 and 403 are different. 401 means “I don't know who you are, please log in”; 403 means “I know who you are, but this is not allowed”. Hiding buttons is a courtesy; the server check is the real lock."],
["Juno wants to connect a meeting calendar app to TeamDocs. If he gave that app his password, it could do everything Juno can do. Instead he uses OAuth (a standard way to lend another app only part of your permissions). When Juno clicks “allow reading documents only”, the calendar app receives a token (a pass string for apps) that carries only the docs.read scope. With it the app can read, but any attempt to edit is refused.",
 "It is like a valet key. The valet can drive the car but cannot open the trunk. Juno can cancel the token at any time to cut the connection."],
["Every time the permission check makes a decision, it writes one line to the audit log. Each line says who tried to do what, when, and whether it was allowed or denied. For example: “10:02 Juno, edit Q3 plan, allowed”. Later, when someone asks “who changed the Q3 plan?”, the log has the answer. The log can only be added to, never edited, so not even an admin can erase their tracks.",
 "It is like a building's entry log. Records of blocked doors matter as much as opened ones. A sudden rise in denials is a sign that someone is quietly trying to get in."]];
for(const k in D)Object.assign(NODES[k],{d:D[k][0],de:D[k][1]});XE.forEach(([a,b],i)=>Object.assign(STEPS[i],{xe:a,ke:b}));
""" + ENG_GAP + r"""
const MLAB=['지금 일하는 곳','누가','결과','비유'];
"""

TESTING = ENG_ICONS + r"""
const NODES={fn:{t:'fx',l:'할인 함수',e:'discount()',tile:'v'},mock:{t:'fake',chip:'FAKE',l:'가짜 쿠폰 서버',e:'Fake coupons',tile:'a'},ut:{t:'tube',l:'단위 테스트',e:'Unit tests',tile:'g'},
 db:{t:'db',l:'통합 테스트 · DB',e:'Integration (DB)',tile:'b'},brw:{t:'brw',l:'E2E 테스트',e:'E2E test',tile:'w'},pyr:{t:'pyr',l:'테스트 피라미드',e:'Test pyramid',tile:'m'},
 ci:{t:'belt',l:'CI',e:'CI pipeline',tile:'v'},rel:{t:'rkt',fire:false,l:'배포',e:'Release',tile:'p'}};
const LAND={mock:[.02,.5],fn:[.22,.5],ut:[.38,0],db:[.58,.5],brw:[.38,1],pyr:[.79,.5],ci:[1,0],rel:[1,1]};
const PORT={fn:[.3,0],mock:[.84,0],ut:[.14,.3],brw:[.86,.3],db:[.5,.5],pyr:[.5,.76],ci:[.14,1],rel:[.86,1]};
const ZONES=[];
const ALL=[['ut','fn'],['fn','mock'],['fn','db'],['brw','fn'],['pyr','ut'],['pyr','db'],['pyr','brw'],['ci','pyr'],['ci','rel']];
const SHOW=['fn','mock','ut','db','brw','pyr','ci','rel'];
const STEPS=[
{t:'왜 테스트를 쓸까',te:'Why write tests?',se:'A test is a small program that checks your code still does what you expect.',s:'테스트는 코드가 기대한 대로 동작하는지 대신 확인해 주는 작은 프로그램이다.',show:['fn','ut'],e:act(['ut','fn']),m:['단위 테스트','약 0.001초','60,000원 → 54,000원','요리 중 간 보기'],
 ps:{fn:'≥50,000 → 10% off',ut:'Expect 54,000: pass'},
 x:'온라인 쇼핑몰의 장바구니에는 할인 함수 discount()가 있습니다. 규칙은 "합계가 50,000원 이상이면 10% 할인"입니다. 코드를 고칠 때마다 손으로 장바구니를 채워 확인하면 느리고, 사람은 가끔 빠뜨립니다. 테스트는 "60,000원을 넣으면 54,000원이 나와야 한다"처럼 기대하는 답을 적어 둔 작은 프로그램입니다. 컴퓨터가 이것을 순식간에, 몇 번이든 똑같이 확인해 줍니다.',
 k:'요리사가 손님에게 내기 전에 간을 보는 것과 같습니다. 테스트는 코드를 내보내기 전에 하는 맛보기이고, 한 번 적어 두면 언제든 다시 맛볼 수 있습니다.',
 f:[{n:['fn','≥ 50,000 → 10% off']},['ut','fn','discount(60,000)','push'],{n:['fn','60,000 × 0.9']},['fn','ut','54,000','ack'],{n:['ut','Expected 54,000 ✓']}]},
{t:'단위 테스트: 함수 하나만',te:'Unit tests: one function, very fast',se:'A unit test checks one small piece, like a single function. Each one takes about a millisecond.',s:'단위 테스트는 함수 하나처럼 작은 조각만 확인한다. 하나에 1밀리초쯤 걸려 아주 빠르다.',show:['fn','ut'],e:act(['ut','fn']),m:['단위 테스트','3개에 0.01초','경계값 50,000원','엔진만 따로 시험'],
 ps:{ut:'All 3 pass · 0.01 s',fn:'Edge 50,000 → 45,000'},
 x:'단위 테스트(unit test)는 프로그램의 가장 작은 조각, 보통 함수 하나만 떼어서 확인합니다. 먼저 60,000원을 넣으면 54,000원이 나와야 합니다. 30,000원은 기준보다 적으니 할인 없이 그대로 나와야 합니다. 마지막으로 딱 50,000원일 때 45,000원이 나오는지 확인합니다. 규칙이 바뀌는 경계값(기준선 바로 그 값)에서 버그가 가장 자주 생기기 때문입니다.',
 k:'자동차 공장에서 엔진을 차에 달기 전에 엔진만 따로 시험하는 것과 같습니다. 범위가 작아서, 실패하면 어디가 고장인지 바로 알 수 있습니다.',
 f:[['ut','fn','60,000','push'],['fn','ut','54,000 ✓','ack'],['ut','fn','30,000','push'],['fn','ut','30,000 ✓','ack'],['ut','fn','50,000 (edge)','push'],['fn','ut','45,000 ✓','ack'],{n:['ut','3 passed · 0.01 s']}]},
{t:'느린 부품은 가짜로 바꾼다',te:'Mocks and fakes',se:'During tests, a slow or unreliable part such as a coupon server is swapped for a simple fake.',s:'쿠폰 서버처럼 느리거나 불안정한 부품은 테스트할 때 간단한 가짜로 바꿔 끼운다.',show:['fn','ut','mock'],e:act(['ut','fn'],['fn','mock']),m:['가짜 쿠폰 서버','네트워크 없이 1 ms','쿠폰 SAVE5','영화의 대역 배우'],
 ps:{mock:'Fake: SAVE5 = −5,000',fn:'Coupon −5,000 applied',ut:'Pass · no network'},
 x:'할인 함수는 쿠폰 코드도 받습니다. 쿠폰이 진짜인지는 인터넷 너머의 쿠폰 서버에 물어봐야 합니다. 그런데 테스트마다 진짜 서버를 부르면 느리고, 서버가 잠깐 멈추면 내 코드와 상관없이 테스트가 실패합니다. 그래서 테스트에서는 "SAVE5는 5,000원 할인"이라고 늘 똑같이 답하는 가짜(fake)를 끼웁니다. 가짜가 몇 번, 어떤 값으로 불렸는지까지 확인하는 가짜는 목(mock)이라고 부릅니다.',
 k:'영화에서 위험한 장면을 대역 배우가 찍는 것과 같습니다. 주인공인 할인 함수의 연기는 그대로 확인하면서, 촬영은 빠르고 안전해집니다.',
 f:[['ut','fn','60,000 + SAVE5','push'],['fn','mock','Is SAVE5 valid?'],{n:['mock','Always: −5,000']},['mock','fn','Valid · −5,000','ack'],['fn','ut','49,000','ack'],{n:['ut','49,000 ✓ (1 ms)']}]},
{t:'통합 테스트: 진짜 DB와 함께',te:'Integration tests with a real database',se:'An integration test checks that parts fit together, for example saving an order to a real test database.',s:'통합 테스트는 부품들이 함께 잘 맞물리는지 본다. 예: 주문을 진짜 테스트용 DB에 저장하고 다시 읽기.',show:['fn','ut','db'],e:act(['ut','fn'],['fn','db']),m:['테스트용 DB','하나에 약 0.5초','저장한 값 = 읽은 값','조립 후 시운전'],
 ps:{db:'Fresh, empty test DB',fn:'Saved order: 45,000',ut:'Read back 45,000 ✓'},
 x:'함수 하나가 맞아도, 다른 부품과 이어 붙이면 문제가 생길 수 있습니다. 통합 테스트(integration test)는 여러 부품을 실제로 연결해서 함께 확인합니다. 예를 들어 할인된 주문 45,000원을 진짜 데이터베이스에 저장하고, 다시 읽어서 같은 값이 나오는지 봅니다. 이때 손님 정보가 든 운영 DB가 아니라, 테스트마다 비워 두는 테스트용 DB를 씁니다. 디스크를 거치니 하나에 0.5초쯤 걸려서, 단위 테스트보다 훨씬 느립니다.',
 k:'검사를 통과한 엔진과 바퀴도, 차에 조립한 뒤 한 번 달려 봐야 합니다. 통합 테스트는 이음새를 확인하는 시운전입니다.',
 f:[{n:['db','Empty test DB']},['ut','fn','Checkout 50,000','push'],['fn','db','INSERT order 45,000','push'],['db','fn','Saved','ack'],['fn','db','SELECT order'],['db','fn','45,000','ack'],['fn','ut','45,000','ack'],{n:['ut','Same value ✓ (0.5 s)']}]},
{t:'E2E 테스트: 손님처럼 끝까지',te:'End-to-end: clicking like a real user',se:'An end-to-end test opens a real browser, clicks through checkout and reads the screen.',s:'E2E 테스트는 진짜 브라우저를 열고 손님처럼 클릭하며, 처음부터 끝까지 확인한다.',show:['fn','db','brw'],e:act(['brw','fn'],['fn','db']),m:['브라우저','하나에 약 10초','화면의 결제 금액','공연 리허설'],
 ps:{brw:'Screen shows 45,000 ✓',fn:'Discount applied',db:'Order saved'},
 x:'E2E(end-to-end, 처음부터 끝까지) 테스트는 화면부터 DB까지 전체를 한 번에 확인합니다. 테스트 프로그램이 진짜 브라우저를 열고, 사람 대신 50,000원어치 상품을 담고 결제 버튼을 누릅니다. 그리고 화면에 "결제 금액 45,000원"이 보이는지 읽어 봅니다. 손님이 겪는 그대로를 확인하니 가장 믿음직합니다. 대신 하나에 10초쯤 걸리고, 화면이 조금 늦게 뜨기만 해도 가끔 실패해서 관리가 까다롭습니다.',
 k:'공연 전날 무대에서 처음부터 끝까지 하는 리허설과 같습니다. 실제와 가장 가깝지만 시간이 많이 들어서 자주 하지는 못합니다.',
 f:[{n:['brw','Add items: 50,000']},['brw','fn','Click "Pay"','push'],['fn','db','Save order','push'],['db','fn','OK','ack'],['fn','brw','Page: 45,000','ack'],{n:['brw','Sees 45,000 ✓ (10 s)']}]},
{t:'테스트 피라미드',te:'The test pyramid',se:'Write many fast unit tests, fewer integration tests and only a few slow end-to-end tests.',s:'빠른 단위 테스트는 많이, 통합 테스트는 적당히, 느린 E2E 테스트는 조금만 둔다.',show:['ut','db','brw','pyr'],e:act(['pyr','ut'],['pyr','db'],['pyr','brw']),m:['테스트 피라미드','모두 합쳐 약 1분','235개 테스트','건강 검진'],
 ps:{ut:'Unit ×200 · 1 ms each',db:'Integration ×30',brw:'E2E ×5 · 10 s each',pyr:'235 tests, ~1 min'},
 x:'세 종류를 어떻게 섞을지 그린 그림이 테스트 피라미드입니다. 바닥에는 빠르고 값싼 단위 테스트를 가장 많이, 예를 들어 200개 둡니다. 가운데에는 통합 테스트 30개, 꼭대기에는 꼭 필요한 E2E 테스트 5개만 둡니다. 이렇게 하면 235개 전부를 1분 안팎에 돌릴 수 있습니다. 거꾸로 E2E만 잔뜩 있으면 한 번 돌리는 데 수십 분이 걸리고, 실패해도 어디가 문제인지 찾기 어렵습니다.',
 k:'건강 검진과 비슷합니다. 체온과 혈압은 자주 재고, MRI 같은 정밀 검사는 가끔만 합니다. 싸고 빠른 검사로 넓게, 비싼 검사로 좁게 확인합니다.',
 f:[['pyr','ut','Run 200','push'],{n:['ut','200 ✓ · 0.2 s']},['pyr','db','Run 30','push'],{n:['db','30 ✓ · 15 s']},['pyr','brw','Run 5','push'],{n:['brw','5 ✓ · 50 s']},{n:['pyr','235 ✓ · about 1 min']}]},
{t:'푸시할 때마다 CI가 돌린다',te:'CI runs every test on every push',se:'On every push, CI runs all the tests. If one fails, the release stops before customers ever see the bug.',s:'코드를 올릴 때마다 CI가 모든 테스트를 돌린다. 하나라도 실패하면 배포를 멈춰, 손님이 버그를 보기 전에 잡는다.',show:['fn','ut','pyr','ci','rel'],e:act(['ci','pyr'],['pyr','ut'],['ut','fn']).map(([a,b,f])=>[a,b,a==='ci'&&b==='rel'?'x':f]),m:['CI','푸시 후 약 2분','235개 중 1개 실패','공항 보안 검색대'],
 ps:{fn:'Changed ≥ to >',ut:'50,000 test: fail',ci:'1 of 235 failed',rel:'Release blocked'},
 x:'CI(지속적 통합)는 코드를 저장소에 올릴 때마다 테스트를 자동으로 돌려 주는 서비스입니다. 어느 날 동료가 코드를 정리하다가 "50,000원 이상"을 실수로 "50,000원 초과"로 바꿨습니다. 푸시하자마자 CI가 235개 테스트를 돌렸고, 경계값 테스트 하나가 실패했습니다. 50,000원을 넣었는데 할인 없이 50,000원이 나온 것입니다. CI는 배포를 멈추고 알림을 보냈고, 동료는 손님이 보기 전에 한 줄을 고쳤습니다.',
 k:'공항 보안 검색대와 같습니다. 누가 짐을 싸든 모든 가방이 같은 검색대를 지나고, 걸리면 비행기에 타지 못합니다. 2단계에서 적어 둔 경계값 테스트가 바로 여기서 버그를 잡았습니다.',
 f:[{n:['fn','Edit: ≥ → >']},{n:['ci','Push → run tests']},['ci','pyr','Run all 235','push'],['pyr','ut','Unit tests'],['ut','fn','50,000','push'],['fn','ut','50,000 (no discount)','ack'],{n:['ut','Expected 45,000 ✗']},['ut','pyr','1 failed','ack'],['pyr','ci','Failed','ack'],{n:['ci','Stop the release']},{n:['rel','Not launched']}]}];
const D={fn:['장바구니 합계가 50,000원 이상이면 10% 깎아 주는 할인 함수입니다.',"The discount function: it takes 10% off when the cart total is 50,000 won or more."],
 mock:['진짜 쿠폰 서버 대신 늘 같은 답을 주는 가짜입니다. 테스트를 빠르고 안정적으로 만듭니다.',"A stand-in for the real coupon server that always gives the same answer, keeping tests fast and steady."],
 ut:['함수 하나를 떼어 빠르게 확인하는 단위 테스트 모음입니다.',"The unit tests: they check one function on its own, very quickly."],
 db:['테스트마다 비워 두는 진짜 DB입니다. 부품이 함께 잘 맞는지 보는 통합 테스트에 씁니다.',"A real database emptied before each test, used by integration tests to see that parts fit together."],
 brw:['진짜 브라우저를 열고 손님처럼 클릭하며 처음부터 끝까지 확인하는 테스트입니다.',"An end-to-end test that opens a real browser and clicks through like a customer."],
 pyr:['빠른 테스트는 많이, 느린 테스트는 조금 두라는 테스트 배분 그림입니다.',"A picture of how to mix tests: many fast ones at the bottom, a few slow ones at the top."],
 ci:['코드를 올릴 때마다 모든 테스트를 자동으로 돌리는 서비스입니다.',"The service that runs every test automatically whenever code is pushed."],
 rel:['손님에게 새 버전을 내보내는 단계입니다. 테스트가 모두 통과해야 진행됩니다.',"Shipping the new version to customers. It only goes ahead when every test passes."]};
const XE=[
["An online shop's cart has a discount function called discount(). The rule is “10% off when the total is 50,000 won or more”. Filling a cart by hand to check every change is slow, and people sometimes miss things. A test is a small program that writes down the expected answer, such as “60,000 in should give 54,000 out”. The computer then checks it instantly, as many times as you like, exactly the same way.",
 "It is like a cook tasting the food before serving it. A test is a taste check before code goes out, and once written you can taste again any time."],
["A unit test checks the smallest piece of a program, usually a single function on its own. First, 60,000 won in should give 54,000 out. 30,000 won is below the line, so it should come out unchanged. Finally, we check that exactly 50,000 won gives 45,000. Bugs appear most often at edge values (the value sitting right on the line where a rule changes).",
 "It is like testing an engine on its own before putting it in the car. The scope is small, so when a test fails you know right away where the problem is."],
["The discount function also accepts a coupon code. To know whether a coupon is real, it has to ask a coupon server over the internet. Calling the real server in every test is slow, and if that server hiccups, the test fails for reasons that have nothing to do with our code. So in tests we plug in a fake that always answers “SAVE5 takes off 5,000 won”. A fake that also checks how many times, and with what values, it was called is known as a mock.",
 "It is like a stunt double in a film. You still see how the star, our discount function, performs, but filming becomes faster and safer."],
["A function can be correct on its own and still break when joined to other parts. An integration test connects several real parts and checks them together. For example, it saves a discounted order of 45,000 won to a real database, reads it back, and checks the value is the same. It uses a test database emptied before each test, never the live database with customer data. Because it goes through the disk, each one takes about half a second, much slower than a unit test.",
 "An engine and wheels that passed inspection still need a test drive once they are assembled. An integration test is that test drive for the joints."],
["An E2E (end-to-end) test checks the whole thing at once, from the screen to the database. A test program opens a real browser, adds 50,000 won of items to the cart and clicks the Pay button, just like a person. Then it reads the screen to see whether “Total: 45,000 won” is shown. Because it checks exactly what a customer experiences, it is the most convincing. But each one takes about 10 seconds and can fail just because a page loaded a little late, so it is fussy to maintain.",
 "It is like a full dress rehearsal the day before a show. It is the closest to the real thing, but it takes so long that you cannot do it often."],
["The test pyramid is a picture of how to mix the three kinds. At the bottom go the fast, cheap unit tests, the most of all, say 200 of them. In the middle go 30 integration tests, and at the top only the 5 E2E tests you really need. That way all 235 tests run in about a minute. Turn it upside down, with mostly E2E tests, and one run takes tens of minutes, and a failure is hard to trace.",
 "It is like a health check-up. Temperature and blood pressure are measured often; detailed scans like an MRI only now and then. Cheap, fast checks cover a lot, expensive ones go deep in a few places."],
["CI (continuous integration) is a service that runs the tests automatically every time code is pushed to the repository. One day a teammate tidying the code accidentally changed “50,000 won or more” to “more than 50,000 won”. Right after the push, CI ran all 235 tests and one edge-value test failed. Putting in 50,000 won gave back 50,000, with no discount. CI stopped the release and sent an alert, and the teammate fixed the one line before any customer saw it.",
 "It is like airport security. No matter who packed the bag, every bag goes through the same scanner, and if it is caught it does not fly. The edge-value test written in step 2 is what caught this bug."]];
for(const k in D)Object.assign(NODES[k],{d:D[k][0],de:D[k][1]});XE.forEach(([a,b],i)=>Object.assign(STEPS[i],{xe:a,ke:b}));
""" + ENG_GAP + r"""
const MLAB=['지금 일하는 곳','걸리는 시간','확인하는 것','비유'];
"""

HLDLLD = ENG_ICONS + r"""
const NODES={req:{t:'clip',l:'요구 사항',e:'Requirements',tile:'w'},calc:{t:'calc',num:'600',l:'용량 계산',e:'Capacity check',tile:'a'},bp:{t:'bp',l:'하위 설계',e:'Low-level design',tile:'b'},
 cli:{t:'ph',l:'할 일 앱',e:'TodoNow app',tile:'g'},api:{t:'srv',chip:'API',l:'API 서버',e:'API server',tile:'m'},db:{t:'db',l:'데이터베이스',e:'Database',tile:'b'},
 cache:{t:'cache',l:'캐시',e:'Cache',tile:'a'},q:{t:'que',l:'알림 큐',e:'Reminder queue',tile:'v'}};
const LAND={req:[0,0],calc:[.36,0],bp:[.82,0],cli:[0,.52],api:[.36,.58],db:[.82,.52],q:[.2,1],cache:[.6,1]};
const PORT={req:[.12,0],calc:[.5,.14],bp:[.88,0],cli:[.12,.36],api:[.5,.58],db:[.88,.36],q:[.22,.95],cache:[.78,.95]};
const ZONES=[];
const ALL=[['req','cli'],['cli','api'],['api','db'],['calc','api'],['api','cache'],['api','q'],['bp','api'],['bp','db']];
const SHOW=['req','calc','bp','cli','api','db','cache','q'];
const STEPS=[
{t:'무엇을 만들지 먼저 적는다',te:'Start with the requirements',se:'Before drawing anything, write down what the app must do and how well it must do it.',s:'그림을 그리기 전에, 앱이 할 일과 얼마나 잘해야 하는지부터 적는다.',show:['req','cli'],e:act(['req','cli']),m:['요구 사항','기능 3개 · 목표 2개','한 장짜리 목록','집 짓기 전 목록'],
 ps:{cli:'Add · check · remind',req:'Goal: 0.2 s, 1M users'},
 x:'할 일 앱 TodoNow를 만든다고 해 봅시다. 설계는 코드가 아니라 요구 사항(앱이 꼭 해야 하는 것) 목록에서 시작합니다. 기능 요구 사항은 앱이 "무엇을" 하는지로, 할 일 추가, 완료 체크, 마감 전 알림 세 가지입니다. 비기능 요구 사항은 "얼마나 잘" 하는지입니다. 예를 들어 "응답은 0.2초 안에", "사용자 100만 명까지"처럼 적습니다.',
 k:'집을 짓기 전에 "가족 넷, 방 셋, 계단 없이"를 먼저 적는 것과 같습니다. 이 목록이 있어야 나중에 설계가 맞는지 확인할 수 있습니다.',
 f:[{n:['cli','Users want…']},['cli','req','Add a to-do','push'],['cli','req','Check it off','push'],['cli','req','Remind me','push'],{n:['req','How well? 0.2 s · 1M']}]},
{t:'큰 그림: 상자와 화살표',te:'High-level design: boxes and arrows',se:'The high-level design shows the main parts and the path a request takes between them.',s:'상위 설계(HLD)는 큰 부품들과 요청이 오가는 길을 상자와 화살표로 그린다.',show:['req','cli','api','db'],e:act(['cli','api'],['api','db']),m:['상위 설계','상자 3개','시스템 구성도','집의 평면도'],
 ps:{cli:'Sends: add "Buy milk"',api:'Checks, then saves',db:'Stores the to-do'},
 x:'상위 설계(HLD, High-Level Design)는 시스템을 멀리서 본 그림입니다. 처음에는 상자 세 개면 충분합니다. 휴대폰 앱이 요청을 보내면, API 서버(요청을 받아 처리하는 프로그램)가 확인한 뒤 데이터베이스에 저장합니다. 사용자가 "우유 사기"를 추가하면 화살표를 따라 앱, API 서버, DB 순서로 갑니다. 이 단계에서는 표의 칸 이름 같은 세부는 아직 정하지 않습니다.',
 k:'집의 평면도와 같습니다. 거실과 부엌이 어디 있고 어느 문으로 이어지는지만 그리고, 수도꼭지 모양은 나중에 고릅니다.',
 f:[['cli','api','Add "Buy milk"','push'],{n:['api','Check + save']},['api','db','INSERT to-do','push'],{n:['db','Stored']},['db','api','OK','ack'],['api','cli','Added','ack']]},
{t:'숫자로 크기를 확인한다',te:'Capacity check: do the math',se:'Estimate requests per second and storage, then find which box will struggle first.',s:'초당 요청 수와 저장 용량을 어림해 보고, 어느 상자가 먼저 힘들어질지 찾는다.',show:['req','calc','cli','api','db'],e:act(['calc','api'],['cli','api'],['api','db']),m:['용량 계산','최대 초당 600번','DB 읽기가 먼저 바쁨','이사 전 짐 세기'],
 ps:{calc:'1M users × 10 a day',api:'Peak ≈ 600 req/s',db:'Reads same lists'},
 x:'사용자 100만 명이 하루에 10번씩 앱을 쓴다고 가정합니다. 하루 1,000만 번이면, 평균으로 초당 약 120번입니다. 출근 시간처럼 몰릴 때는 5배쯤 늘어 초당 600번까지 생각합니다. 요청은 대부분 "내 목록 보기"라서, DB가 같은 목록을 계속 다시 읽게 됩니다. 반면 할 일은 하나가 작아서, 1억 개를 모아도 약 50 GB라 저장은 걱정이 없습니다.',
 k:'이사 전에 짐 상자를 세어 보면 트럭 크기를 정할 수 있습니다. 어림 계산은 정확할 필요가 없고, 크게 빗나가지만 않으면 충분합니다.',
 f:[{n:['calc','1M users × 10 / day']},{n:['calc','≈ 120 req/s on average']},['calc','api','Peak × 5 ≈ 600/s','push'],['cli','api','GET my list','push'],['api','db','SELECT list'],{n:['db','Same lists, again']},{n:['calc','Storage ≈ 50 GB: fine']}]},
{t:'필요한 곳에 상자를 더한다',te:'Grow the design: cache and queue',se:'Add a cache for repeated reads and a queue for work that can wait, like reminders.',s:'자주 읽는 목록은 캐시에, 나중에 해도 되는 알림 일은 큐에 맡긴다.',show:['calc','cli','api','db','cache','q'],e:act(['cli','api'],['api','cache'],['api','q']),m:['상위 설계 보강','캐시에서 2 ms','DB 읽기 80% 감소','계산대 옆 진열대'],
 ps:{cache:'List hit in 2 ms',db:'Reads cut by 80%',q:'Reminder waits its turn'},
 x:'계산해 보니 DB가 같은 목록을 너무 자주 읽습니다. 그래서 캐시(자주 쓰는 데이터를 메모리에 잠깐 두는 곳)를 더합니다. 목록 요청의 80%가 캐시에서 2 ms 만에 끝나서, DB는 훨씬 한가해집니다. 마감 알림은 그 자리에서 보낼 필요가 없으니 큐(할 일을 줄 세워 두는 곳)에 넣고, 따로 일하는 프로그램이 차례로 보냅니다. 상자는 숫자가 필요하다고 말할 때만 더합니다.',
 k:'편의점은 잘 팔리는 물건을 계산대 옆에 둡니다. 이것이 캐시입니다. 택배는 주문표를 쌓아 두었다가 차례로 보냅니다. 이것이 큐입니다.',
 f:[['cli','api','GET my list','push'],['api','cache','List for user 42?'],['cache','api','Hit · 2 ms','ack'],['api','cli','List','ack'],['cli','api','Remind me at 9:00','push'],['api','q','Reminder job','push'],{n:['q','Waits its turn']}]},
{t:'하위 설계 ①: API를 정한다',te:'Low-level design: the API',se:'The low-level design fixes the details. First come the API endpoints: address, action, input and output.',s:'하위 설계(LLD)는 세부를 정한다. 먼저 API 주소와 동작, 주고받는 값을 적는다.',show:['bp','cli','api','db'],e:act(['bp','api'],['cli','api']),m:['하위 설계 · API','주소 3개','요청과 응답 모양','식당 메뉴판'],
 ps:{bp:'3 endpoints written',cli:'PATCH /todos/42',api:'200 OK · done: true'},
 x:'하위 설계(LLD, Low-Level Design)는 상자 하나하나의 속을 정하는 단계입니다. API 서버라면 먼저 엔드포인트(요청을 받는 주소와 동작의 짝)를 적습니다. TodoNow에는 세 개면 됩니다. "POST /todos"는 추가, "GET /todos"는 목록 보기, "PATCH /todos/42"는 42번 할 일 고치기입니다. 주소마다 무엇을 보내고 무엇을 돌려받는지도 함께 적어 둡니다.',
 k:'식당 메뉴판과 같습니다. 무엇을 주문할 수 있고 무엇이 나오는지 정해 두면, 앱을 만드는 팀과 서버를 만드는 팀이 따로 일해도 딱 맞아떨어집니다.',
 f:[{n:['bp','POST /todos · add']},{n:['bp','GET /todos · list']},['bp','api','PATCH /todos/{id}','push'],['cli','api','PATCH /todos/42','push'],{n:['api','{ done: true }']},['api','cli','200 OK','ack']]},
{t:'하위 설계 ②: 표와 인덱스',te:'Low-level design: tables and indexes',se:'Define the table columns and add an index, so one user\'s list is found without scanning every row.',s:'표의 칸을 정하고, 한 사람의 목록을 바로 찾도록 인덱스를 만든다.',show:['bp','api','db'],e:act(['bp','db'],['api','db']),m:['하위 설계 · DB','1억 줄에서 5 ms','todos 표 + 인덱스','책 뒤의 찾아보기'],
 ps:{bp:'Table: todos',db:'Index on user_id',api:'List found in 5 ms'},
 x:'DB에는 todos라는 표를 만들고, 칸은 번호, 사용자, 제목, 완료 여부, 마감 시간으로 정합니다. 앱이 가장 자주 하는 일은 "이 사용자의 할 일 목록"을 찾는 것입니다. 인덱스(미리 정렬해 둔 찾아보기 목록)가 없으면 DB는 1억 줄을 처음부터 다 훑어야 합니다. 사용자 칸에 인덱스를 만들면 필요한 줄로 바로 가서 5 ms 안에 찾습니다. 코드에서는 이 표의 한 줄을 Todo라는 클래스(데이터와 기능을 묶은 코드 틀)로 만듭니다.',
 k:'두꺼운 책 뒤의 찾아보기와 같습니다. 단어를 찾으려고 책 전체를 넘기지 않고, 쪽수를 보고 바로 갑니다. 대신 글이 바뀔 때마다 찾아보기도 고쳐야 해서, 저장은 조금 느려집니다.',
 f:[['bp','db','CREATE TABLE todos','push'],{n:['db','id · user_id · title · done']},['bp','db','INDEX (user_id)','push'],['api','db','WHERE user_id = 42','push'],{n:['db','Index → jump']},['db','api','12 rows · 5 ms','ack']]},
{t:'맞바꿈을 적고 함께 검토한다',te:'Trade-offs and design review',se:'Every choice has a cost. Write the trade-offs into the design doc and let the team review it before coding.',s:'모든 선택에는 대가가 있다. 맞바꿈을 설계 문서에 적고, 코딩 전에 팀이 함께 검토한다.',show:SHOW,e:act(...ALL),m:['설계 검토','알림 최대 10초 늦음','검토를 마친 설계 문서','저울질'],
 ps:{cache:'Fast, may be stale',q:'Fast API, alert ≤10 s late',db:'Index: writes slower',bp:'Reviewed ✓ · start'},
 x:'좋은 설계 문서는 무엇을 골랐는지와 함께 무엇을 포기했는지도 적습니다. 캐시는 빠르지만 목록이 잠깐 옛날 것일 수 있어서, 할 일이 바뀌면 캐시를 지우기로 합니다. 큐 덕분에 API는 빨라졌지만 알림이 10초쯤 늦을 수 있고, 팀은 이 정도는 괜찮다고 판단합니다. 인덱스는 읽기를 빠르게 하는 대신 저장을 조금 느리게 만듭니다. 팀이 문서를 함께 읽고 질문하는 설계 검토를 마친 뒤에야 코딩을 시작합니다.',
 k:'정답인 설계는 없고, 요구 사항에 더 잘 맞는 설계가 있을 뿐입니다. 종이 위에서 고치면 몇 분이지만, 다 만든 뒤에 고치면 몇 주가 걸립니다.',
 f:[{n:['cache','Fast vs. stale']},['api','cache','On change: delete key'],{n:['q','Fast API vs. late alert']},{n:['db','Fast reads vs. writes']},['bp','api','Review: API ok?'],['bp','db','Review: tables ok?'],{n:['bp','Approved → start coding']}]}];
const D={req:['앱이 무엇을, 얼마나 잘 해야 하는지 적은 목록입니다. 설계의 출발점입니다.',"A list of what the app must do and how well. Every design starts here."],
 calc:['사용자 수로 초당 요청과 저장 용량을 어림하는 계산입니다.',"A rough calculation of requests per second and storage, based on the number of users."],
 bp:['API 주소, 표와 인덱스, 클래스처럼 세부를 정한 하위 설계 문서입니다.',"The low-level design doc: details such as API addresses, tables, indexes and classes."],
 cli:['사용자가 할 일을 추가하고 체크하는 TodoNow 휴대폰 앱입니다.',"The TodoNow phone app where users add and check off their to-dos."],
 api:['앱의 요청을 받아 확인하고, DB와 캐시, 큐에 일을 나눠 주는 서버입니다.',"The server that receives app requests, checks them and hands work to the DB, cache and queue."],
 db:['모든 할 일을 오래 보관하는 곳입니다.',"Where every to-do is kept for the long term."],
 cache:['자주 읽는 목록을 메모리에 잠깐 두어 아주 빨리 돌려주는 곳입니다.',"Keeps often-read lists in memory for a short time so they come back very fast."],
 q:['마감 알림처럼 나중에 해도 되는 일을 줄 세워 두는 곳입니다.',"Lines up work that can wait, such as deadline reminders."]};
const XE=[
["Let's say we are building a to-do app called TodoNow. A design starts not with code but with a list of requirements (what the app must do). Functional requirements say “what” the app does: add a to-do, check it off, and remind before a deadline. Non-functional requirements say “how well” it does it. For example: “respond within 0.2 seconds” and “support up to 1 million users”.",
 "It is like writing “family of four, three rooms, no stairs” before building a house. With this list you can later check whether the design fits."],
["The high-level design (HLD) is a picture of the system seen from far away. At first, three boxes are enough. The phone app sends a request, the API server (the program that receives and handles requests) checks it, and then saves it in the database. When a user adds “Buy milk”, it follows the arrows: app, API server, then database. Details such as column names are not decided yet at this stage.",
 "It is like a house floor plan. You draw where the living room and kitchen are and which doors connect them; the tap design comes later."],
["Assume 1 million users each use the app 10 times a day. That is 10 million requests a day, or about 120 per second on average. At busy times, like the morning commute, traffic may jump about 5 times, so we plan for 600 per second. Most requests are “show my list”, so the database keeps reading the same lists again and again. On the other hand, each to-do is tiny: even 100 million of them come to about 50 GB, so storage is no worry.",
 "Counting your boxes before a move tells you what size of truck to book. Estimates don't need to be exact; they just shouldn't be wildly off."],
["The math shows the database reads the same lists far too often. So we add a cache (a place that keeps often-used data in memory for a short time). 80% of list requests now finish in the cache in 2 ms, and the database gets much quieter. Deadline reminders don't need to go out instantly, so they go into a queue (a place where jobs wait in line), and a separate program sends them in order. Add a box only when the numbers say you need it.",
 "A convenience store keeps best sellers next to the till; that is a cache. Parcels are stacked as order slips and sent out in turn; that is a queue."],
["The low-level design (LLD) is where you decide what goes inside each box. For the API server, you first write down the endpoints (pairs of an address and an action that receive requests). TodoNow needs only three. “POST /todos” adds, “GET /todos” lists, and “PATCH /todos/42” changes to-do number 42. For each one, you also write what is sent and what comes back.",
 "It is like a restaurant menu. Once you fix what can be ordered and what arrives, the app team and the server team can work separately and still fit together."],
["In the database we create a table called todos, with columns for ID, user, title, done and due time. The thing the app does most is find “this user's to-do list”. Without an index (a sorted lookup list made in advance), the database has to scan all 100 million rows from the start. With an index on the user column, it jumps straight to the right rows and finds them within 5 ms. In the code, each row of this table becomes a class called Todo (a code template that bundles data and behavior).",
 "It is like the index at the back of a thick book. You don't flip through every page; you look up the page number and go straight there. But the index must be updated whenever the text changes, so saving gets a little slower."],
["A good design doc records not only what was chosen but also what was given up. The cache is fast, but a list may briefly be out of date, so we decide to delete the cached copy whenever a to-do changes. The queue made the API faster, but a reminder may arrive about 10 seconds late, and the team decides that is fine. The index speeds up reads but makes saving a little slower. Only after the team has read the doc together and asked questions in a design review does coding begin.",
 "There is no perfect design, only one that fits the requirements better. Fixing it on paper takes minutes; fixing it after it is built takes weeks."]];
for(const k in D)Object.assign(NODES[k],{d:D[k][0],de:D[k][1]});XE.forEach(([a,b],i)=>Object.assign(STEPS[i],{xe:a,ke:b}));
""" + ENG_GAP + r"""
const MLAB=['지금 하는 일','핵심 숫자','결과물','비유'];
"""

out.update({
    "authz": lesson(TPL, title="권한 관리", h1="누가 무엇을 할 수 있을까",
                    lead="로그인한 다음에는 \"이 사람이 이 일을 해도 되는가\"를 정해야 합니다. 팀 문서 앱 하나로 역할, 작성자 규칙, 최소 권한, 서버 검사와 403, 외부 앱의 범위, 감사 로그를 7단계로 따라가 보세요.",
                    aria="권한 관리 구성도", note="이름과 숫자는 설명을 위한 예시입니다.",
                    rtitle="Authorization", data=AUTHZ),
    "testing": lesson(TPL, title="테스트", h1="코드가 맞는지 어떻게 확인할까",
                      lead="장바구니 할인 함수 하나로 테스트를 배웁니다. 단위 테스트, 가짜 부품, 통합 테스트, E2E 테스트, 테스트 피라미드, 그리고 CI가 버그를 잡는 순간까지 7단계로 따라가 보세요.",
                      aria="테스트 구성도", note="시간과 개수는 설명을 위한 대략값입니다.",
                      rtitle="Testing", data=TESTING),
    "hldlld": lesson(TPL, title="HLD와 LLD", h1="코딩 전에 설계는 어떻게 쓸까",
                     lead="작은 할 일 앱이 사용자 100만 명으로 자라는 과정을 따라갑니다. 요구 사항, 상위 설계, 용량 계산, 하위 설계, 맞바꿈과 검토를 7단계로 살펴보세요.",
                     aria="상위·하위 설계 구성도", note="사용자 수와 트래픽은 설계 연습을 위한 가정입니다.",
                     rtitle="High- & Low-Level Design", data=HLDLLD),
})
