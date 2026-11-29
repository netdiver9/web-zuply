# Reliability & data-processing lessons: redundancy/failover, sagas, batch vs stream.
# Executed by build_one.py / build_lessons.py.

# ---- custom isometric icons shared by the three lessons ----
REL_ICONS = r"""
const DEV_EXTRA=(n,s)=>{let g='',top;const f1=v=>(+v).toFixed(1),OL='var(--ol)',
 T=(u,v)=>`translate(${f1(u-v)} ${f1((u+v)*ISO)})`,
 PAL=p=>[`url(#t-${p})`,`var(--${p}3)`,`var(--${p}4)`],PAPER=['var(--w1)','var(--w2)','var(--w3)'],
 SCRN=['#2b3137','#1e2328','#15181b'],WOOD=['#d9a866','#b8864a','#956a36'],
 CYL=(r,h,side,tp)=>{const ry=r*ISO;return `<ellipse class="sh" cx="0" cy="${f1(ry*.35)}" rx="${f1(r*1.1)}" ry="${f1(ry*.8)}"/><path class="ol" d="M${f1(-r)} ${f1(-h)}V0A${f1(r)} ${f1(ry)} 0 0 0 ${f1(r)} 0V${f1(-h)}Z" fill="${side}"/>`+
  `<path class="ol" d="M${f1(-r)} ${f1(-h*.45)}A${f1(r)} ${f1(ry)} 0 0 0 ${f1(r)} ${f1(-h*.45)}" fill="none" opacity=".45"/><ellipse class="ol" cx="0" cy="${f1(-h)}" rx="${f1(r)}" ry="${f1(ry)}" fill="${tp}"/>`},
 HEART=(x,y,r,c)=>`<path d="M${f1(x)} ${f1(y+r*.9)}C${f1(x-r*1.7)} ${f1(y-r*.15)} ${f1(x-r*.7)} ${f1(y-r*1.35)} ${f1(x)} ${f1(y-r*.4)}C${f1(x+r*.7)} ${f1(y-r*1.35)} ${f1(x+r*1.7)} ${f1(y-r*.15)} ${f1(x)} ${f1(y+r*.9)}Z" fill="${c}" stroke="#15191c" stroke-width=".8"/>`,
 MON=(U,Z,z0,sc)=>csh(s*.3,s*.2)+box(s*.22,s*.16,s*.035,0,DARK)+box(s*.045,s*.035,z0-s*.035,s*.035,DARK)+box(U,s*.035,Z,z0,SCRN,{lf:sc,rf:LED(s*.035,Z*.9,s*.014,'#2ee58a')}),
 SCR=(W,Z)=>`<rect x="${f1(W*.035)}" y="${f1(Z*.05)}" width="${f1(W*.93)}" height="${f1(Z*.88)}" rx="2" fill="url(#mscr)"/>`;
 // health checker: a monitor with a heartbeat line, a heart and three ping dots
 if(n.t==='hchk'){const U=s*.4,Z=s*.4,z0=s*.24,W=2*U;
  const ecg=[[.07,.64],[.3,.64],[.35,.54],[.4,.64],[.47,.64],[.52,.24],[.58,.86],[.63,.64],[.93,.64]];
  let sc=SCR(W,Z);for(const y of [.36,.5,.78])sc+=`<path d="M${f1(W*.07)} ${f1(Z*y)}H${f1(W*.93)}" stroke="#1f3a2e" stroke-width="1"/>`;
  sc+=`<path d="M${ecg.map(([x,y])=>f1(W*x)+' '+f1(Z*y)).join('L')}" fill="none" stroke="#2ee58a" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>`+
   HEART(W*.13,Z*.22,Z*.09,'#ff5a5f')+['#2ee58a','#2ee58a','#ffc233'].map((c,i)=>`<circle cx="${f1(W*(.66+i*.1))}" cy="${f1(Z*.2)}" r="${f1(Z*.045)}" fill="${c}"/>`).join('');
  g=MON(U,Z,z0,sc);top=-(U+s*.035)*ISO-Z-z0;return {g,top}}
 // backup vault in a far region: a steel safe with a dial, a small globe on top
 if(n.t==='vault'){const U=s*.29,V=s*.25,Z=s*.4,W=2*U,cx=W*.42,cy=Z*.52,r=Z*.22;let tk='';
  for(let i=0;i<12;i++){const a=i*Math.PI/6;tk+=`M${f1(cx+Math.cos(a)*r*.72)} ${f1(cy+Math.sin(a)*r*.72)}L${f1(cx+Math.cos(a)*r*.9)} ${f1(cy+Math.sin(a)*r*.9)}`}
  const lf=`<rect x="${f1(W*.07)}" y="${f1(Z*.08)}" width="${f1(W*.86)}" height="${f1(Z*.84)}" rx="3" fill="#c9d1d7" stroke="${OL}" stroke-width="1.2"/>`+
   `<rect x="${f1(W*.03)}" y="${f1(Z*.2)}" width="${f1(W*.06)}" height="${f1(Z*.14)}" rx="1" fill="#55616b"/><rect x="${f1(W*.03)}" y="${f1(Z*.66)}" width="${f1(W*.06)}" height="${f1(Z*.14)}" rx="1" fill="#55616b"/>`+
   `<circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(r)}" fill="#eef2f4" stroke="${OL}" stroke-width="1.3"/><path d="${tk}" stroke="#55616b" stroke-width="1"/>`+
   `<circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(r*.3)}" fill="#55616b" stroke="${OL}" stroke-width="1"/><path d="M${f1(cx)} ${f1(cy)}L${f1(cx)} ${f1(cy-r*.62)}" stroke="#e5484d" stroke-width="1.6" stroke-linecap="round"/>`+
   `<rect x="${f1(W*.74)}" y="${f1(Z*.3)}" width="${f1(W*.08)}" height="${f1(Z*.42)}" rx="2" fill="#8a959e" stroke="${OL}" stroke-width="1"/>`;
  const rf=[.25,.4,.55].map(y=>`<path d="M${f1(V*.3)} ${f1(Z*y)}h${f1(V*1.1)}" stroke="#6b7680" stroke-width="1.4" stroke-linecap="round"/>`).join('')+LED(V*1.65,Z*.2,s*.02,'#2ee58a');
  const gr=s*.12,gy=-(U+V)*ISO*0-Z-s*.12-gr;
  g=csh(U,V)+box(U,V,Z,0,['#e3e8ec','#b9c2c9','#97a2ab'],{lf,rf})+
   `<path d="M0 ${f1(-Z-s*.02)}V${f1(gy+gr)}" stroke="${OL}" stroke-width="3" stroke-linecap="round"/><path d="M0 ${f1(-Z-s*.02)}V${f1(gy+gr)}" stroke="#aab4bc" stroke-width="1.4"/>`+
   `<ellipse class="ol" cx="0" cy="${f1(-Z)}" rx="${f1(s*.07)}" ry="${f1(s*.07*ISO)}" fill="#8a959e"/>`+
   `<circle cx="0" cy="${f1(gy)}" r="${f1(gr)}" fill="#86afe8" stroke="${OL}" stroke-width="1.5"/>`+
   `<path d="M${f1(-gr*.55)} ${f1(gy-gr*.45)}q${f1(gr*.3)} ${f1(-gr*.2)} ${f1(gr*.5)} ${f1(gr*.05)}q${f1(gr*.1)} ${f1(gr*.35)} ${f1(-gr*.25)} ${f1(gr*.45)}q${f1(-gr*.3)} ${f1(-gr*.05)} ${f1(-gr*.25)} ${f1(-gr*.5)}Z" fill="#5ec393" stroke="#1b2a22" stroke-width=".8"/>`+
   `<path d="M${f1(gr*.15)} ${f1(gy+gr*.15)}q${f1(gr*.4)} ${f1(-gr*.1)} ${f1(gr*.5)} ${f1(gr*.25)}q${f1(-gr*.15)} ${f1(gr*.35)} ${f1(-gr*.45)} ${f1(gr*.3)}Z" fill="#5ec393" stroke="#1b2a22" stroke-width=".8"/>`+
   `<ellipse cx="0" cy="${f1(gy)}" rx="${f1(gr*.42)}" ry="${f1(gr)}" fill="none" stroke="#1d3a6b" stroke-width=".9" opacity=".7"/><path d="M${f1(-gr)} ${f1(gy)}H${f1(gr)}" stroke="#1d3a6b" stroke-width=".9" opacity=".7"/>`;
  top=gy-gr;return {g,top}}
 // a service block with its own small database and a glyph on top (plane / bed / card)
 if(n.t==='svc'){const U=s*.25,V=s*.25,Z=s*.3,p=n.p||'b',R=U*.86;let gl='';const st=`stroke="${OL}" stroke-width=".9" stroke-linejoin="round"`;
  if(n.g==='plane'){gl=`<path d="M${f1(-.78*R)} ${f1(-.09*R)}L${f1(.6*R)} ${f1(-.09*R)}Q${f1(.92*R)} 0 ${f1(.6*R)} ${f1(.09*R)}L${f1(-.78*R)} ${f1(.09*R)}Z" fill="#fff" ${st}/>`+
    [-1,1].map(k=>`<path d="M${f1(.14*R)} ${f1(k*.08*R)}L${f1(-.22*R)} ${f1(k*.82*R)}L${f1(-.38*R)} ${f1(k*.82*R)}L${f1(-.18*R)} ${f1(k*.08*R)}Z" fill="#fff" ${st}/><path d="M${f1(-.58*R)} ${f1(k*.08*R)}L${f1(-.74*R)} ${f1(k*.36*R)}L${f1(-.86*R)} ${f1(k*.36*R)}L${f1(-.78*R)} ${f1(k*.08*R)}Z" fill="#fff" ${st}/>`).join('')}
  else if(n.g==='bed'){gl=`<rect x="${f1(-.88*R)}" y="${f1(-.64*R)}" width="${f1(.16*R)}" height="${f1(1.28*R)}" rx="${f1(.04*R)}" fill="#8a5a3c" ${st}/>`+
    `<rect x="${f1(-.72*R)}" y="${f1(-.58*R)}" width="${f1(1.6*R)}" height="${f1(1.16*R)}" rx="${f1(.08*R)}" fill="#fff" ${st}/>`+
    [-.48,.06].map(y=>`<rect x="${f1(-.64*R)}" y="${f1(y*R)}" width="${f1(.3*R)}" height="${f1(.42*R)}" rx="${f1(.07*R)}" fill="#cfe3fb" ${st}/>`).join('')+
    `<rect x="${f1(-.22*R)}" y="${f1(-.58*R)}" width="${f1(1.1*R)}" height="${f1(1.16*R)}" rx="${f1(.08*R)}" fill="#ff8f7a" ${st}/><rect x="${f1(-.22*R)}" y="${f1(-.58*R)}" width="${f1(.16*R)}" height="${f1(1.16*R)}" fill="#ffc2b8" ${st}/>`}
  else{gl=`<rect x="${f1(-.84*R)}" y="${f1(-.58*R)}" width="${f1(1.68*R)}" height="${f1(1.16*R)}" rx="${f1(.14*R)}" fill="#2f6fd6" ${st}/>`+
    `<rect x="${f1(-.84*R)}" y="${f1(-.36*R)}" width="${f1(1.68*R)}" height="${f1(.22*R)}" fill="#15191c"/>`+
    `<rect x="${f1(-.64*R)}" y="${f1(.04*R)}" width="${f1(.32*R)}" height="${f1(.26*R)}" rx="${f1(.04*R)}" fill="#e0b450" ${st}/>`+
    `<rect x="${f1(-.16*R)}" y="${f1(.14*R)}" width="${f1(.8*R)}" height="${f1(.08*R)}" rx="1" fill="#cfe3fb"/><rect x="${f1(-.16*R)}" y="${f1(.3*R)}" width="${f1(.45*R)}" height="${f1(.07*R)}" rx="1" fill="#cfe3fb"/>`}
  const rf=[.2,.42].map(y=>`<rect x="${f1(V*.2)}" y="${f1(Z*y)}" width="${f1(V*1.1)}" height="${f1(Z*.13)}" rx="1" fill="#2a3138"/>`).join('')+LED(V*1.65,Z*.27,s*.02,'#2ee58a')+LED(V*1.65,Z*.5,s*.02,'#2ee58a');
  const du=U+s*.02,dv=V*.55,dr=s*.13;
  g=csh(U*1.2,V)+box(U,V,Z,0,PAL(p),{top:gl,rf})+`<g transform="${T(du,dv)}">${CYL(dr,s*.19,'url(#s-b)','url(#t-b)')}${LED(dr*.5,-s*.07,s*.018,'#2ee58a')}</g>`;
  top=-(U+V)*ISO-Z;return {g,top}}
 // saga orchestrator: a base unit with an upright checklist board
 if(n.t==='orch'){const U=s*.34,V=s*.24,Z=s*.15,PU=s*.27,PV=s*.03,PZ=s*.42,W=2*PU;let lf='';
  for(let i=0;i<3;i++){const y=PZ*(.2+i*.26),b=PZ*.15;
   lf+=`<rect x="${f1(W*.1)}" y="${f1(y)}" width="${f1(b)}" height="${f1(b)}" rx="1.5" fill="#fff" stroke="${OL}" stroke-width="1"/>`+
    (i<2?`<path d="M${f1(W*.1+b*.2)} ${f1(y+b*.5)}L${f1(W*.1+b*.45)} ${f1(y+b*.78)}L${f1(W*.1+b*.85)} ${f1(y+b*.2)}" fill="none" stroke="#1f9d61" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>`
        :`<circle cx="${f1(W*.1+b*.5)}" cy="${f1(y+b*.5)}" r="${f1(b*.25)}" fill="#f5a300"/>`)+
    `<rect x="${f1(W*.32)}" y="${f1(y+b*.3)}" width="${f1(W*(.56-i*.1))}" height="${f1(b*.4)}" rx="1" fill="${i<2?'#8b97a0':'#f0a843'}"/>`}
  const rf=[.3,.55,.8].map((x,i)=>LED(2*V*x,Z*.5,s*.02,i===2?'#f5a300':'#2ee58a')).join('');
  const pv=-V*.35,px=-pv,py=pv*ISO;
  g=csh(U,V)+box(U,V,Z,0,PAL('v'),{rf,lf:`<rect x="${f1(U*.2)}" y="${f1(Z*.3)}" width="${f1(U*1.1)}" height="${f1(Z*.4)}" rx="1.5" fill="#2a3138" opacity=".7"/>`})+
   `<g transform="translate(${f1(px)} ${f1(py)})">${box(PU,PV,PZ,Z,['#f4f6f8','#ffffff','#d6dce1'],{lf})}${box(s*.08,s*.04,s*.05,Z+PZ-s*.02,['#d9dfe4','#aab4bc','#8a959e'])}</g>`;
  top=py-(PU+PV)*ISO-Z-PZ-s*.05;return {g,top}}
 // event bus: a conveyor carrying three envelopes
 if(n.t==='bus'){const U=s*.5,V=s*.13,Z=s*.1,eu=s*.075,ev=s*.06,ez=s*.075;
  const chev=x=>`<path d="M${f1(x-V*.3)} ${f1(-V*.5)}L${f1(x+V*.1)} 0L${f1(x-V*.3)} ${f1(V*.5)}" fill="none" stroke="#2ee58a" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>`;
  g=csh(U,V)+box(U,V,Z,0,DARK,{top:`<path d="M${f1(-U*.92)} 0H${f1(U*.92)}" stroke="#55616b" stroke-width="1" stroke-dasharray="3 3"/>`+chev(-U*.38)+chev(U*.16)+chev(U*.7),
   lf:[.12,.3,.48,.66,.84].map(x=>`<circle cx="${f1(2*U*x)}" cy="${f1(Z*.5)}" r="${f1(Z*.22)}" fill="#15191c"/>`).join('')});
  [[-.62,'#ffc976'],[-.1,'#86afe8'],[.44,'#8fdbb5']].forEach(([k,c])=>{const lf=`<path d="M0 0L${f1(eu)} ${f1(ez*.6)}L${f1(2*eu)} 0" fill="none" stroke="${OL}" stroke-width=".9"/>`;
   g+=`<g transform="${T(U*k,0)}">${box(eu,ev,ez,Z,['#ffffff',c,'#d6dce1'],{lf})}</g>`});
  top=-Z-ez-(eu+ev)*ISO+(-.62*U)*ISO;return {g,top}}
 // append-only event log: a strip of filled cells, the newest one glowing
 if(n.t==='evlog'){const U=s*.46,V=s*.14,Z=s*.12,z0=s*.05,N=6,cw=2*U/N,cols=['#ffc976','#86afe8','#8fdbb5','#c0b1f3','#ffc976','#2ee58a'];
  let lf='',tp='';for(let i=0;i<N;i++)lf+=`<rect class="olt" x="${f1(i*cw+cw*.12)}" y="${f1(Z*.18)}" width="${f1(cw*.76)}" height="${f1(Z*.64)}" rx="1.5" fill="${cols[i]}"/>`;
  for(let i=1;i<N;i++)tp+=`M${f1(-U+i*cw)} ${f1(-V)}V${f1(V)}`;
  g=csh(U,V)+box(U+s*.03,V+s*.03,z0,0,DARK)+box(U,V,Z,z0,PAPER,{lf,top:`<path class="olt" d="${tp}" fill="none"/><path d="M${f1(U-cw*.75)} ${f1(-V*.45)}L${f1(U-cw*.3)} 0L${f1(U-cw*.75)} ${f1(V*.45)}" fill="none" stroke="#1f9d61" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>`});
  const [ax,ay]=[U+s*.02,(U+s*.02)*ISO-z0-Z-s*.12];
  g+=`<path d="M${f1(ax+s*.1)} ${f1(ay-s*.06)}Q${f1(ax+s*.12)} ${f1(ay+s*.06)} ${f1(ax)} ${f1(ay+s*.06)}" fill="none" stroke="#1f9d61" stroke-width="2.2" stroke-linecap="round"/><path d="M${f1(ax+s*.04)} ${f1(ay+s*.01)}L${f1(ax)} ${f1(ay+s*.06)}L${f1(ax+s*.045)} ${f1(ay+s*.1)}" fill="none" stroke="#1f9d61" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>`;
  top=-(U+V)*ISO-Z-z0;return {g,top}}
 // a day's files: a stack of table sheets with a small calendar standing on top
 if(n.t==='files'){const U=s*.27,V=s*.33,Z=s*.03,dz=s*.07;g=csh(U,V);
  for(let i=0;i<3;i++){const o=(i-1)*s*.035;let tp='';
   if(i===2){for(let j=0;j<5;j++)tp+=`<rect x="${f1(-U*.82)}" y="${f1(-V*.8+j*V*.33)}" width="${f1(U*1.64)}" height="${f1(V*.2)}" rx="1.5" fill="${j===0?'#86afe8':'#e9eef2'}"/>`;
    tp+=`<path d="M${f1(-U*.25)} ${f1(-V*.8)}V${f1(V*.65)}M${f1(U*.35)} ${f1(-V*.8)}V${f1(V*.65)}" stroke="#b9c2c9" stroke-width="1"/>`}
   g+=`<g transform="${T(-o,o)}">`+box(U,V,Z,i*dz,PAPER,{top:tp})+`</g>`}
  const cu=s*.14,cz=s*.2,z0=2*dz+Z,W=2*cu,cv=-V*.55;
  const lf=`<rect x="0" y="0" width="${f1(W)}" height="${f1(cz*.3)}" fill="#e5484d"/>`+[0,1,2].map(r=>[0,1,2,3].map(c=>`<rect x="${f1(W*(.1+c*.215))}" y="${f1(cz*(.4+r*.19))}" width="${f1(W*.15)}" height="${f1(cz*.12)}" rx=".8" fill="${r===2&&c===1?'#e5484d':'#b9c2c9'}"/>`).join('')).join('')+
   [.3,.7].map(x=>`<rect x="${f1(W*x-1.5)}" y="${f1(-cz*.08)}" width="3" height="${f1(cz*.16)}" rx="1" fill="#55616b"/>`).join('');
  g+=`<g transform="${T(s*.04,cv)}">${box(cu,s*.015,cz,z0,['#ffffff','#ffffff','#d6dce1'],{lf})}</g>`;
  top=(s*.04+cv)*ISO-z0-cz-(cu+s*.015)*ISO-s*.03;return {g,top}}
 // nightly report: a printed page with a bar chart on a stand, and a crescent moon
 if(n.t==='report'){const U=s*.3,V=s*.025,Z=s*.5,z0=s*.04,W=2*U;
  let lf=`<rect x="${f1(W*.1)}" y="${f1(Z*.08)}" width="${f1(W*.55)}" height="${f1(Z*.07)}" rx="1" fill="#2a3138"/><rect x="${f1(W*.1)}" y="${f1(Z*.2)}" width="${f1(W*.35)}" height="${f1(Z*.04)}" rx="1" fill="#9ea9b2"/>`+
   `<path d="M${f1(W*.1)} ${f1(Z*.72)}H${f1(W*.9)}" stroke="#55616b" stroke-width="1.2"/>`;
  [[.36,'#8fdbb5'],[.22,'#86afe8'],[.3,'#ffc976'],[.16,'#c0b1f3']].forEach(([h,c],i)=>{lf+=`<rect class="olt" x="${f1(W*(.14+i*.19))}" y="${f1(Z*(.72-h))}" width="${f1(W*.13)}" height="${f1(Z*h)}" fill="${c}"/>`});
  lf+=[.8,.88].map((y,i)=>`<rect x="${f1(W*.1)}" y="${f1(Z*y)}" width="${f1(W*(.75-i*.25))}" height="${f1(Z*.035)}" rx="1" fill="#c4ccd2"/>`).join('');
  const mx=U*.85,my=-(U+V)*ISO-Z-z0-s*.06,mr=s*.09;
  g=csh(U,V*4)+box(U*1.06,V*3.2,z0,0,WOOD)+box(U,V,Z,z0,['#ffffff','#f6f8fa','#c4ccd2'],{lf})+
   `<path d="M${f1(mx)} ${f1(my-mr)}A${f1(mr)} ${f1(mr)} 0 1 0 ${f1(mx)} ${f1(my+mr)}A${f1(mr*.72)} ${f1(mr*.72)} 0 1 1 ${f1(mx)} ${f1(my-mr)}Z" fill="#ffc233" stroke="${OL}" stroke-width="1.1"/>`+
   `<path d="M${f1(mx+mr*.6)} ${f1(my-mr*1.1)}l${f1(s*.012)} ${f1(s*.025)}l${f1(s*.025)} ${f1(s*.012)}l${f1(-s*.025)} ${f1(s*.012)}l${f1(-s*.012)} ${f1(s*.025)}l${f1(-s*.012)} ${f1(-s*.025)}l${f1(-s*.025)} ${f1(-s*.012)}l${f1(s*.025)} ${f1(-s*.012)}Z" fill="#ffc233"/>`;
  top=Math.min(-(U+V)*ISO-Z-z0,my-mr);return {g,top}}
 // stream processor: a unit with flowing chevrons on top and a lightning bolt
 if(n.t==='strm'){const U=s*.32,V=s*.26,Z=s*.24,W=2*U;
  const chev=x=>`<path d="M${f1(x-V*.25)} ${f1(-V*.45)}L${f1(x+V*.15)} 0L${f1(x-V*.25)} ${f1(V*.45)}" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>`;
  const tp=`<path d="M${f1(-U*.85)} ${f1(-V*.75)}C${f1(-U*.3)} ${f1(-V*.25)} ${f1(U*.3)} ${f1(-V*1.1)} ${f1(U*.85)} ${f1(-V*.6)}" fill="none" stroke="#3c82e0" stroke-width="1.6"/>`+chev(-U*.45)+chev(U*.05)+chev(U*.55)+
   `<path d="M${f1(-U*.85)} ${f1(V*.7)}C${f1(-U*.3)} ${f1(V*.3)} ${f1(U*.3)} ${f1(V*1.05)} ${f1(U*.85)} ${f1(V*.6)}" fill="none" stroke="#3c82e0" stroke-width="1.6"/>`;
  let lf='';for(let i=0;i<3;i++){const y=Z*(.22+i*.24);lf+=`<rect x="${f1(W*.08)}" y="${f1(y)}" width="${f1(W*.84)}" height="${f1(Z*.13)}" rx="2" fill="#1f2d38"/>`+
   [0,1,2].map(j=>`<circle cx="${f1(W*(.2+j*.25+i*.08))}" cy="${f1(y+Z*.065)}" r="${f1(Z*.045)}" fill="${['#ffc976','#8fdbb5','#c0b1f3'][(i+j)%3]}"/>`).join('')}
  const B=2*V,rf=`<path d="M${f1(B*.58)} ${f1(Z*.1)}L${f1(B*.3)} ${f1(Z*.56)}H${f1(B*.5)}L${f1(B*.4)} ${f1(Z*.92)}L${f1(B*.76)} ${f1(Z*.42)}H${f1(B*.56)}L${f1(B*.68)} ${f1(Z*.1)}Z" fill="#ffc233" stroke="${OL}" stroke-width="1" stroke-linejoin="round"/>`;
  g=csh(U,V)+box(U,V,Z,0,PAL('b'),{top:tp,lf,rf});top=-(U+V)*ISO-Z;return {g,top}}
 // live dashboard: a monitor with a rising line, bars and a red live dot
 if(n.t==='live'){const U=s*.46,Z=s*.42,z0=s*.24,W=2*U;
  const pts=[[.08,.66],[.16,.6],[.24,.63],[.32,.52],[.4,.55],[.48,.42],[.56,.46],[.62,.3]].map(([x,y])=>f1(W*x)+' '+f1(Z*y));
  let sc=SCR(W,Z)+`<rect x="${f1(W*.07)}" y="${f1(Z*.12)}" width="${f1(W*.3)}" height="${f1(Z*.08)}" rx="1" fill="#2a3a46"/>`+
   `<circle cx="${f1(W*.46)}" cy="${f1(Z*.16)}" r="${f1(Z*.045)}" fill="#ff5a5f"/><circle cx="${f1(W*.46)}" cy="${f1(Z*.16)}" r="${f1(Z*.09)}" fill="#ff5a5f" opacity=".25"/>`+
   `<path d="M${pts.join('L')}" fill="none" stroke="#2ee58a" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>`+
   `<path d="M${f1(W*.07)} ${f1(Z*.78)}H${f1(W*.66)}" stroke="#2a3a46" stroke-width="1"/>`;
  [.22,.3,.18,.38].forEach((h,i)=>{sc+=`<rect x="${f1(W*(.71+i*.055))}" y="${f1(Z*(.78-h))}" width="${f1(W*.04)}" height="${f1(Z*h)}" rx="1" fill="${i===3?'#ffc233':'#9fc4f5'}"/>`});
  g=MON(U,Z,z0,sc);top=-(U+s*.035)*ISO-Z-z0;return {g,top}}
 return null};
"""

# notes on the same node are spaced so they never overlap
SPACE = r"""
STEPS.forEach(st=>{const o=[],last={};let t=0;for(const it of st.f){if(it&&it.n){const id=it.n[0];if(last[id]!=null&&t-last[id]<2100){const w=2100-(t-last[id]);o.push({w});t+=w}last[id]=t;t+=700}else if(it&&it.w)t+=it.w;else t+=900;o.push(it)}st.f=o});
"""

# ============ 1. Redundancy & failover ============
REDUNDANCY = REL_ICONS + r"""
const SCALE=.84;
const NODES={user:{t:'ph',l:'손님',e:'Shopper',tile:'a',d:'쇼핑몰에서 물건을 주문하는 손님입니다.',de:'A customer placing orders at the online shop.'},lb:{t:'lb',l:'로드 밸런서',e:'Load balancer',tile:'w',d:'들어온 주문을 살아 있는 웹 서버들에 나눠 보내는 장치입니다.',de:'Spreads incoming orders over the web servers that are still working.'},
 web1:{t:'srv',chip:'WEB',l:'웹 서버 A',e:'Web server A',tile:'g',d:'주문을 받아 DB에 저장을 맡기는 첫 번째 웹 서버로, 영역 A에 있습니다.',de:'The first web server: it takes orders and asks the DB to save them. It sits in zone A.'},web2:{t:'srv',chip:'WEB',l:'웹 서버 B',e:'Web server B',tile:'g',d:'웹 서버 A와 똑같은 일을 하는 두 번째 웹 서버로, 영역 B에 있습니다.',de:'A second web server doing the same job as A. It sits in zone B.'},
 dbP:{t:'db',l:'메인 DB',e:'Main DB',tile:'b',d:'평소에 모든 주문을 저장하는 메인 데이터베이스입니다.',de:'The main database that saves every order in normal times.'},dbS:{t:'db',l:'대기 DB',e:'Standby DB',tile:'b',d:'메인 DB의 내용을 늘 복사해 두었다가, 고장 나면 대신 일하는 대기 데이터베이스입니다.',de:'A standby database that keeps a copy of everything and takes over if the main one fails.'},
 hc:{t:'hchk',l:'감시 프로그램',e:'Health checker',tile:'v',d:'서버들에 계속 "괜찮아?"라고 묻고, 고장이면 장애 조치를 시작하는 감시 프로그램입니다.',de:'A checker that keeps asking the servers "Are you OK?" and starts failover when one stops answering.'},bak:{t:'vault',l:'먼 리전의 복사본',e:'Copy · far region',tile:'m',d:'도시 전체가 멈추는 재해에 대비해 아주 먼 지역에 둔 데이터 복사본입니다.',de:'A copy of the data kept in a far-away region, in case a whole city goes down.'}};
const LAND={user:[0,.5],lb:[.22,.5],web1:[.47,0],dbP:[.75,0],web2:[.47,1],dbS:[.75,1],hc:[1,0],bak:[1,1]};
const PORT={user:[.12,0],hc:[.75,0],lb:[.1,.5],web1:[.45,.3],dbP:[.9,.3],web2:[.45,.7],dbS:[.9,.7],bak:[.2,1]};
const ZONES=[{ids:['web1','dbP'],l:'ZONE A'},{ids:['web2','dbS'],l:'ZONE B'},{ids:['bak'],l:'REGION 2',c:'core'}];
const ZSTEPS=[5,6];
(()=>{const nm=document.getElementById('num');if(!nm)return;new MutationObserver(()=>{const z=document.getElementById('gZ');if(z){z.style.transition='opacity .45s';z.style.opacity=ZSTEPS.includes(cur)?1:0}}).observe(nm,{childList:true,characterData:true,subtree:true})})();
const E=(on,dim=[])=>[...on.map(([a,b])=>[a,b,'']),...dim.map(([a,b])=>[a,b,'d'])];
const FRONT=[['user','lb'],['lb','web1'],['lb','web2']];
const SHOW=['user','lb','web1','web2','dbP','dbS'],SHOW2=[...SHOW,'hc'],SHOW3=[...SHOW2,'bak'];
const STEPS=[
{t:'하나가 멈추면 전부 멈춘다',te:'One part breaks, everything stops',se:'With only one web server, a single crash closes the whole shop.',s:'웹 서버가 한 대뿐이면, 그 한 대가 고장 날 때 가게 전체가 문을 닫는다.',
 show:['user','web1','dbP'],st:{web1:'dead'},e:E([['user','web1'],['web1','dbP']]),m:['웹 서버 1대','고칠 때까지','받지 못함','하나뿐인 다리'],
 x:'작은 온라인 쇼핑몰이 있다고 해 봅시다. 손님의 주문은 웹 서버 한 대를 거쳐, 주문을 저장하는 데이터베이스(DB) 한 대에 들어갑니다. 어느 날 밤, 웹 서버의 전원 장치가 고장 났습니다. 대신 일할 서버가 없으니 손님은 주문을 할 수 없습니다. 이렇게 하나만 고장 나도 전체가 멈추는 부품을 단일 장애점(SPOF)이라고 합니다.',
 k:'섬과 육지를 잇는 다리가 하나뿐이면, 그 다리가 막히는 순간 섬 전체가 고립됩니다. 이중화는 이런 "하나뿐인 다리"를 찾는 일에서 시작합니다.',
 xe:'Picture a small online shop. A customer\'s order goes through one web server and is saved in one database (DB), the place that stores orders. One night the web server\'s power supply breaks. There is no other server to step in, so nobody can place an order. A part like this, where one failure stops everything, is called a single point of failure (SPOF).',
 ke:'If only one bridge connects an island to the mainland, the whole island is cut off the moment that bridge closes. Redundancy starts with finding these only bridges.',
 ps:{web1:'Crashed',user:'Shop is down',dbP:'Idle · no orders'},
 f:[['user','web1','Order'],['web1','dbP','Save'],['dbP','web1','Saved','ack'],['web1','user','Thanks!','ack'],{n:['web1','Power failure']},['user','web1','Order','lost'],{n:['user','Shop is down']}]},
{t:'똑같은 서버를 하나 더',te:'Two servers, both working',se:'A load balancer splits orders between two servers. If one dies, the other takes them all.',s:'로드 밸런서가 주문을 두 서버에 나눠 준다. 하나가 멈추면 남은 하나가 모두 받는다.',
 show:['user','lb','web1','web2','dbP'],st:{web1:'dead'},e:E([...FRONT,['web1','dbP'],['web2','dbP']]),m:['웹 서버 2대','거의 0초','0건','계산대 두 곳'],
 x:'이번에는 웹 서버를 두 대로 늘리고, 그 앞에 로드 밸런서(들어온 요청을 여러 서버에 나눠 주는 장치)를 둡니다. 이렇게 같은 일을 하는 부품을 여럿 두는 것을 이중화라고 합니다. 두 서버가 평소에 함께 일하는 방식은 액티브-액티브(active-active)라고 부릅니다. 주문이 들어오면 로드 밸런서가 A와 B에 번갈아 보냅니다. A가 멈추면 B가 모든 주문을 받으니, 손님은 고장을 거의 느끼지 못합니다.',
 k:'마트 계산대가 둘이면, 한 곳이 고장 나도 줄이 조금 길어질 뿐 계산은 계속됩니다. 다만 B 혼자서도 모든 손님을 감당할 만큼 넉넉해야 진짜 대비가 됩니다.',
 xe:'Now we use two web servers and put a load balancer (a device that spreads incoming requests over several servers) in front of them. Having several parts that do the same job is called redundancy. When both servers work at the same time, it is called active-active. The load balancer sends orders to A and B in turn. If A stops, B takes every order, so customers barely notice.',
 ke:'With two checkout counters, if one breaks the line just gets a bit longer and checkout continues. But B must be big enough to handle every customer on its own, or it is not real protection.',
 ps:{web1:'Crashed',lb:'Sends all to B',web2:'Active · all orders'},
 f:[['user','lb','Order 1'],['lb','web1','Order 1'],['user','lb','Order 2'],['lb','web2','Order 2'],{n:['web1','Crashed']},['user','lb','Order 3'],['lb','web2','Order 3','push'],{n:['web2','Still serving']}]},
{t:'대기 선수를 둔다',te:'A standby waits: active-passive',se:'Only the main DB saves orders. The standby copies every change and waits.',s:'메인 DB만 주문을 저장하고, 대기 DB는 바뀐 내용을 모두 복사하며 기다린다.',
 show:SHOW,e:E([['web1','dbP'],['web2','dbP'],['dbP','dbS']],FRONT),m:['메인 DB → 대기 DB','—','0건','후보 골키퍼'],
 x:'DB는 웹 서버처럼 둘이 함께 쓰기가 어렵습니다. 두 DB가 동시에 같은 재고 숫자를 고치면 숫자가 엉킬 수 있기 때문입니다. 그래서 DB는 보통 액티브-패시브(active-passive) 방식을 씁니다. 메인 DB 한 대만 주문을 저장하고, 대기 DB는 바뀐 내용을 그대로 복사해 받으며 기다립니다. 메인 DB에 1042번 주문이 저장되면, 대기 DB에도 곧바로 같은 주문이 생깁니다.',
 k:'축구팀의 후보 골키퍼와 같습니다. 경기에는 나서지 않지만 몸을 풀며 기다리다, 주전이 다치면 바로 들어갑니다. 대기 DB가 늘 최신 내용을 갖고 있어야 곧바로 넘겨받을 수 있습니다.',
 xe:'A database is harder to share than a web server. If two DBs change the same stock number at the same moment, the numbers can get mixed up. So databases usually run active-passive. Only the main DB saves orders, and the standby DB receives a copy of every change while it waits. When order 1042 is saved on the main DB, the same order appears on the standby right away.',
 ke:'It is like a backup goalkeeper. They do not play, but they stay warmed up and go in the moment the starter is hurt. The standby must always have the latest data to take over at once.',
 ps:{dbP:'Active · saves orders',dbS:'Passive · copying'},
 f:[['web1','dbP','Order #1042'],{n:['dbP','Saved']},['dbP','dbS','Copy #1042','push'],{n:['dbS','Copied · waiting']},['web2','dbP','Order #1043'],['dbP','dbS','Copy #1043','push']]},
{t:'살아 있는지 계속 묻는다',te:'Are you alive? Health checks',se:'A checker asks the main DB "OK?" every 5 s. After 3 missed replies, it calls it down.',s:'감시 프로그램이 5초마다 "괜찮아?"라고 묻는다. 3번 연속 대답이 없으면 멈춘 것으로 본다.',
 show:SHOW2,st:{dbP:'dead'},e:E([['hc','dbP'],['hc','dbS']],[...FRONT,['web1','dbP'],['web2','dbP'],['dbP','dbS']]),m:['감시 프로그램','약 15초','0건 (잠시 오류)','맥박 재기'],
 x:'고장을 빨리 알아채려면 누군가 계속 지켜봐야 합니다. 헬스 체크(health check)는 감시 프로그램이 서버에 "괜찮아?" 하고 짧은 질문을 정해진 간격으로 보내는 것입니다. 이 가게는 5초마다 두 DB에 묻고, "OK"가 오면 정상으로 봅니다. 그런데 메인 DB의 디스크가 고장 나 대답이 오지 않습니다. 감시 프로그램은 한 번 놓친 것으로 판단하지 않고, 3번 연속 대답이 없을 때 "멈췄다"고 결정합니다.',
 k:'병원에서 환자의 맥박을 계속 재는 것과 같습니다. 한 번 놓쳤다고 바로 판정하지 않는 이유는, 네트워크가 잠깐 느린 것을 고장으로 착각하지 않기 위해서입니다.',
 xe:'To notice a failure quickly, something has to keep watching. A health check means a checker program sends a short "Are you OK?" question to a server at a fixed interval. This shop asks both DBs every 5 seconds and treats an "OK" as healthy. Then the main DB\'s disk breaks and no answer comes back. The checker does not judge on one miss; it decides "it is down" only after 3 misses in a row.',
 ke:'It is like a hospital monitoring a patient\'s pulse. One missed reply is not enough, so a short network slowdown is not mistaken for a failure.',
 ps:{hc:'3 checks missed',dbP:'No reply → down',dbS:'Standby · OK'},
 f:[{p:[['hc','dbP','OK?','beat'],['hc','dbS','OK?','beat']]},{p:[['dbP','hc','OK','ack'],['dbS','hc','OK','ack']]},{n:['dbP','Disk failure']},['hc','dbP','OK? (1)','lost'],['hc','dbP','OK? (2)','lost'],['hc','dbP','OK? (3)','lost'],{n:['hc','3 misses → down']}]},
{t:'예비가 일을 넘겨받는다',te:'Failover: the standby takes over',se:'The checker promotes the standby, and the web servers switch to it. About 30 s, no human needed.',s:'감시 프로그램이 대기 DB를 메인으로 올리고, 웹 서버가 새 메인으로 갈아탄다. 사람 없이 약 30초.',
 show:SHOW2,st:{dbP:'dead'},e:E([['hc','dbS'],['web1','dbS'],['web2','dbS']],FRONT),m:['대기 DB → 새 메인','약 30초 (목표 1분)','0건','후보 선수 교체'],
 x:'감시 프로그램은 곧바로 장애 조치(failover, 고장 난 서버 대신 예비 서버가 일을 넘겨받는 것)를 시작합니다. 먼저 대기 DB에게 "이제 네가 메인이다"라고 알려 승격시킵니다. 다음으로 웹 서버들이 새 메인 DB로 주문을 보내도록 연결 주소를 바꿉니다. 이 모든 일이 사람 없이 자동으로 일어나, 약 30초 만에 주문이 다시 저장됩니다. 멈춘 시간을 얼마까지 허용할지 정한 목표를 RTO(복구 목표 시간)라고 하며, 이 가게의 RTO는 1분입니다.',
 k:'후보 선수가 바로 교체 투입되는 것과 같습니다. 사람이 새벽에 일어나 고치면 30분은 걸리지만, 자동 장애 조치는 30초면 끝납니다. 고장 난 옛 메인이 되살아나 자기가 메인이라고 착각하지 않도록, 확실히 떼어 놓는 것도 중요합니다.',
 xe:'The checker starts a failover right away (the standby server taking over the work of the broken one). First it tells the standby DB "you are the main now" and promotes it. Next the web servers switch their connection address so new orders go to the new main DB. All of this happens automatically, with no person involved, and orders are saved again in about 30 seconds. The target for how long the shop may be down is called the RTO (recovery time objective); this shop\'s RTO is 1 minute.',
 ke:'It is like sending in a substitute player at once. A person woken up at night needs about 30 minutes, but automatic failover takes 30 seconds. It also matters to firmly cut off the old main, so it never comes back thinking it is still in charge.',
 ps:{hc:'Failover in 30 s',dbS:'Promoted → main',dbP:'Down · cut off'},
 f:[{n:['hc','Start failover']},['hc','dbS','Promote','push'],{n:['dbS','I am main now']},{n:['web1','Switch DB address']},['web1','dbS','Order #1044'],['dbS','web1','Saved','ack'],['web2','dbS','Order #1045'],['dbS','web2','Saved','ack']]},
{t:'멀리 떨어뜨려 둔다',te:'Spread out: zones and regions',se:'Keep the pair in two separate buildings (zones), and one more copy in a far-away region.',s:'두 서버를 서로 다른 건물(가용 영역)에 두고, 아주 먼 지역(리전)에도 복사본을 둔다.',
 show:SHOW3,st:{web1:'dead',dbP:'dead'},e:E([['user','lb'],['lb','web2'],['web2','dbS'],['dbP','dbS'],['dbP','bak'],['hc','dbS']],[['lb','web1']]),m:['영역 A · 영역 B · 리전 2','약 30초','0건','금고 두 곳'],
 x:'고친 DB를 다시 메인으로 돌려놓았습니다. 그런데 두 서버가 같은 건물에 있으면, 건물에 정전이 나는 순간 둘 다 멈춥니다. 그래서 클라우드는 한 도시 안에 전기와 냉방을 따로 쓰는 데이터센터를 여러 곳 두는데, 이것을 가용 영역(availability zone)이라고 합니다. 메인 DB는 영역 A에, 대기 DB는 영역 B에 두면 영역 A가 정전으로 멈춰도 영역 B가 일을 넘겨받습니다. 지진처럼 도시 전체가 멈추는 재해에 대비해, 아주 먼 리전(region, 다른 지역의 데이터센터 묶음)에도 복사본을 보내 둡니다.',
 k:'중요한 서류를 집 금고와 은행 금고에 나눠 두는 것과 같습니다. 멀리 둘수록 안전하지만 복사가 오가는 데 시간이 걸려서, 먼 리전의 복사본은 몇 초씩 늦을 수 있습니다.',
 xe:'The repaired DB is back as the main. But if both servers sit in the same building, a power cut there stops them both. So a cloud keeps several data centers in one city, each with its own power and cooling; these are called availability zones. Put the main DB in zone A and the standby in zone B, and zone B takes over when zone A loses power. For disasters that stop a whole city, like an earthquake, a copy is also sent to a far-away region (a group of data centers in another area).',
 ke:'It is like keeping important papers in a safe at home and another at the bank. Farther is safer, but copies take longer to travel, so the far region\'s copy can be a few seconds behind.',
 ps:{dbP:'Zone A: power down',dbS:'Zone B: now main',bak:'Copy, 5 s behind'},
 f:[['dbP','dbS','Copy (same city)','push'],['dbP','bak','Copy (far away)','push'],{n:['web1','Power cut']},{n:['dbP','Power cut']},['hc','dbS','Promote','push'],['user','lb','Order'],['lb','web2','Order'],['web2','dbS','Save'],{n:['dbS','Zone B serving']}]},
{t:'목표를 정하고 연습한다',te:'Set targets, then practice failover',se:'RTO: how fast you must reopen. RPO: how much data you may lose. Test both with a drill.',s:'RTO는 다시 열기까지의 시간, RPO는 잃어도 되는 데이터의 양. 훈련으로 둘 다 확인한다.',
 show:SHOW3,st:{dbP:'off'},e:E([['hc','dbP'],['hc','dbS'],['web2','dbS'],['web1','dbS']],[...FRONT,['dbS','bak']]),m:['새벽 훈련','28초 (목표 1분)','0건 (목표 5초 분량)','소방 훈련'],
 x:'이중화를 해 두어도, 실제로 잘 넘어가는지는 직접 해 보기 전엔 모릅니다. 그래서 먼저 두 가지 목표를 정합니다. RTO는 "얼마나 빨리 다시 열어야 하나"이고, 이 가게는 1분입니다. RPO(복구 목표 시점)는 "최대 얼마만큼의 데이터를 잃어도 되나"이고, 이 가게는 5초 동안의 주문입니다. 손님이 적은 새벽에 일부러 메인 DB를 꺼 보았더니, 28초 만에 넘어갔고 사라진 주문이 없어 두 목표를 모두 지켰습니다.',
 k:'소방 훈련을 한 번도 안 한 건물은, 진짜 불이 났을 때 비상구가 잠겨 있을 수도 있습니다. 그래서 일부러 서버를 끄는 훈련을 정기적으로 하고, 아예 평소에도 무작위로 끄는 회사도 있습니다.',
 xe:'Even with redundancy, you do not know failover really works until you try it. So first you set two targets. RTO asks "how fast must we reopen?"; for this shop it is 1 minute. RPO (recovery point objective) asks "how much data can we afford to lose?"; for this shop it is 5 seconds of orders. In a drill at dawn, when few customers shop, the team turned off the main DB on purpose: it switched over in 28 seconds with no orders missing, so both targets were met.',
 ke:'A building that never holds a fire drill may find its emergency exit locked during a real fire. So teams switch servers off on purpose on a regular schedule, and some companies even switch them off at random every day.',
 ps:{dbP:'Off on purpose (drill)',dbS:'Took over in 28 s',hc:'RTO ✓ · RPO ✓',user:'No orders missing'},
 f:[{n:['hc','Drill at 4 AM']},['hc','dbP','Turn off','push'],{n:['dbP','Off on purpose']},['hc','dbS','Promote','push'],['web2','dbS','Order'],['dbS','web2','Saved','ack'],{n:['hc','Back in 28 s']},{n:['dbS','No orders missing']}]}];
""" + SPACE + r"""
const MLAB=['지금 보는 곳','멈춘 시간','잃은 주문','비유'];
"""

# ============ 2. Sagas ============
SAGAS = REL_ICONS + r"""
const SCALE=.86;
const NODES={user:{t:'ph',l:'여행자',e:'Traveler',tile:'a',d:'항공권, 호텔, 결제를 한 번에 예약하려는 여행자 민아입니다.',de:'Mina, a traveler booking a flight, a hotel and the payment in one go.'},trip:{t:'orch',l:'여행 서비스',e:'Trip service',tile:'v',d:'여행 예약 전체를 맡아 각 서비스에 할 일을 시키고 진행 상황을 적어 두는 서비스입니다.',de:'Runs the whole trip booking: tells each service what to do and records how far it has got.'},
 fl:{t:'svc',g:'plane',p:'b',l:'항공 서비스',e:'Flight service',tile:'w',d:'항공 좌석을 예약하고 취소하며, 자기만의 DB를 가진 서비스입니다.',de:'Books and cancels plane seats, and keeps its own database.'},ht:{t:'svc',g:'bed',p:'a',l:'호텔 서비스',e:'Hotel service',tile:'w',d:'호텔 방을 예약하고 취소하며, 자기만의 DB를 가진 서비스입니다.',de:'Books and cancels hotel rooms, and keeps its own database.'},
 pay:{t:'svc',g:'card',p:'g',l:'결제 서비스',e:'Payment service',tile:'w',d:'카드 결제를 하고, 결제 기록을 자기만의 DB에 저장하는 서비스입니다.',de:'Charges the card and saves payments in its own database.'},bus:{t:'bus',l:'이벤트 버스',e:'Event bus',tile:'m',d:'서비스들이 "무슨 일이 일어났다"는 이벤트를 올리고 듣는 공용 통로입니다.',de:'A shared channel where services post and listen for events saying "something happened".'}};
const LAND={user:[0,.5],trip:[.36,.05],bus:[.36,.95],fl:[.82,0],ht:[.82,.5],pay:[.82,1]};
const PORT={user:[.15,0],trip:[.15,.36],bus:[.15,.84],fl:[.85,.16],ht:[.85,.55],pay:[.85,.94]};
const ZONES=[];
const E=(on,dim=[])=>[...on.map(([a,b])=>[a,b,'']),...dim.map(([a,b])=>[a,b,'d'])];
const ORC=[['trip','fl'],['trip','ht'],['trip','pay']],CHO=[['trip','bus'],['bus','fl'],['bus','ht'],['bus','pay']];
const SHOW=['user','trip','fl','ht','pay'],SHOW2=[...SHOW,'bus'];
const STEPS=[
{t:'한 번에 묶을 수 없다',te:'One transaction can\'t cover three services',se:'Flight, hotel and payment each keep their own database, so one transaction can\'t wrap them all.',s:'항공·호텔·결제 서비스는 DB를 각자 따로 갖고 있어서, 트랜잭션 하나로 묶을 수 없다.',
 show:SHOW,e:E([['user','trip'],...ORC]),m:['여행 서비스','아직 없음','0원','세 가게 따로 계산'],
 x:'민아는 제주 여행을 예약하려고 합니다. 항공권, 호텔, 결제가 모두 되어야 하고, 하나라도 안 되면 아무것도 예약되지 않아야 합니다. DB가 하나라면 트랜잭션(여러 작업을 "전부 성공 아니면 전부 취소"로 묶는 기능)이 이 일을 해 줍니다. 하지만 항공, 호텔, 결제 서비스는 각자 자기 DB를 따로 갖고 있습니다. 한 DB의 트랜잭션은 다른 서비스의 DB까지 묶을 수 없습니다.',
 k:'세 가게에서 각각 계산하는 것과 같습니다. 빵집 계산대가 옆 가게의 계산까지 한꺼번에 취소해 줄 수는 없습니다. 모두를 잠가 두고 한꺼번에 확정하는 방법도 있지만, 한 곳만 느려도 전부 기다려야 해서 잘 쓰지 않습니다.',
 xe:'Mina wants to book a trip to Jeju. The flight, the hotel and the payment must all succeed, and if any one fails, nothing should be booked. With a single DB, a transaction (a feature that groups several changes as "all succeed or all cancel") would handle this. But the flight, hotel and payment services each keep their own separate DB. A transaction in one DB cannot cover another service\'s DB.',
 ke:'It is like paying separately at three shops. The bakery\'s register cannot cancel the shop next door\'s sale for you. There is a way to lock everyone and commit together, but if one place is slow, everyone waits, so it is rarely used.',
 ps:{fl:'Own DB',ht:'Own DB',pay:'Own DB',trip:'No shared transaction'},
 f:[['user','trip','Book Jeju trip'],{n:['trip','Flight + hotel + pay']},{n:['fl','Flight DB']},{n:['ht','Hotel DB']},{n:['pay','Payment DB']},{n:['trip','One transaction? No']}]},
{t:'작은 단계로 나눈다: 사가',te:'A saga: a chain of small steps',se:'Book the seat, then the room, then charge the card. Each step saves in its own DB right away.',s:'좌석 예약 → 방 예약 → 결제. 각 단계는 자기 DB에 바로 저장된다.',
 show:SHOW,e:E([['user','trip'],...ORC]),m:['항공 → 호텔 → 결제','3단계 모두 완료','50만 원','할 일 목록 지우기'],
 x:'사가(saga)는 큰 작업을 서비스별 작은 단계로 나누어, 차례로 하나씩 처리하는 방법입니다. 여행 서비스가 먼저 항공 서비스에 좌석 예약을 부탁하고, 항공 서비스는 자기 DB에 바로 저장합니다. 다음으로 호텔 서비스가 방을 잡고, 마지막으로 결제 서비스가 카드에서 50만 원을 결제합니다. 각 단계는 자기 DB 안에서는 보통의 트랜잭션이라 확실하게 저장됩니다. 세 단계가 모두 끝나면 여행 예약이 완료됩니다.',
 k:'여행 준비 목록을 위에서부터 하나씩 지워 나가는 것과 같습니다. 대신 중간에는 "비행기는 됐는데 호텔은 아직"인 상태가 잠깐 생기는데, 이것을 받아들이는 것이 사가의 특징입니다.',
 xe:'A saga splits a big job into small steps, one per service, and runs them one after another. First the trip service asks the flight service to book a seat, and the flight service saves it in its own DB right away. Next the hotel service books a room, and finally the payment service charges 500,000 won to the card. Each step is an ordinary transaction inside its own DB, so it is saved for sure. When all three steps are done, the trip is booked.',
 ke:'It is like ticking off a travel checklist from the top. In between, there is a short moment of "flight done, hotel not yet", and accepting that moment is what makes it a saga.',
 ps:{fl:'Seat 12A booked',ht:'Room 805 booked',pay:'Paid 500,000 won',user:'Trip confirmed'},
 f:[['user','trip','Book trip'],['trip','fl','1. Book seat'],['fl','trip','Seat 12A ✓','ack'],['trip','ht','2. Book room'],['ht','trip','Room 805 ✓','ack'],['trip','pay','3. Charge'],['pay','trip','Paid ✓','ack'],['trip','user','Confirmed','ack']]},
{t:'실패하면 거꾸로 되돌린다',te:'Undo in reverse: compensating actions',se:'The card is rejected, so the saga cancels the room, then the seat.',s:'결제가 거절되면, 사가는 호텔 방을 먼저, 항공 좌석을 다음에 취소한다.',
 show:SHOW,e:E([['user','trip'],...ORC]),m:['결제 실패 → 호텔 → 항공','모두 취소됨','0원','환불'],
 x:'이번에는 카드 한도가 부족해 결제가 거절되었습니다. 항공 좌석과 호텔 방은 이미 각자의 DB에 저장되어 있어서, 저절로 없던 일이 되지 않습니다. 그래서 사가는 단계마다 되돌리는 작업을 미리 정해 둡니다. 이것을 보상 작업(compensating action)이라고 하며, "방 예약"의 보상은 "방 취소", "좌석 예약"의 보상은 "좌석 취소"입니다. 여행 서비스는 끝난 단계를 거꾸로 되짚으며, 호텔을 먼저 취소하고 항공을 다음에 취소합니다.',
 k:'온라인으로 산 물건을 무를 때, 주문 기록을 지우는 대신 환불을 합니다. 보상 작업도 기록을 지우지 않고 "취소했다"는 새 기록을 남깁니다.',
 xe:'This time the card limit is too low and the payment is rejected. The seat and the room are already saved in their own DBs, so they do not undo themselves. That is why a saga defines an undo action for every step in advance. These are called compensating actions: the compensation for "book room" is "cancel room", and for "book seat" it is "cancel seat". The trip service walks back through the finished steps, cancelling the hotel first and the flight next.',
 ke:'When you return something you bought online, the order is not erased; you get a refund. Compensating actions work the same way: instead of deleting records, they add a new "cancelled" record.',
 ps:{pay:'Card rejected',ht:'Room cancelled',fl:'Seat cancelled',user:'Not booked · 0 won'},
 f:[['trip','fl','Book seat'],['fl','trip','✓','ack'],['trip','ht','Book room'],['ht','trip','✓','ack'],['trip','pay','Charge'],{n:['pay','Card limit!']},['pay','trip','Rejected'],['trip','ht','Cancel room','push'],['ht','trip','Cancelled','ack'],['trip','fl','Cancel seat','push'],['fl','trip','Cancelled','ack'],['trip','user','Not booked','ack']]},
{t:'지휘자가 순서를 쥔다',te:'Orchestration: one conductor',se:'The trip service directs every step and writes its progress down, so it can resume after a restart.',s:'여행 서비스가 모든 단계를 지휘하고 진행 상황을 적어 두어, 재시작해도 이어 간다.',
 show:SHOW,e:E([['user','trip'],...ORC]),m:['여행 서비스 (지휘자)','2단계 완료 → 3단계','50만 원','오케스트라 지휘자'],
 x:'지금까지처럼 한 서비스가 전체 순서를 지휘하는 방식을 오케스트레이션(orchestration)이라고 합니다. 지휘자인 여행 서비스는 "항공 완료, 호텔 완료"처럼 진행 상황을 자기 DB에 적어 둡니다. 그래서 여행 서비스가 중간에 재시작되어도, 기록을 읽고 멈춘 단계부터 이어 갑니다. 흐름이 한곳에 모여 있어 "이 예약은 지금 어디까지 왔나"를 한눈에 볼 수 있습니다. 대신 지휘자가 모든 서비스를 알아야 하므로, 지휘자가 너무 커지지 않게 조심해야 합니다.',
 k:'오케스트라 지휘자는 악보를 보며 언제 어떤 악기가 들어올지 신호를 줍니다. 연주자는 지휘자만 보면 되고, 다른 악기의 악보는 몰라도 됩니다.',
 xe:'When one service directs the whole order of steps, as we have seen so far, it is called orchestration. The trip service, as the conductor, writes its progress in its own DB, like "flight done, hotel done". So if the trip service restarts halfway, it reads that record and continues from the step where it stopped. Because the flow lives in one place, you can see at a glance how far each booking has got. The downside is that the conductor must know every service, so you have to keep it from growing too big.',
 ke:'An orchestra conductor reads the score and signals when each instrument comes in. Players only need to watch the conductor; they do not need the other instruments\' parts.',
 ps:{trip:'Restarted · read log',fl:'Done ✓',ht:'Done ✓',pay:'Step 3 → paid ✓'},
 f:[['trip','fl','Book seat'],['fl','trip','✓','ack'],{n:['trip','Log: flight ✓']},['trip','ht','Book room'],['ht','trip','✓','ack'],{n:['trip','Log: hotel ✓']},{n:['trip','Restarting…']},{n:['trip','Read log → step 3']},['trip','pay','Charge','push'],['pay','trip','Paid ✓','ack']]},
{t:'지휘자 없이 신호로',te:'Choreography: react to events',se:'No conductor: each service listens for the last event and posts its own.',s:'지휘자 없이, 각 서비스가 앞 단계의 이벤트를 듣고 자기 일을 한 뒤 다음 이벤트를 올린다.',
 show:SHOW2,e:E(CHO,[['user','trip']]),m:['이벤트 버스','이벤트 4개로 완료','50만 원','군무'],
 x:'다른 방법은 서비스들이 이벤트("무슨 일이 일어났다"는 알림)에 반응하게 하는 코레오그래피(choreography)입니다. 여행 서비스는 "여행 요청됨" 이벤트를 이벤트 버스에 올리기만 합니다. 항공 서비스가 그 이벤트를 듣고 좌석을 잡은 뒤 "좌석 예약됨"을 올리고, 호텔 서비스가 그걸 듣고 방을 잡습니다. 결제 서비스는 "방 예약됨"을 듣고 결제합니다. 실패하면 "결제 실패"를 올리고, 이를 들은 호텔과 항공이 각자 취소합니다.',
 k:'무용수들이 지휘자 없이 음악과 옆 사람의 동작을 보고 자기 차례를 아는 군무와 같습니다. 서비스끼리 덜 얽히지만, 단계가 많아지면 전체 흐름을 따라가기 어렵습니다. 그래서 단계가 적으면 코레오그래피, 많고 복잡하면 오케스트레이션을 주로 고릅니다.',
 xe:'Another way is choreography, where services react to events (messages saying "something happened"). The trip service only posts a "trip requested" event to the event bus. The flight service hears it, books a seat, then posts "seat booked"; the hotel service hears that and books a room. The payment service hears "room booked" and charges the card. If something fails, it posts "payment failed", and the hotel and flight services each cancel their part when they hear it.',
 ke:'It is like a group dance with no conductor: dancers know their turn from the music and their neighbors\' moves. Services are less tied together, but with many steps the overall flow gets hard to follow. So teams usually choose choreography for a few steps and orchestration for many, complex steps.',
 ps:{fl:'Heard: TripRequested',ht:'Heard: SeatBooked',pay:'Heard: RoomBooked',trip:'Heard: Paid → done'},
 f:[['trip','bus','TripRequested','push'],['bus','fl','TripRequested'],['fl','bus','SeatBooked','push'],['bus','ht','SeatBooked'],['ht','bus','RoomBooked','push'],['bus','pay','RoomBooked'],['pay','bus','Paid','push'],['bus','trip','Paid'],{n:['trip','Trip confirmed']}]},
{t:'두 번 받아도 한 번만',te:'Idempotency: twice is the same as once',se:'A retried payment carries the same key, so the card is charged only once.',s:'다시 보낸 결제 요청에 같은 번호(키)가 붙어 있어, 카드에서는 한 번만 빠져나간다.',
 show:SHOW,e:E([['trip','pay']],[['user','trip'],['trip','fl'],['trip','ht']]),m:['결제 서비스','결제 1번만','50만 원 (두 번 아님)','엘리베이터 버튼'],
 x:'네트워크에서는 메시지가 늦거나 사라지는 일이 흔합니다. 결제는 성공했는데, "성공"이라는 응답이 도중에 사라졌다고 해 봅시다. 여행 서비스는 결과를 모르니 같은 결제 요청을 다시 보냅니다. 결제 서비스가 이것을 새 요청으로 보면 50만 원이 두 번 빠져나갑니다. 그래서 요청마다 고유한 번호(멱등성 키)를 붙이고, 결제 서비스는 이미 처리한 번호라면 다시 결제하지 않고 지난번 결과만 돌려줍니다.',
 k:'엘리베이터 버튼을 여러 번 눌러도 엘리베이터는 한 번만 옵니다. 이렇게 여러 번 해도 한 번 한 것과 결과가 같은 성질을 멱등성이라 하며, 사가의 모든 단계와 보상 작업은 멱등해야 합니다.',
 xe:'On a network, messages are often late or go missing. Suppose the payment succeeded but the "success" reply got lost on the way. The trip service does not know the result, so it sends the same payment request again. If the payment service treats it as a new request, 500,000 won is charged twice. So every request carries a unique number (an idempotency key), and if the payment service has already handled that number, it does not charge again and simply returns the earlier result.',
 ke:'Pressing the elevator button many times still brings the elevator only once. This property, where doing something many times has the same result as doing it once, is called idempotency, and every saga step and compensation should have it.',
 ps:{trip:'Retried with key T-77',pay:'Key seen · charged 1×'},
 f:[['trip','pay','Charge · key T-77'],{n:['pay','Charged ✓']},['pay','trip','OK','lost'],{n:['trip','No reply → retry']},['trip','pay','Charge · key T-77','push'],{n:['pay','T-77 already done']},['pay','trip','OK (same result)','ack']]},
{t:'저장과 알림을 함께',te:'The outbox pattern',se:'Save the payment and the event in one local transaction. A relay posts the event later.',s:'결제 기록과 보낼 이벤트를 한 번의 트랜잭션으로 함께 저장하고, 전달 프로그램이 나중에 보낸다.',
 show:SHOW2,e:E([['pay','bus'],['bus','trip']],[['bus','fl'],['bus','ht']]),m:['결제 서비스의 DB','결제와 이벤트 함께 저장','50만 원','회사 우편 발송함'],
 x:'코레오그래피에서는 서비스가 자기 DB에 저장하고, 이벤트도 보내야 합니다. 그런데 결제를 저장한 직후 서버가 꺼지면, 결제는 됐는데 "결제됨" 이벤트는 영영 나가지 않을 수 있습니다. 아웃박스(outbox) 패턴은 이벤트를 바로 보내지 않고, 결제 기록과 함께 같은 DB의 "보낼 편지함" 표에 한 번의 트랜잭션으로 적어 둡니다. 그러면 둘 다 저장되거나, 둘 다 저장되지 않거나 둘 중 하나입니다. 따로 도는 전달 프로그램이 편지함을 살펴 아직 안 보낸 이벤트를 버스에 올리고 "보냄" 표시를 합니다.',
 k:'회사에서 보낼 우편물을 발송함에 넣어 두면, 우편 담당자가 모아서 부칩니다. 담당자가 같은 편지를 두 번 부칠 수도 있으니, 받는 쪽은 앞에서 본 멱등성으로 중복을 걸러 냅니다.',
 xe:'In choreography, a service must both save to its own DB and send an event. But if the server shuts down right after saving the payment, the "paid" event may never go out, even though the payment happened. The outbox pattern does not send the event right away; it writes it into an "outbox" table in the same DB, together with the payment, in one transaction. So either both are saved or neither is. A separate relay program keeps checking the outbox, posts any unsent events to the bus, and marks them as sent.',
 ke:'At an office, you drop outgoing letters into the outbox tray and the mail clerk posts them. The clerk might post the same letter twice, so the receiver uses idempotency, as we just saw, to filter out duplicates.',
 ps:{pay:'Saved: pay + outbox',bus:'Paid event delivered',trip:'Trip confirmed'},
 f:[{n:['pay','Save payment']},{n:['pay','+ outbox row, same tx']},{n:['pay','Restart before send']},{n:['pay','Relay: 1 unsent']},['pay','bus','Paid','push'],{n:['pay','Mark as sent']},['bus','trip','Paid'],{n:['trip','Trip confirmed']}]}];
""" + SPACE + r"""
const MLAB=['지금 일하는 곳','예약 상태','카드 결제','비유'];
"""

# ============ 3. Batch & stream ============
BATCH = REL_ICONS + r"""
const SCALE=.84;
const NODES={shop:{t:'ph',c:'#ffc976',l:'쇼핑몰 앱',e:'Shop app',tile:'a',d:'손님이 물건을 사는 쇼핑몰 앱으로, 판매마다 이벤트를 하나씩 보냅니다.',de:'The shop app where customers buy things; it sends one event for each sale.'},log:{t:'evlog',l:'판매 기록',e:'Sales events',tile:'v',d:'판매 이벤트를 도착한 순서대로 쌓아 두는 기록 저장소입니다.',de:'Stores sales events in the order they arrive.'},
 files:{t:'files',l:'어제치 파일',e:'Yesterday\'s files',tile:'w',d:'어제 하루 동안의 판매 이벤트를 묶어 저장한 파일들입니다.',de:'Files holding all of yesterday\'s sales events.'},w1:{t:'srv',chip:'W1',l:'일꾼 1',e:'Worker 1',tile:'g',d:'배치 작업에서 파일의 절반을 읽고, 주방 분류의 합계를 내는 컴퓨터입니다.',de:'A computer in the batch job: it reads half the files and adds up the Kitchen total.'},w2:{t:'srv',chip:'W2',l:'일꾼 2',e:'Worker 2',tile:'g',d:'배치 작업에서 나머지 절반을 읽고, 책 분류의 합계를 내는 컴퓨터입니다.',de:'A computer in the batch job: it reads the other half and adds up the Books total.'},
 rep:{t:'report',l:'아침 보고서',e:'Nightly report',tile:'a',d:'밤새 배치 작업이 만들어 아침에 보는 어제 매출 보고서입니다.',de:'Yesterday\'s sales report, made overnight by the batch job and read in the morning.'},strm:{t:'strm',l:'스트림 처리기',e:'Stream processor',tile:'b',d:'판매 이벤트가 오는 즉시 하나씩 받아 합계와 1분 단위 숫자를 계산하는 프로그램입니다.',de:'Takes each sales event as it arrives and updates totals and per-minute counts.'},dash:{t:'live',l:'실시간 현황판',e:'Live dashboard',tile:'b',d:'지금 이 순간의 매출을 보여 주는 실시간 현황판입니다.',de:'A live dashboard showing sales right now.'}};
const LAND={shop:[0,.5],log:[.25,.5],files:[.47,0],w1:[.7,0],w2:[.7,.6],rep:[1,.26],strm:[.47,1],dash:[.88,1]};
const PORT={shop:[.15,0],files:[.85,0],log:[.15,.3],w1:[.85,.28],w2:[.35,.56],rep:[.85,.7],strm:[.15,.8],dash:[.68,1]};
const ZONES=[];
const E=(on,dim=[])=>[...on.map(([a,b])=>[a,b,'']),...dim.map(([a,b])=>[a,b,'d'])];
const STEPS=[
{t:'판매 기록은 이벤트로 쌓인다',te:'Every sale becomes an event',se:'Each sale is written as one event and kept in arrival order. You can use them later or right away.',s:'판매 하나가 이벤트 하나가 되어 도착 순서대로 쌓인다. 나중에 한꺼번에, 또는 곧바로 쓸 수 있다.',
 show:['shop','log'],e:E([['shop','log']]),m:['쇼핑몰 → 판매 기록','팔리는 즉시','하루 약 100만 개','영수증 상자'],
 x:'온라인 쇼핑몰에서 물건이 하나 팔릴 때마다 "언제, 무엇을, 얼마에 팔았다"는 기록이 하나 생깁니다. 이런 기록 하나를 이벤트(event)라고 합니다. 이벤트는 판매 기록 저장소에 도착한 순서대로 차곡차곡 쌓이고, 이 가게는 하루에 약 100만 개가 쌓입니다. 쌓인 기록을 쓰는 방법은 두 가지입니다. 모아 두었다가 한꺼번에 처리하는 배치(batch)와, 오는 즉시 하나씩 처리하는 스트림(stream)입니다.',
 k:'가게 계산대 옆의 영수증 상자와 같습니다. 영수증을 밤에 한꺼번에 정리할 수도 있고, 한 장 나올 때마다 바로 장부에 적을 수도 있습니다.',
 xe:'Every time an online shop sells something, one record is created: "when, what, and for how much". One such record is called an event. Events pile up in the sales log in the order they arrive, about 1 million a day for this shop. There are two ways to use them. Batch collects them and processes them all at once later; stream processes each one the moment it arrives.',
 ke:'It is like the receipt box next to a shop\'s register. You can sort all the receipts at night, or write each one into the ledger as soon as it prints.',
 ps:{shop:'1 sale = 1 event',log:'Kept in arrival order'},
 f:[{n:['shop','Mug · 12,000 won']},['shop','log','Event #1','push'],['shop','log','Event #2','push'],['shop','log','Event #3','push'],{n:['log','#1 #2 #3 …']}]},
{t:'배치: 하루치를 밤에 한꺼번에',te:'Batch: the whole day, all at once',se:'At night, one job reads all of yesterday\'s sales and writes a report by morning.',s:'밤에 작업 하나가 어제 판매 기록을 모두 읽고, 아침까지 보고서를 만든다.',
 show:['shop','log','files','w1','rep'],e:E([['log','files'],['files','w1'],['w1','rep']],[['shop','log']]),m:['일꾼 1대','다음 날 새벽 (약 4시간)','어제치 100만 개','하루 가계부 정리'],
 x:'배치 처리는 정해진 양의 데이터를 모아 두었다가 한 번에 처리하는 방식입니다. 자정이 되면 어제 하루의 이벤트 100만 개를 파일로 묶어 저장합니다. 새벽 1시에 배치 작업이 시작되어, 파일을 처음부터 끝까지 읽으며 상품 분류별 매출을 더합니다. 컴퓨터 한 대로는 약 4시간이 걸려, 새벽 5시에 "어제 매출 보고서"가 완성됩니다. 모든 기록을 다 읽은 뒤에 결과를 내므로, 빠진 것 없이 정확합니다.',
 k:'하루 장사를 마치고 가계부를 한꺼번에 정리하는 것과 같습니다. 결과는 늦게 나오지만, 모든 기록을 다 본 뒤라 숫자가 정확하고 계산 비용도 저렴합니다.',
 xe:'Batch processing collects a set amount of data and processes it in one go. At midnight, yesterday\'s 1 million events are bundled and saved as files. At 1 AM a batch job starts and reads the files from start to end, adding up sales for each product category. One computer needs about 4 hours, so "yesterday\'s sales report" is ready at 5 AM. Because it reads every record before answering, nothing is missed and the result is exact.',
 ke:'It is like doing the day\'s bookkeeping after the shop closes. The answer comes late, but since every record has been seen, the numbers are exact and the computing is cheap.',
 ps:{files:'Yesterday: 1M sales',w1:'Reading… 4 hours',rep:'Ready at 05:00'},
 f:[{n:['log','Midnight: close day']},['log','files','1M events','push'],{n:['files','Saved as files']},{n:['w1','01:00 start job']},['files','w1','Read all'],{n:['w1','Sum by category']},['w1','rep','Report','ack'],{n:['rep','05:00 ready']}]},
{t:'나눠서 읽는다: 맵',te:'Split the work: map',se:'Two workers each take half of the files and turn every row into a short (category, amount) note.',s:'일꾼 두 대가 파일을 절반씩 맡아, 기록마다 (분류, 금액) 메모로 바꾼다.',
 show:['files','w1','w2','rep'],e:E([['files','w1'],['files','w2']]),m:['일꾼 1 · 일꾼 2','동시에, 약 2시간','50만 개씩','시험지 나눠 채점'],
 x:'한 대로 4시간이 걸린다면, 일을 나눠 여러 대에 맡기면 됩니다. 어제 파일을 두 덩어리로 잘라 일꾼 1과 일꾼 2에게 50만 개씩 나눠 줍니다. 두 일꾼은 맡은 기록을 한 줄씩 읽으며 (분류, 금액) 모양의 짧은 메모로 바꿉니다. 예를 들어 "머그컵, 12000원" 기록은 (주방, 12000)이 됩니다. 이렇게 기록마다 따로 바꾸는 단계를 맵(map)이라고 하며, 서로 기다릴 필요가 없어 동시에 진행됩니다.',
 k:'시험지 100장을 선생님 두 분이 50장씩 나눠 채점하는 것과 같습니다. 일꾼을 10대로 늘리면 대략 10배 빨라지므로, 큰 회사는 수천 대에 일을 나눕니다.',
 xe:'If one computer takes 4 hours, split the work across several. Cut yesterday\'s files into two pieces and give 500,000 records each to worker 1 and worker 2. Each worker reads its records line by line and turns them into short (category, amount) notes. For example, the record "mug, 12,000 won" becomes (Kitchen, 12000). This step, which changes each record on its own, is called map, and since no worker waits for another, they run at the same time.',
 ke:'It is like two teachers each grading 50 of 100 exam papers. With 10 workers it gets roughly 10 times faster, which is why big companies split work over thousands of machines.',
 ps:{files:'Split into 2 halves',w1:'Half 1 → notes',w2:'Half 2 → notes'},
 f:[{n:['files','Split into 2']},{p:[['files','w1','Half 1'],['files','w2','Half 2']]},{n:['w1','(Kitchen, 12000)']},{n:['w2','(Books, 15000)']},{n:['w1','(Books, 9000)']},{n:['w2','(Kitchen, 30000)']}]},
{t:'같은 것끼리 모아 더한다',te:'Group, then add up: shuffle & reduce',se:'Notes are sent so each category ends up on one worker (shuffle), then each worker adds them up (reduce).',s:'같은 분류의 메모를 한 일꾼에게 모으고(셔플), 각 일꾼이 더해 합계를 낸다(리듀스).',
 show:['files','w1','w2','rep'],e:E([['w1','w2'],['w1','rep'],['w2','rep']],[['files','w1'],['files','w2']]),m:['일꾼 1 ↔ 일꾼 2 → 보고서','새벽 3시 (2배 빨라짐)','분류별 합계 2개','반별로 모아 평균'],
 x:'맵이 끝나면 두 일꾼 모두 주방 메모와 책 메모를 섞어서 갖고 있습니다. 분류별 합계를 내려면 같은 분류의 메모가 한곳에 모여야 합니다. 그래서 "주방은 일꾼 1, 책은 일꾼 2"로 정하고 메모를 서로 보내 주는데, 이 단계를 셔플(shuffle)이라고 합니다. 이어서 각 일꾼이 모인 메모의 금액을 모두 더하는 리듀스(reduce)를 합니다. 두 합계를 합치면 보고서가 완성되고, 이번에는 새벽 3시에 끝났습니다.',
 k:'채점한 시험지를 반별로 다시 모은 뒤, 반마다 평균을 내는 것과 같습니다. 이 "나누기, 모으기, 더하기" 흐름을 맵리듀스(MapReduce)라고 부르며, 지금도 큰 배치 작업의 기본 모양입니다.',
 xe:'After map, both workers hold a mix of Kitchen notes and Books notes. To total each category, all notes for that category must end up in one place. So they agree "Kitchen goes to worker 1, Books to worker 2" and send notes to each other; this step is called shuffle. Then each worker adds up the amounts in its notes, which is called reduce. Putting the two totals together finishes the report, this time by 3 AM.',
 ke:'It is like gathering graded papers by class, then averaging each class. This "split, group, add up" flow is called MapReduce, and it is still the basic shape of big batch jobs.',
 ps:{w1:'Kitchen = 31M won',w2:'Books = 18M won',rep:'Done at 03:00'},
 f:[{n:['w1','Kitchen + Books']},{p:[['w1','w2','Books notes'],['w2','w1','Kitchen notes']]},{n:['w1','All Kitchen here']},{n:['w2','All Books here']},{n:['w1','Sum = 31M']},{n:['w2','Sum = 18M']},{p:[['w1','rep','Kitchen 31M','ack'],['w2','rep','Books 18M','ack']]},{n:['rep','Done 03:00']}]},
{t:'스트림: 오는 즉시 처리한다',te:'Stream: handle each sale as it arrives',se:'Each sale goes straight to a stream processor, and the dashboard changes within a second.',s:'판매 이벤트가 곧바로 스트림 처리기로 가고, 1초 안에 현황판이 바뀐다.',
 show:['shop','log','strm','dash'],e:E([['shop','log'],['log','strm'],['strm','dash']]),m:['스트림 처리기','1초 안','이벤트 1개씩','계산기에 바로 더하기'],
 x:'사장님이 지금 이 순간의 매출을 보고 싶다면 밤까지 기다릴 수 없습니다. 스트림 처리는 이벤트가 도착하는 즉시 하나씩 처리하는 방식입니다. 머그컵이 팔리면 그 이벤트가 판매 기록을 거쳐 스트림 처리기로 바로 갑니다. 처리기는 "오늘 매출"에 12000원을 더하고, 실시간 현황판(대시보드)에 알립니다. 판매부터 화면이 바뀌기까지 1초도 걸리지 않습니다.',
 k:'가계부를 밤에 정리하는 대신, 물건이 팔릴 때마다 계산기에 바로 더하는 것과 같습니다. 이벤트는 끝없이 이어지므로, 처리기는 멈추지 않고 계속 돌아갑니다.',
 xe:'If the owner wants to see sales right now, waiting until night is not an option. Stream processing handles each event the moment it arrives. When a mug is sold, its event goes through the sales log straight to the stream processor. The processor adds 12,000 won to "today\'s sales" and tells the live dashboard. From sale to screen update takes less than a second.',
 ke:'Instead of doing the books at night, it is like adding each sale to a calculator as it happens. Events never stop coming, so the processor keeps running all the time.',
 ps:{strm:'+12,000 won in 0.5 s',dash:'Today: 2,481 sales'},
 f:[['shop','log','Sale: mug','push'],['log','strm','Event'],{n:['strm','Total + 12,000']},['strm','dash','Update','ack'],{n:['dash','Live now']},['shop','log','Sale: book','push'],['log','strm','Event'],['strm','dash','Update','ack']]},
{t:'1분씩 끊어서 센다: 윈도우',te:'Windows: count per minute',se:'The processor counts sales in 1-minute buckets, closes each bucket, and sends the count.',s:'처리기가 1분짜리 바구니에 판매를 모아 세고, 바구니를 닫으며 숫자를 보낸다.',
 show:['shop','log','strm','dash'],e:E([['log','strm'],['strm','dash']],[['shop','log']]),m:['스트림 처리기','1분마다','1분 동안 42건','모래시계'],
 x:'끝없이 들어오는 이벤트를 세려면 "어디부터 어디까지"를 정해야 합니다. 이 구간을 윈도우(window)라고 하며, 여기서는 1분짜리 윈도우를 씁니다. 처리기는 10시 00분부터 10시 01분 사이에 팔린 이벤트를 한 바구니에 모아 셉니다. 10시 01분이 되면 바구니를 닫고 "42건"을 현황판에 보낸 뒤, 다음 1분의 새 바구니를 엽니다. 현황판은 이 숫자들로 분당 판매 그래프를 그립니다.',
 k:'1분마다 모래시계를 뒤집으며 그동안 들어온 손님 수를 세는 것과 같습니다. 1분씩 겹치지 않게 자르는 방법 말고도, "최근 5분"을 1분마다 다시 세는 겹치는 윈도우도 있습니다.',
 xe:'To count an endless flow of events, you must decide "from when to when". That span is called a window; here we use 1-minute windows. The processor collects sales between 10:00 and 10:01 into one bucket and counts them. At 10:01 it closes the bucket, sends "42 sales" to the dashboard, and opens a new bucket for the next minute. The dashboard uses these numbers to draw a sales-per-minute chart.',
 ke:'It is like flipping an hourglass every minute and counting the customers who came in. Besides cutting time into separate 1-minute blocks, there are overlapping windows, such as recounting "the last 5 minutes" every minute.',
 ps:{strm:'10:00–10:01 closed',dash:'10:00 → 42 sales'},
 f:[['log','strm','10:00:12'],['log','strm','10:00:37'],['log','strm','10:00:58'],{n:['strm','Bucket 10:00 · 42']},{n:['strm','10:01 → close']},['strm','dash','10:00 = 42 sales','ack'],{n:['strm','Open 10:01 bucket']}]},
{t:'늦게 온 이벤트, 그리고 둘 다 쓰기',te:'Late events, and using both',se:'A sale from a phone in the subway arrives late. The live view misses it; the nightly batch counts it.',s:'지하철에서 끊긴 휴대폰의 판매가 늦게 도착한다. 현황판은 놓치고, 밤의 배치가 정확히 센다.',
 show:['shop','log','files','w1','rep','strm','dash'],e:E([['shop','log'],['log','strm'],['strm','dash'],['log','files'],['files','w1'],['w1','rep']]),m:['스트림 + 배치','지금은 대략, 내일은 정확','42건 → 43건','개표 방송과 최종 결과'],
 x:'지하철에 있던 손님의 휴대폰이 잠시 끊겨, 10시 00분 50초의 판매가 10시 03분에야 도착했습니다. 10시 00분 바구니는 이미 닫혔으므로, 현황판의 숫자는 42건으로 남습니다. 바구니를 닫기 전에 몇 분 더 기다릴 수도 있지만, 너무 오래 기다리면 실시간의 장점이 사라집니다. 밤의 배치 작업은 하루치를 다 모은 뒤 계산하므로, 늦은 이벤트까지 넣어 정확한 43건을 만듭니다. 그래서 많은 회사가 빠른 화면은 스트림으로, 정확한 장부는 배치로 둘 다 씁니다.',
 k:'선거 개표 방송은 실시간으로 득표율을 보여 주지만, 최종 결과는 모든 표를 다 센 뒤에 발표합니다. 빠른 답이 필요하면 스트림, 정확하고 저렴한 계산이 필요하면 배치를 고릅니다.',
 xe:'A customer\'s phone lost signal in the subway, so a sale made at 10:00:50 only arrived at 10:03. The 10:00 bucket is already closed, so the dashboard still shows 42. You could wait a few more minutes before closing each bucket, but wait too long and you lose the point of real time. The nightly batch job runs after the whole day is collected, so it includes late events and gets the exact count of 43. That is why many companies use both: stream for a fast screen, batch for exact books.',
 ke:'Election night TV shows live vote shares, but the final result is announced only after every vote is counted. Pick stream when you need a fast answer, and batch when you need an exact, cheap calculation.',
 ps:{log:'Sale arrived 2 min late',dash:'10:00 → 42 (1 missing)',rep:'Nightly: 43 · exact'},
 f:[{n:['shop','Offline in subway']},['shop','log','Sale 10:00:50','push'],{n:['log','Arrived 10:03']},['log','strm','Late event'],{n:['strm','10:00 already closed']},{n:['dash','10:00 stays 42']},['log','files','All of today'],['files','w1','Nightly job'],['w1','rep','10:00 = 43','ack'],{n:['rep','Exact']}]}];
""" + SPACE + r"""
const MLAB=['지금 일하는 곳','결과가 나오는 때','처리하는 양','비유'];
"""

out.update({
    "redundancy": lesson(TPL, title="이중화와 장애 조치", h1="서버가 고장 나도 가게는 열려 있다",
                         lead="온라인 쇼핑몰 하나로 단일 장애점, 액티브-액티브와 액티브-패시브, 헬스 체크, 자동 장애 조치, 가용 영역과 리전, RTO·RPO와 훈련을 7단계로 따라가 보세요.",
                         aria="이중화와 장애 조치 구성도", note="시간과 숫자는 설명을 위한 예시입니다.",
                         rtitle="Redundancy &amp; Failover", data=REDUNDANCY),
    "sagas": lesson(TPL, title="사가와 분산 트랜잭션", h1="여러 서비스에 걸친 예약은 어떻게 지킬까",
                    lead="항공권, 호텔, 결제를 한 번에 예약하는 여행으로 사가, 보상 작업, 오케스트레이션과 코레오그래피, 멱등성, 아웃박스 패턴을 7단계로 따라가 보세요.",
                    aria="사가 구성도", note="금액과 번호는 설명을 위한 예시입니다.",
                    rtitle="Sagas &amp; Distributed Transactions", data=SAGAS),
    "batch": lesson(TPL, title="배치와 스트림 처리", h1="모아서 한꺼번에, 아니면 오는 즉시",
                    lead="쇼핑몰의 판매 기록으로 밤의 매출 보고서(배치)와 실시간 현황판(스트림)을 만들어 봅니다. 맵·셔플·리듀스, 윈도우, 늦게 온 이벤트를 7단계로 따라가 보세요.",
                    aria="배치와 스트림 처리 구성도", note="시간과 숫자는 설명을 위한 예시입니다.",
                    rtitle="Batch &amp; Stream Processing", data=BATCH),
})
