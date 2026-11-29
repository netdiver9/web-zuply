# Foundations lessons: napkin math, storage engines, files & media.
# Executed by build_one.py / build_lessons.py.

# ---- custom isometric icons, shared by the lessons below ----
FOUND_ICONS = r"""
const FX_RAW=(n,s)=>{let g='',top;const f1=v=>(+v).toFixed(1),OL='var(--ol)',PAL=p=>[`url(#t-${p})`,`var(--${p}3)`,`var(--${p}4)`],Pt=(u,v,z=0)=>[u-v,(u+v)*ISO-z],
 TX=(x,y,sz,c,t,a='middle')=>`<text x="${f1(x)}" y="${f1(y)}" style="font:700 ${f1(sz)}px 'Space Grotesk',sans-serif;fill:${c};text-anchor:${a};dominant-baseline:central">${t}</text>`,
 AT=(u,v,inner)=>{const [x,y]=Pt(u,v);return `<g transform="translate(${f1(x)} ${f1(y)})">${inner}</g>`},
 PAPER=['#fffdf6','#e9e4d6','#d3cbb6'];
 // three people on a small platform, with a count badge
 if(n.t==='crowd'){const U=s*.28,V=s*.21,Z=s*.06;
  const man=(u,v,c,k)=>{const [x,y]=Pt(u,v,Z),w=s*.075*k,h=s*.26*k,r=s*.064*k;
   return `<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="${f1(w*1.4)}" ry="${f1(w*.6)}" fill="#000" opacity=".14"/>`+
    `<path class="ol" d="M${f1(x-w)} ${f1(y)}V${f1(y-h+w)}A${f1(w)} ${f1(w)} 0 0 1 ${f1(x+w)} ${f1(y-h+w)}V${f1(y)}Z" fill="${c}"/>`+
    `<path d="M${f1(x+w*.35)} ${f1(y-h+w*.6)}V${f1(y-s*.02)}" stroke="#fff" stroke-opacity=".35" stroke-width="${f1(w*.4)}" stroke-linecap="round"/>`+
    `<circle class="ol" cx="${f1(x)}" cy="${f1(y-h-r*.85)}" r="${f1(r)}" fill="#f2c29b"/><path d="M${f1(x-r)} ${f1(y-h-r*.85)}A${f1(r)} ${f1(r)} 0 0 1 ${f1(x+r)} ${f1(y-h-r*.85)}Q${f1(x)} ${f1(y-h-r*1.25)} ${f1(x-r)} ${f1(y-h-r*.85)}Z" fill="#3a2a1f"/>`};
  const bx=s*.34,by=-s*.78,bw=s*.36,bh=s*.17;
  g=csh(U,V)+box(U,V,Z,0,PAL('g'))+man(-s*.17,-s*.13,'#7c5cff',1.25)+man(s*.15,-s*.11,'#f5a300',1.25)+man(-s*.02,s*.1,'#3c82e0',1.42)+
   `<path class="ol" d="M${f1(bx-bw/2)} ${f1(by-bh/2)}h${f1(bw)}v${f1(bh)}H${f1(bx-bw*.1)}l${f1(-s*.06)} ${f1(s*.06)}v${f1(-s*.06)}H${f1(bx-bw/2)}Z" fill="#2ee58a"/>`+TX(bx,by,s*.11,'#0b2a1a',n.chip||'1M');
  top=by-bh/2-2;return {g,top}}
 // a napkin with scribbles, and a calculator standing on it
 if(n.t==='calc'){const NU=s*.32,NV=s*.25,U=s*.17,V=s*.07,Z=s*.5,W=2*U;let k='';const cw=W*.8/4,ch=Z*.5/4;
  for(let j=0;j<4;j++)for(let i=0;i<4;i++){const c=i===3?(j===3?'#2ee58a':'#f5a300'):'#5b6670';k+=`<rect x="${f1(W*.1+i*cw+cw*.12)}" y="${f1(Z*.42+j*ch+ch*.14)}" width="${f1(cw*.76)}" height="${f1(ch*.72)}" rx="1.5" fill="${c}"/>`}
  const lf=`<rect x="${f1(W*.08)}" y="${f1(Z*.07)}" width="${f1(W*.84)}" height="${f1(Z*.27)}" rx="2" fill="#cfe8c8" stroke="#15191c" stroke-width="1.2"/>`+TX(W*.86,Z*.205,s*.07,'#1b2a22',n.chip||'86400','end')+k;
  const sc=`<path d="M${f1(-NU*.7)} ${f1(NV*.35)}q${f1(NU*.12)} ${f1(-NV*.18)} ${f1(NU*.24)} 0t${f1(NU*.24)} 0t${f1(NU*.24)} 0" fill="none" stroke="#3c82e0" stroke-width="1.6" stroke-linecap="round"/>`+
   `<path d="M${f1(-NU*.7)} ${f1(NV*.68)}q${f1(NU*.1)} ${f1(-NV*.16)} ${f1(NU*.2)} 0t${f1(NU*.2)} 0" fill="none" stroke="#3c82e0" stroke-width="1.6" stroke-linecap="round"/>`+
   `<path d="M${f1(NU*.25)} ${f1(NV*.48)}l${f1(NU*.16)} ${f1(NV*.22)}M${f1(NU*.41)} ${f1(NV*.48)}l${f1(-NU*.16)} ${f1(NV*.22)}" stroke="#e5484d" stroke-width="1.6" stroke-linecap="round"/>`;
  g=csh(NU,NV)+box(NU,NV,s*.014,0,PAPER,{top:sc})+AT(-s*.06,-s*.16,box(U*1.1,V*1.9,s*.03,s*.014,DARK)+box(U,V,Z,s*.044,DARK,{lf,rf:`<path d="M${f1(V*.5)} ${f1(Z*.2)}V${f1(Z*.8)}" stroke="#15191c" stroke-width="1.4" stroke-linecap="round"/>`}));
  top=Pt(-s*.06,-s*.16)[1]-(U+V)*ISO-Z-s*.05;return {g,top}}
 // a monitor showing requests by hour, with a dashed average and a red peak
 if(n.t==='chart'){const U=s*.34,V=s*.06,Z=s*.46,z0=s*.05,W=2*U,x0=W*.1,x1=W*.9,yb=Z*.8,hh=Z*.62;let d=`M${f1(x0)} ${f1(yb)}`,pk=[0,1e9];
  for(let i=0;i<=40;i++){const t=i/40,y=.1+.22*Math.exp(-(((t-.45)/.16)**2))+.66*Math.exp(-(((t-.87)/.07)**2)),X=x0+(x1-x0)*t,Y=yb-hh*y;d+=`L${f1(X)} ${f1(Y)}`;if(Y<pk[1])pk=[X,Y]}
  d+=`L${f1(x1)} ${f1(yb)}Z`;const av=yb-hh*.27;
  const lf=`<rect x="${f1(W*.04)}" y="${f1(Z*.06)}" width="${f1(W*.92)}" height="${f1(Z*.88)}" rx="3" fill="#0b1117"/><path d="${d}" fill="#5ec393" opacity=".92" stroke="#b8f5d6" stroke-width="1.4"/>`+
   `<path d="M${f1(x0)} ${f1(av)}H${f1(x1)}" stroke="#9fc4f5" stroke-width="1.5" stroke-dasharray="4 3"/><path d="M${f1(x0)} ${f1(yb)}H${f1(x1)}" stroke="#55616b" stroke-width="1.2"/>`+
   `<path d="M${f1(pk[0])} ${f1(pk[1])}V${f1(yb)}" stroke="#e5484d" stroke-width="1" stroke-dasharray="2 2"/><circle cx="${f1(pk[0])}" cy="${f1(pk[1])}" r="${f1(s*.03)}" fill="#e5484d" stroke="#fff" stroke-width="1"/>`+
   [.1,.5,.9].map(x=>`<path d="M${f1(x0+(x1-x0)*x)} ${f1(yb)}v${f1(Z*.05)}" stroke="#55616b" stroke-width="1"/>`).join('');
  g=csh(U,V*2.4)+box(U*.9,V*2.6,z0,0,DARK)+box(U,V,Z,z0,DARK,{lf,rf:LED(V,Z*.14,s*.016,'#2ee58a')});top=-(U+V)*ISO-Z-z0;return {g,top}}
 // stopwatch on a small stand
 if(n.t==='watch'){const r=s*.27,cy=-s*.07-r,th=s*.05,rf=r*.8;let tk='';
  for(let i=0;i<12;i++){const a=i*Math.PI/6,r1=rf*(i%3?.84:.72);tk+=`M${f1(Math.cos(a)*r1)} ${f1(cy+Math.sin(a)*r1)}L${f1(Math.cos(a)*rf*.94)} ${f1(cy+Math.sin(a)*rf*.94)}`}
  const a1=-Math.PI/2,a2=Math.PI/6,w0=[0,cy-rf*.9],w1=[Math.cos(a2)*rf*.9,cy+Math.sin(a2)*rf*.9];
  g=csh(s*.16,s*.12)+box(s*.16,s*.1,s*.06,0,DARK)+
   `<rect class="ol" x="${f1(-s*.035)}" y="${f1(cy-r-s*.08)}" width="${f1(s*.07)}" height="${f1(s*.09)}" rx="2" fill="#aab4bc"/><rect class="ol" x="${f1(-s*.07)}" y="${f1(cy-r-s*.12)}" width="${f1(s*.14)}" height="${f1(s*.05)}" rx="2" fill="#e5484d"/>`+
   `<g transform="rotate(45 0 ${f1(cy)})"><rect class="ol" x="${f1(-s*.025)}" y="${f1(cy-r-s*.06)}" width="${f1(s*.05)}" height="${f1(s*.08)}" rx="2" fill="#aab4bc"/></g>`+
   `<circle class="ol" cx="${f1(th)}" cy="${f1(cy+th*.4)}" r="${f1(r)}" fill="#7d8891"/><circle class="ol" cx="0" cy="${f1(cy)}" r="${f1(r)}" fill="#c9d1d7"/>`+
   `<circle cx="0" cy="${f1(cy)}" r="${f1(rf)}" fill="#fffdf6" stroke="#15191c" stroke-width="1.2"/>`+
   `<path d="M0 ${f1(cy)}L${f1(w0[0])} ${f1(w0[1])}A${f1(rf*.9)} ${f1(rf*.9)} 0 0 1 ${f1(w1[0])} ${f1(w1[1])}Z" fill="#2ee58a" opacity=".35"/>`+
   `<path d="${tk}" stroke="#3f5148" stroke-width="1.3"/><path d="M0 ${f1(cy)}L${f1(w1[0]*.95)} ${f1(cy+(w1[1]-cy)*.95)}" stroke="#e5484d" stroke-width="2.2" stroke-linecap="round"/>`+
   `<circle cx="0" cy="${f1(cy)}" r="${f1(s*.025)}" fill="#1b2a22"/>`;
  top=cy-r-s*.13;return {g,top}}
 // a disk drive whose top shows a grid of fixed-size pages
 if(n.t==='pgs'){const U=s*.34,V=s*.26,Z=s*.16,cols=4,rows=3,hl=n.hl===undefined?6:n.hl;const x0=-U*.9,y0=-V*.88,cw=U*1.8/cols,ch=V*1.76/rows;
  let tp=`<rect x="${f1(x0-1)}" y="${f1(y0-1)}" width="${f1(U*1.8+2)}" height="${f1(V*1.76+2)}" rx="2.5" fill="#2a3138"/>`;
  for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const k=j*cols+i,x=x0+i*cw+1.6,y=y0+j*ch+1.6,w=cw-3.2,h=ch-3.2;
   tp+=`<rect x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" rx="1.5" fill="${k===hl?'#2ee58a':'#e9eef2'}"/><path d="M${f1(x+w*.18)} ${f1(y+h*.35)}h${f1(w*.64)}M${f1(x+w*.18)} ${f1(y+h*.65)}h${f1(w*.44)}" stroke="${k===hl?'#0b5a33':'#aab4bc'}" stroke-width="1.2" stroke-linecap="round"/>`}
  let lf='';for(let i=0;i<5;i++)lf+=`<path d="M${f1(U*.2+i*U*.12)} ${f1(Z*.3)}v${f1(Z*.4)}" stroke="#15191c" stroke-width="1.6" stroke-linecap="round" opacity=".55"/>`;
  lf+=TX(U*1.45,Z*.5,s*.075,'#2a3138','DISK');
  g=csh(U,V)+box(U,V,Z,0,METAL,{top:tp,lf,rf:LED(V*.4,Z*.5,s*.02,'#2ee58a')+LED(V*.8,Z*.5,s*.02,'#f5a300')});top=-(U+V)*ISO-Z;return {g,top}}
 // a B-tree: root, branches and leaf pages standing in one vertical plane
 if(n.t==='btree'){const B=s*.04,u=s*.055,v=s*.045,z=s*.05;
  const node=(uu,zz,p,led)=>{const [x,y]=Pt(uu,0,zz);return {x,y,svg:`<g transform="translate(${f1(x)} ${f1(y)})">${box(u,v,z,0,PAL(p),{lf:`<path d="M${f1(u*.4)} ${f1(z*.5)}h${f1(u*1.2)}" stroke="var(--ol)" stroke-width="1.2" stroke-linecap="round" opacity=".5"/>`})}${led?LED(0,f1(-z-(u+v)*ISO),s*.022,'#2ee58a'):''}</g>`}};
  const hl=n.hl===undefined?1:n.hl;
  const R=node(0,s*.62,'a'),Br=[node(-s*.13,s*.34,'v'),node(s*.13,s*.34,'v')],Lf=[-s*.195,-s*.065,s*.065,s*.195].map((uu,i)=>node(uu,B,'g',i===hl));
  const ln=(a,b)=>`<path d="M${f1(a.x)} ${f1(a.y)}L${f1(b.x)} ${f1(b.y-z-(u+v)*ISO*.5)}" stroke="var(--ol)" stroke-width="1.6"/>`;
  g=csh(s*.25,s*.18)+box(s*.25,s*.18,B,0,PAL('b'))+Br.map(b=>ln(R,b)).join('')+ln(Br[0],Lf[0])+ln(Br[0],Lf[1])+ln(Br[1],Lf[2])+ln(Br[1],Lf[3])+
   Lf.map(l=>l.svg).join('')+Br.map(b=>b.svg).join('')+R.svg;top=R.y-z-(u+v)*ISO-s*.02;return {g,top}}
 // an LSM tree: levels of sorted files, small and new on top, big and old below
 if(n.t==='lsm'){const B=s*.05,Zl=s*.08,gp=s*.012;let o=csh(s*.32,s*.22)+box(s*.33,s*.2,B,0,DARK);
  const lv=[[[0],s*.29,s*.14,'b','L2'],[[-s*.145,s*.145],s*.13,s*.12,'v','L1'],[[-s*.18,0,s*.18],s*.075,s*.1,'a','L0']];
  lv.forEach(([us,hw,V,p,lab],li)=>{const z0=B+li*(Zl+gp);us.forEach((uu,i)=>{let st='';for(let k=1;k<5;k++){const x=-hw+2*hw*k/5;st+=`<path d="M${f1(x)} ${f1(-V*.75)}V${f1(V*.75)}" stroke="#000" stroke-opacity=".2" stroke-width="1.2"/>`}
   o+=AT(uu,0,box(hw,V,Zl,z0,PAL(p),{top:st,rf:i===us.length-1?TX(V,Zl*.5,s*.062,'#1b2a22',lab):''}))})});
  g=o;top=-(B+3*Zl+2*gp)-(s*.085+s*.11)*ISO-s*.2*ISO;return {g,top}}
 // a clipboard log: entries only ever added at the bottom
 if(n.t==='logb'){const U=s*.22,V=s*.05,Z=s*.58,z0=s*.04,W=2*U,N=6;let r='';
  for(let i=0;i<N;i++){const y=Z*(.24+i*.115),last=i===N-1;r+=`<rect x="${f1(W*.14)}" y="${f1(y-Z*.035)}" width="${f1(W*.1)}" height="${f1(Z*.07)}" rx="1" fill="${last?'#f5a300':'#2ee58a'}"/><path d="M${f1(W*.3)} ${f1(y)}h${f1(W*(last?.5:.3+(i%3)*.1))}" stroke="${last?'#c27a00':'#9ea9b2'}" stroke-width="${f1(s*.022)}" stroke-linecap="round"/>`}
  const lf=`<rect x="${f1(W*.07)}" y="${f1(Z*.08)}" width="${f1(W*.86)}" height="${f1(Z*.88)}" rx="2" fill="#fffdf6" stroke="#15191c" stroke-width="1"/>`+r+
   `<rect x="${f1(W*.3)}" y="${f1(Z*.01)}" width="${f1(W*.4)}" height="${f1(Z*.1)}" rx="2" fill="#aab4bc" stroke="#15191c" stroke-width="1.2"/>`;
  g=csh(U,V*2.4)+box(U*.9,V*2.8,z0,0,DARK)+box(U,V,Z,z0,['#c99560','#a8743f','#86592f'],{lf});top=-(U+V)*ISO-Z-z0;return {g,top}}
 // an object-storage bucket full of files
 if(n.t==='bucket'){const r1=s*.36,r0=s*.27,h=s*.44,ry1=r1*ISO,ry0=r0*ISO,H=-h;
  const file=(x,hh,c,ic)=>{const w=s*.17,yb=H+ry1*.5,f=w*.3;return `<path class="ol" d="M${f1(x-w/2)} ${f1(yb)}V${f1(yb-hh)}H${f1(x+w/2-f)}L${f1(x+w/2)} ${f1(yb-hh+f)}V${f1(yb)}Z" fill="#fffdf6"/>`+
   `<path d="M${f1(x+w/2-f)} ${f1(yb-hh)}V${f1(yb-hh+f)}H${f1(x+w/2)}" fill="#d9dfe4" stroke="var(--ol)" stroke-width="1"/>`+
   `<rect x="${f1(x-w*.32)}" y="${f1(yb-hh+f*1.3)}" width="${f1(w*.64)}" height="${f1(w*.5)}" rx="1.5" fill="${c}"/>`+ic(x,yb-hh+f*1.3+w*.25,w)};
  const play=(x,y,w)=>`<path d="M${f1(x-w*.08)} ${f1(y-w*.12)}l${f1(w*.2)} ${f1(w*.12)}l${f1(-w*.2)} ${f1(w*.12)}Z" fill="#fff"/>`,
   mtn=(x,y,w)=>`<path d="M${f1(x-w*.28)} ${f1(y+w*.2)}l${f1(w*.2)} ${f1(-w*.26)}l${f1(w*.14)} ${f1(w*.14)}l${f1(w*.08)} ${f1(-w*.08)}l${f1(w*.14)} ${f1(w*.2)}Z" fill="#fff"/>`,
   doc=(x,y,w)=>`<path d="M${f1(x-w*.2)} ${f1(y-w*.08)}h${f1(w*.4)}M${f1(x-w*.2)} ${f1(y+w*.08)}h${f1(w*.26)}" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/>`;
  g=`<ellipse class="sh" cx="0" cy="${f1(ry0*.4)}" rx="${f1(r0*1.2)}" ry="${f1(ry0*.95)}"/>`+
   `<path d="M${f1(-r1*.97)} ${f1(H)}C${f1(-r1*.9)} ${f1(H-s*.46)} ${f1(r1*.9)} ${f1(H-s*.46)} ${f1(r1*.97)} ${f1(H)}" fill="none" stroke="#3a4148" stroke-width="2.4"/>`+
   `<ellipse class="ol" cx="0" cy="${f1(H)}" rx="${f1(r1)}" ry="${f1(ry1)}" fill="var(--a2)"/><ellipse cx="0" cy="${f1(H+ry1*.06)}" rx="${f1(r1*.86)}" ry="${f1(ry1*.8)}" fill="var(--a4)"/>`+
   file(-r1*.42,s*.24,'#2ebd6b',mtn)+file(r1*.42,s*.22,'#3c82e0',doc)+file(0,s*.32,'#e5484d',play)+
   `<path class="ol" d="M${f1(-r1)} ${f1(H)}L${f1(-r0)} 0A${f1(r0)} ${f1(ry0)} 0 0 0 ${f1(r0)} 0L${f1(r1)} ${f1(H)}A${f1(r1)} ${f1(ry1)} 0 0 1 ${f1(-r1)} ${f1(H)}Z" fill="url(#s-a)"/>`+
   [.3,.68].map(k=>{const rk=r0+(r1-r0)*k,yk=-h*k;return `<path d="M${f1(-rk)} ${f1(yk)}A${f1(rk)} ${f1(rk*ISO)} 0 0 0 ${f1(rk)} ${f1(yk)}" fill="none" stroke="var(--ol)" stroke-width="1.6" opacity=".55"/>`}).join('')+
   LED(r0*.6,-h*.15+ry0*.7,s*.022,'#2ee58a');
  top=H-s*.4;return {g,top}}
 // a conveyor of job parcels
 if(n.t==='queue'){const U=s*.44,V=s*.15,Z=s*.08,W=2*U;let rl='',ch='';
  for(let i=0;i<8;i++){const x=-U*.88+i*U*.25;rl+=`<path d="M${f1(x)} ${f1(-V*.85)}V${f1(V*.85)}" stroke="#15191c" stroke-width="1.4" opacity=".55"/>`}
  for(let i=0;i<4;i++){const x=W*(.22+i*.17);ch+=`<path d="M${f1(x)} ${f1(Z*.22)}l${f1(W*.05)} ${f1(Z*.28)}l${f1(-W*.05)} ${f1(Z*.28)}" fill="none" stroke="#2ee58a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>`}
  const pc=(uu,p)=>AT(uu,0,box(s*.085,s*.095,s*.1,Z,PAL(p),{top:`<path d="M0 ${f1(-s*.095)}V${f1(s*.095)}" stroke="#c27a00" stroke-width="${f1(s*.035)}" opacity=".7"/>`,lf:`<rect x="${f1(s*.04)}" y="${f1(s*.03)}" width="${f1(s*.07)}" height="${f1(s*.04)}" rx="1" fill="#fffdf6" stroke="#15191c" stroke-width=".8"/>`}));
  g=csh(U,V)+box(U,V,Z,0,DARK,{top:`<rect x="${f1(-U*.95)}" y="${f1(-V*.9)}" width="${f1(U*1.9)}" height="${f1(V*1.8)}" rx="2" fill="#2a3138"/>`+rl,lf:ch})+pc(-s*.27,'a')+pc(-s*.04,'a')+pc(s*.19,'a');
  top=Pt(-s*.27,0)[1]-Z-s*.1-(s*.18)*ISO-s*.02;return {g,top}}
 // a worker machine with a big gear and a film strip
 if(n.t==='wkr'){const U=s*.24,V=s*.2,Z=s*.56,W=2*U,cx=U,cy=Z*.48,rg=Z*.27,N=8;let gp='';
  for(let i=0;i<N*4;i++){const a=(i/(N*4))*2*Math.PI,rr=(i%4<2)?rg:rg*.76;gp+=(i?'L':'M')+f1(cx+Math.cos(a)*rr)+' '+f1(cy+Math.sin(a)*rr)}gp+='Z';
  const lf=`<path d="${gp}" fill="#f5a300" stroke="#15191c" stroke-width="1.3" stroke-linejoin="round"/><circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(rg*.34)}" fill="#30363c" stroke="#15191c" stroke-width="1.2"/>`+
   `<rect x="${f1(W*.12)}" y="${f1(Z*.84)}" width="${f1(W*.76)}" height="${f1(Z*.06)}" rx="1" fill="#2a3138"/>`;
  let film=`<rect x="${f1(-U*.8)}" y="${f1(-V*.55)}" width="${f1(U*1.6)}" height="${f1(V*1.1)}" rx="1.5" fill="#15191c"/>`;
  for(let i=0;i<5;i++){const x=-U*.72+i*U*.32;film+=`<rect x="${f1(x)}" y="${f1(-V*.47)}" width="${f1(U*.12)}" height="${f1(V*.16)}" fill="#fff"/><rect x="${f1(x)}" y="${f1(V*.31)}" width="${f1(U*.12)}" height="${f1(V*.16)}" fill="#fff"/>`}
  for(let i=0;i<3;i++)film+=`<rect x="${f1(-U*.66+i*U*.46)}" y="${f1(-V*.24)}" width="${f1(U*.38)}" height="${f1(V*.48)}" fill="${['#9fc4f5','#5ec393','#ffc976'][i]}"/>`;
  const rf=LED(V*.4,Z*.15,s*.02,'#2ee58a')+LED(V*.75,Z*.15,s*.02,'#f5a300')+[.4,.55,.7].map(y=>`<path d="M${f1(V*.3)} ${f1(Z*y)}h${f1(V*1.3)}" stroke="var(--m4)" stroke-width="1.6" stroke-linecap="round"/>`).join('');
  g=csh(U,V)+box(U,V,Z,0,PAL('m'),{lf,rf,top:film});top=-(U+V)*ISO-Z;return {g,top}}
 // a globe on a stand with edge servers dotted around it
 if(n.t==='cdn'){const r=s*.3,z0=s*.06,cy=-z0-s*.09-r;
  g=csh(s*.16,s*.16)+box(s*.16,s*.16,z0,0,DARK)+box(s*.025,s*.025,s*.1,z0,METAL)+
   `<circle class="ol" cx="0" cy="${f1(cy)}" r="${f1(r)}" fill="#5fa8ee"/>`+
   `<path d="M${f1(-r*.62)} ${f1(cy-r*.5)}q${f1(r*.25)} ${f1(-r*.2)} ${f1(r*.5)} ${f1(-r*.05)}q${f1(r*.1)} ${f1(r*.3)} ${f1(-r*.1)} ${f1(r*.5)}q${f1(-r*.3)} ${f1(r*.1)} ${f1(-r*.42)} ${f1(-r*.12)}Z" fill="#5ec393"/>`+
   `<path d="M${f1(r*.1)} ${f1(cy+r*.05)}q${f1(r*.3)} ${f1(-r*.15)} ${f1(r*.55)} ${f1(r*.05)}q${f1(-r*.05)} ${f1(r*.4)} ${f1(-r*.3)} ${f1(r*.55)}q${f1(-r*.2)} ${f1(-r*.3)} ${f1(-r*.25)} ${f1(-r*.6)}Z" fill="#5ec393"/>`+
   `<ellipse cx="0" cy="${f1(cy)}" rx="${f1(r*.45)}" ry="${f1(r)}" fill="none" stroke="#e8f3ff" stroke-width="1.1" opacity=".75"/><ellipse cx="0" cy="${f1(cy)}" rx="${f1(r)}" ry="${f1(r*.3)}" fill="none" stroke="#e8f3ff" stroke-width="1.1" opacity=".75"/>`+
   `<path d="M0 ${f1(cy-r)}V${f1(cy+r)}" stroke="#e8f3ff" stroke-width="1.1" opacity=".75"/>`+
   `<ellipse cx="${f1(-r*.35)}" cy="${f1(cy-r*.45)}" rx="${f1(r*.25)}" ry="${f1(r*.14)}" fill="#fff" opacity=".35" transform="rotate(-30 ${f1(-r*.35)} ${f1(cy-r*.45)})"/>`+
   `<g transform="rotate(-14 0 ${f1(cy)})"><ellipse cx="0" cy="${f1(cy)}" rx="${f1(r*1.32)}" ry="${f1(r*.36)}" fill="none" stroke="var(--ol)" stroke-width="3.6"/><ellipse cx="0" cy="${f1(cy)}" rx="${f1(r*1.32)}" ry="${f1(r*.36)}" fill="none" stroke="#f5a300" stroke-width="1.8"/></g>`+
   [[-r*1.25,cy+r*.22],[r*.95,cy-r*.42],[r*.2,cy+r*.36]].map(([x,y])=>`<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(s*.042)}" fill="#fff" stroke="var(--ol)" stroke-width="1.2"/>`+LED(x,y,s*.022,'#2ee58a')).join('');
  top=cy-r-s*.04;return {g,top}}
 // archive storage: a cold, drawer-style cabinet with a snowflake on the lid
 if(n.t==='cold'){const U=s*.3,V=s*.22,Z=s*.42,W=2*U;let sn='';const R=Math.min(U,V)*.62;
  for(let i=0;i<3;i++){const a=i*Math.PI/3,c=Math.cos(a),q=Math.sin(a);sn+=`M${f1(-c*R)} ${f1(-q*R)}L${f1(c*R)} ${f1(q*R)}`;
   for(const sg of [1,-1]){const ex=sg*c*R*.62,ey=sg*q*R*.62,b=R*.26;for(const d of [1,-1]){const a2=a+d*Math.PI/4;sn+=`M${f1(ex)} ${f1(ey)}l${f1(sg*Math.cos(a2)*b)} ${f1(sg*Math.sin(a2)*b)}`}}}
  const dr=y=>`<rect x="${f1(W*.08)}" y="${f1(Z*y)}" width="${f1(W*.84)}" height="${f1(Z*.38)}" rx="2" fill="var(--b2)" stroke="var(--ol)" stroke-width="1.2"/>`+
   `<rect x="${f1(W*.38)}" y="${f1(Z*(y+.22))}" width="${f1(W*.24)}" height="${f1(Z*.07)}" rx="2" fill="#30363c"/><rect x="${f1(W*.36)}" y="${f1(Z*(y+.06))}" width="${f1(W*.28)}" height="${f1(Z*.1)}" rx="1" fill="#fffdf6" stroke="#15191c" stroke-width=".8"/>`;
  g=csh(U,V)+box(U,V,Z,0,PAL('b'),{top:`<path d="${sn}" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/><path d="${sn}" stroke="#3c82e0" stroke-width="1" stroke-linecap="round"/>`,lf:dr(.07)+dr(.53),rf:LED(V*.5,Z*.16,s*.02,'#3c82e0')});
  top=-(U+V)*ISO-Z;return {g,top}}
 return null};
const FX_K={crowd:1.25,calc:1.2,chart:1.3,watch:1.15,btree:1.45,lsm:1.2,bucket:1.2,pgs:1.1};
const DEV_EXTRA=(n,s)=>{const o=FX_RAW(n,s);if(!o)return null;const k=FX_K[n.t];return k?{g:`<g transform="scale(${k})">${o.g}</g>`,top:o.top*k}:o};
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
"""

NAPKIN = r"""
const SCALE=.82;
const NODES={users:{t:'crowd',d:'하루에 앱을 여는 사람들입니다. 모든 계산은 이 숫자에서 시작합니다.',de:'The people who open the app each day. Every estimate starts from this number.',chip:'1M',l:'하루 사용자',e:'Daily users',tile:'g'},net:{t:'rt',d:'사진과 요청이 오가는 길입니다. 1초에 얼마나 보낼 수 있는지가 대역폭입니다.',de:'The road photos and requests travel on. How much it carries per second is bandwidth.',p:'b',l:'네트워크',e:'Network',tile:'b'},srv:{t:'srv',d:'요청을 받아 처리하는 컴퓨터입니다. 피크를 견딜 만큼 대수를 정합니다.',de:'The computers that handle requests. We pick how many so they survive the peak.',chip:'APP',l:'앱 서버',e:'App servers',tile:'m'},disk:{t:'db',d:'올라온 사진이 쌓이는 곳입니다. 하루, 1년 단위로 크기를 어림합니다.',de:'Where uploaded photos pile up. We estimate its size per day and per year.',l:'사진 저장소',e:'Photo storage',tile:'b'},
 chart:{t:'chart',d:'시간대별 요청 수 그래프입니다. 가장 높은 곳이 피크입니다.',de:'A graph of requests by hour. The highest point is the peak.',l:'시간대별 요청',e:'Requests by hour',tile:'w'},calc:{t:'calc',d:'큰 숫자를 0의 개수로 어림하는 곳입니다.',de:'Where we estimate big numbers by counting zeros.',chip:'86400',l:'어림 계산',e:'Napkin math',tile:'a'},watch:{t:'watch',d:'요청 하나가 답을 받기까지 걸리는 시간을 잽니다.',de:'Measures how long one request waits for its answer.',l:'지연 시간',e:'Latency',tile:'v'}};
const LAND={users:[0,.06],net:[.34,.06],srv:[.67,.06],disk:[1,.06],chart:[.1,.96],calc:[.5,.98],watch:[.9,.96]};
const PORT={users:[.14,0],net:[.14,.34],srv:[.14,.67],disk:[.14,1],chart:[.86,.1],calc:[.86,.5],watch:[.86,.9]};
const ZONES=[];
const ALL=[['users','net'],['net','srv'],['srv','disk'],['users','calc'],['chart','calc'],['calc','net'],['calc','srv'],['calc','disk'],['calc','watch']];
const SHOW=['users','net','srv','disk','chart','calc','watch'];
const STEPS=[
{t:'자릿수로 어림한다',te:'Estimate in powers of ten',se:'A photo app expects 1M daily users. If each opens it 10 times, that is 10M requests a day.',s:'만들기 전에 크기를 대충 잰다. 숫자는 0의 개수(10의 거듭제곱)로 다룬다.',show:SHOW,e:act(['users','calc']),m:['하루 요청 수','10⁶ × 10 = 10⁷','자릿수만 맞힌다','이삿짐 가늠하기'],
 ps:{users:'1M users × 10 opens',calc:'= 10M requests / day'},
 x:'어림 계산(napkin math)은 무언가를 만들기 전에, 필요한 크기를 냅킨 한 장에 대충 재 보는 일입니다. 예로 하루 사용자(DAU, 하루에 한 번 이상 들어오는 사람 수)가 100만 명인 사진 앱을 듭니다. 숫자는 10의 거듭제곱으로 다루며, K(천)는 0이 3개, M(백만)은 0이 6개입니다. 모두 하루 10번씩 앱을 연다면, 0을 하나 더 붙여 하루 1,000만 번의 요청이 됩니다. 목표는 정답이 아니라 자릿수를 맞히는 것입니다.',
 k:'이삿짐이 트럭 한 대 분량인지 다섯 대 분량인지 가늠하는 것과 같습니다. 2배쯤 틀려도 괜찮지만, 10배가 틀리면 트럭을 잘못 고릅니다.',
 xe:'Napkin math means sizing a system roughly, on the back of a napkin, before you build it. Our example is a photo app with 1M daily users (DAU, people who open the app at least once a day). We count in powers of ten: K (thousand) has 3 zeros and M (million) has 6. If everyone opens the app 10 times a day, add one more zero: 10M requests a day. The goal is not the exact answer, only the right number of zeros.',ke:'It is like guessing whether your move needs one truck or five. Being off by 2× is fine; being off by 10× means you rent the wrong truck.',
 f:[{n:['users','1M daily users']},{n:['users','10 opens each']},['users','calc','10⁶ × 10'],{n:['calc','10⁷ = 10M / day']}]},
{t:'하루를 초로 바꾼다',te:'From per day to per second',se:'A day has 86,400 seconds, about 100K. 10M requests ÷ 100K seconds ≈ 100 requests per second.',s:'하루는 약 10만 초. 하루 요청 수를 10만으로 나누면 초당 요청 수(QPS)가 된다.',show:SHOW,e:act(['users','net'],['net','srv'],['calc','srv']),m:['QPS','10M ÷ 100K = 100','0을 5개 지운다','하루 손님을 1초로 나누기'],
 ps:{calc:'1 day ≈ 100K s',srv:'≈ 100 QPS average'},
 x:'서버는 하루 단위가 아니라 1초 단위로 바쁩니다. 그래서 하루 요청 수를 QPS(1초에 들어오는 요청 수)로 바꿉니다. 하루는 86,400초인데, 어림으로 10만(100K) 초라고 칩니다. 하루 1,000만 요청을 10만 초로 나누면 평균 100 QPS입니다. 이 나눗셈이 어림 계산에서 가장 자주 쓰는 공식입니다.',
 k:'"하루 100만 건은 초당 약 10건"이라고 외워 두면 편합니다. 하루 건수에서 0을 5개 지우면 초당 건수가 됩니다.',
 xe:'Servers are busy second by second, not day by day. So we turn requests per day into QPS (queries per second, requests arriving each second). A day has 86,400 seconds; round it to 100K. 10M requests a day divided by 100K seconds is about 100 QPS on average. This one division is the most used formula in napkin math.',ke:'Remember: 1M a day is about 10 a second. Remove five zeros from a daily count to get a per-second count.',
 f:[{n:['calc','86,400 s ≈ 100K']},{n:['calc','10M ÷ 100K = 100']},['users','net','100 / s','push'],['net','srv','100 / s','push'],{n:['srv','≈ 100 QPS']}]},
{t:'가장 바쁜 시간에 맞춘다',te:'Plan for the peak',se:'Traffic is not flat. At 9 PM it can reach about 3× the average, so plan for 300 QPS.',s:'요청은 하루 내내 고르지 않다. 가장 바쁜 때(피크)는 평균의 2~3배로 잡는다.',show:SHOW,e:act(['chart','calc'],['calc','srv']),m:['피크 QPS','100 × 3 = 300','평균의 2~3배','점심시간 식당'],
 ps:{chart:'9 PM peak ≈ 3× avg',srv:'Plan for 300 QPS'},
 x:'사람들은 하루 종일 고르게 앱을 쓰지 않습니다. 새벽에는 한산하고, 저녁 9시쯤에는 사진을 올리고 보는 사람이 몰립니다. 이렇게 가장 바쁜 순간의 요청 수를 피크(peak)라고 합니다. 보통 피크는 평균의 2~3배로 어림합니다. 평균이 100 QPS이니, 우리 앱은 넉넉하게 300 QPS를 견디도록 준비합니다.',
 k:'평균에 맞춰 준비하면 가장 중요한 저녁 시간에 앱이 느려집니다. 식당도 하루 평균 손님이 아니라 점심시간 손님에 맞춰 자리를 만듭니다.',
 xe:'People do not use the app evenly all day. It is quiet at dawn and busy around 9 PM, when people post and browse photos. The busiest moment is called the peak. A common rule is that the peak is 2–3× the average. Our average is 100 QPS, so we prepare for 300 QPS to be safe.',ke:'If you plan for the average, the app slows down at the most important time. A restaurant sets up tables for the lunch rush, not the daily average.',
 f:[{n:['chart','Night: quiet']},{n:['chart','9 PM: busy']},['chart','calc','Peak ≈ 3× avg'],{n:['calc','100 × 3 = 300']},['calc','srv','300 QPS','push'],{n:['srv','Ready for 300 QPS']}]},
{t:'저장 공간: 하루, 그리고 1년',te:'Storage: per day, then per year',se:'100K photos a day × 2 MB = 200 GB a day. A year is about 70 TB, and 3 copies need about 200 TB.',s:'하루에 쌓이는 양을 구하고 365를 곱한다. 복사본 수도 곱한다.',show:SHOW,e:act(['users','net'],['net','srv'],['srv','disk'],['calc','disk']),m:['저장 공간','하루 200 GB','1년 70 TB × 3벌','매일 두꺼워지는 앨범'],
 ps:{users:'100K photos / day',disk:'+200 GB / day',calc:'Year ≈ 70 TB × 3'},
 x:'이번에는 디스크입니다. 사용자 열 명 중 한 명이 매일 사진 한 장을 올린다고 하면, 하루 사진은 10만 장입니다. 사진 한 장이 2 MB라면 하루에 200 GB가 쌓입니다. 1년이면 365배라서 약 70 TB입니다. 디스크가 고장 나도 잃지 않도록 3벌을 복사해 두면, 약 200 TB가 필요합니다.',
 k:'QPS는 매일 비슷하지만 저장 공간은 해마다 계속 쌓입니다. 그래서 "1년 뒤, 3년 뒤"를 따로 계산해 디스크를 미리 늘려 둡니다.',
 xe:'Now the disk. Say one in ten users posts one photo every day: that is 100K photos a day. At 2 MB per photo, 200 GB piles up each day. Over a year, times 365, that is about 70 TB. Keeping 3 copies so a broken disk loses nothing needs about 200 TB.',ke:'QPS stays about the same each day, but storage keeps growing every year. So work out "one year from now" and "three years from now" and add disks ahead of time.',
 f:[['users','net','photo · 2 MB','push'],['net','srv','photo','push'],['srv','disk','Save','push'],{n:['disk','+200 GB today']},['disk','calc','200 GB / day'],{n:['calc','× 365 ≈ 70 TB']},{n:['calc','× 3 copies ≈ 200 TB']}]},
{t:'대역폭: 바이트를 비트로',te:'Bandwidth: bytes, then bits',se:'At the peak, 300 photo views a second × 200 KB = 60 MB/s. Networks count bits, so × 8 ≈ 500 Mbps.',s:'1초에 보내는 데이터 양을 구한다. 네트워크는 비트로 세므로 8을 곱한다.',show:SHOW,e:act(['users','net'],['net','srv'],['calc','net']),m:['대역폭','300 × 200 KB = 60 MB/s','× 8 → 약 500 Mbps','수도관의 굵기'],
 ps:{srv:'300 photos / s out',net:'60 MB/s ≈ 500 Mbps'},
 x:'대역폭(bandwidth)은 1초에 네트워크로 흘려보내는 데이터 양입니다. 피드에서는 원본 대신 작게 줄인 200 KB짜리 사진을 보낸다고 합시다. 피크에는 1초에 사진 300장을 보내니, 곱하면 초당 60 MB입니다. 그런데 네트워크 속도는 비트(bps, 초당 비트 수)로 적고, 1바이트는 8비트입니다. 그래서 60 MB/s는 약 500 Mbps이고, 1 Gbps 회선이면 여유가 있습니다.',
 k:'MB(메가바이트)와 Mb(메가비트)는 8배 차이가 납니다. 대문자 B는 바이트, 소문자 b는 비트라고 기억하세요.',
 xe:'Bandwidth is how much data the network sends each second. In the feed we send a smaller 200 KB version instead of the original. At the peak we send 300 photos a second, which is 60 MB per second. But network speed is written in bits (bps, bits per second), and 1 byte is 8 bits. So 60 MB/s is about 500 Mbps, and a 1 Gbps link has room to spare.',ke:'MB (megabytes) and Mb (megabits) differ by 8×. Capital B is bytes, small b is bits.',
 f:[{n:['srv','300 views / s']},['srv','net','200 KB each','ack'],['net','users','photo','ack'],['net','calc','300 × 200 KB'],{n:['calc','= 60 MB/s']},{n:['net','× 8 ≈ 500 Mbps']}]},
{t:'서버는 몇 대 필요할까',te:'How many servers?',se:'If one server handles 200 QPS, the 300 QPS peak needs 2. Add 1 spare for failures: 3 servers.',s:'피크를 서버 한 대의 처리량으로 나누고, 고장에 대비해 한 대를 더한다.',show:SHOW,e:act(['calc','srv']),m:['서버 수','300 ÷ 200 → 2대','고장 대비 +1 = 3대','스페어 타이어'],
 ps:{calc:'300 ÷ 200 → 2',srv:'2 + 1 spare = 3'},
 x:'서버 한 대가 얼마나 버티는지는 부하 테스트(일부러 요청을 쏟아부어 보는 시험)로 잽니다. 우리 서버 한 대가 200 QPS까지 편하게 처리한다고 해 봅시다. 피크를 한 대의 처리량으로 나누고 올림하면 2대입니다. 그런데 한 대가 고장 나거나 업데이트 중이면, 남은 한 대가 피크를 혼자 받아야 합니다. 그래서 1대를 더해 3대로 시작합니다.',
 k:'이렇게 한 대를 더 두는 것을 N+1이라고 부릅니다. 스페어 타이어처럼 평소엔 쉬지만, 고장 난 날 차가 멈추지 않게 해 줍니다.',
 xe:'A load test (flooding a server with requests on purpose) tells you how much one server can take. Say one of our servers handles 200 QPS comfortably. Divide the peak by that and round up: 2 servers. But if one breaks or is being updated, the other must carry the whole peak alone. So we add one more and start with 3.',ke:'Keeping one extra is called N+1. Like a spare tire, it rests most days but keeps the car moving on the day something breaks.',
 f:[{n:['srv','1 server ≈ 200 QPS']},['srv','calc','200 / server'],{n:['calc','300 ÷ 200 = 1.5 → 2']},{n:['calc','N + 1 → 3']},['calc','srv','3 servers','push'],{n:['srv','3 servers']}]},
{t:'지연 시간의 감을 익힌다',te:'Latency numbers to remember',se:'Memory ≈ 100 ns, SSD ≈ 0.1 ms, same data center ≈ 0.5 ms, Seoul ↔ US ≈ 150 ms.',s:'메모리, SSD, 같은 데이터센터, 바다 건너. 거리가 멀수록 대략 천 배씩 느려진다.',show:SHOW,e:act(['srv','disk'],['users','net'],['calc','watch']),m:['지연 시간','100 ns ~ 150 ms','가까울수록 빠르다','동네 가게와 해외 직구'],
 ps:{watch:'RAM ≈ 100 ns',disk:'SSD read ≈ 0.1 ms',net:'Seoul ↔ US ≈ 150 ms'},
 x:'지연 시간(latency)은 요청 하나가 답을 받기까지 걸리는 시간입니다. 메모리 읽기는 약 100 ns(나노초, 10억분의 1초)로 가장 빠릅니다. SSD 읽기는 약 0.1 ms, 같은 데이터센터 안의 서버끼리 한 번 주고받기는 약 0.5 ms입니다. 서울과 미국 사이를 한 번 오가면 약 150 ms가 걸립니다. 그래서 화면 하나가 DB를 5번 차례로 부르면, 같은 건물에선 몇 ms지만 바다 건너면 0.75초가 됩니다.',
 k:'메모리 읽기를 1초로 늘려 보면, SSD 읽기는 약 17분, 미국 왕복은 약 17일이 됩니다. 자주 쓰는 것은 가까이 두라는 뜻입니다.',
 xe:'Latency is how long one request waits for its answer. Reading memory takes about 100 ns (nanoseconds, billionths of a second), the fastest. An SSD read takes about 0.1 ms, and a round trip between servers in the same data center about 0.5 ms. One round trip between Seoul and the US takes about 150 ms. So a screen that calls the database 5 times in a row takes a few ms in one building, but 0.75 s across the ocean.',ke:'Stretch a memory read to 1 second, and an SSD read becomes about 17 minutes and a US round trip about 17 days. Keep what you use often close by.',
 f:[{n:['watch','RAM: 100 ns']},['srv','disk','Read'],['disk','srv','0.1 ms','ack'],{n:['srv','DC round trip 0.5 ms']},['users','net','Seoul → US'],['net','users','150 ms','ack'],{n:['watch','×1,000 each step']}]}];
const MLAB=['구하는 것','어림 결과','쓰는 규칙','비유'];
"""

STORAGE = r"""
const SCALE=.9;
const NODES={app:{t:'srv',d:'주문을 읽고 고치려고 데이터베이스에 요청하는 서버입니다.',de:'The server that asks the database to read and change orders.',chip:'APP',l:'배달 앱 서버',e:'App',tile:'m'},ram:{t:'ram',d:'디스크에서 읽은 페이지나 새 값을 잠시 두는 빠른 기억 장치입니다.',de:'Fast memory that briefly holds pages read from disk and new values.',l:'메모리',e:'Memory (RAM)',tile:'v'},wal:{t:'logb',d:'변경을 끝에 한 줄씩 먼저 적어 두는 일지입니다. 장애 뒤 복구에 씁니다.',de:'A log where each change is first added as a line at the end. Used to recover after a crash.',l:'WAL 일지',e:'Write-ahead log',tile:'a'},
 disk:{t:'pgs',d:'데이터를 8 KB 같은 일정한 크기의 페이지로 나눠 담는 저장 장치입니다.',de:'The storage device that keeps data in fixed-size pages, such as 8 KB.',l:'디스크 페이지',e:'Disk pages',tile:'w'},btree:{t:'btree',d:'페이지를 정렬된 나무로 엮어 몇 번만에 찾게 하는 구조입니다. 제자리에서 고칩니다.',de:'Links pages into a sorted tree so any row is found in a few steps. Edits in place.',l:'B-트리',e:'B-tree',tile:'b'},lsm:{t:'lsm',d:'새 값을 모아 정렬된 파일로 쌓고, 가끔 합치는 구조입니다. 쓰기에 강합니다.',de:'Collects new values into sorted files and merges them now and then. Great for writes.',l:'LSM 트리',e:'LSM tree',tile:'g'}};
const LAND={app:[0,.5],ram:[.33,.04],wal:[.33,.97],disk:[.66,.5],btree:[1,.04],lsm:[1,.97]};
const PORT={app:[.5,0],ram:[.16,.3],wal:[.84,.3],disk:[.5,.64],btree:[.16,1],lsm:[.84,1]};
const ZONES=[];
const ALL=[['app','ram'],['app','wal'],['ram','disk'],['wal','disk'],['disk','btree'],['disk','lsm']];
const SHOW=['app','ram','wal','disk','btree','lsm'];
const STEPS=[
{t:'디스크는 페이지로 읽는다',te:'Disks read whole pages',se:'The database keeps rows in 8 KB pages. To read order #42, it loads that whole page into memory.',s:'데이터베이스는 데이터를 페이지라는 일정한 칸(보통 8 KB)에 담아 읽고 쓴다.',show:SHOW,e:act(['app','ram'],['ram','disk']),m:['디스크 → 메모리','페이지 1장 (8 KB)','메모리에 남기기','책 한 쪽 펼치기'],
 ps:{app:'GET order 42',disk:'Read page 7 (8 KB)',ram:'Page 7 in memory'},
 x:'배달 앱의 주문 표에 주문이 1,000만 건 있다고 해 봅시다. 데이터베이스는 주문들을 디스크의 페이지(page)라는 일정한 크기의 칸에 나눠 담습니다. 페이지 하나는 보통 8 KB(PostgreSQL)나 16 KB(MySQL)이고, 주문 수십 건이 들어갑니다. 주문 42번 하나만 필요해도, 그 주문이 든 페이지를 통째로 읽어 메모리에 올립니다. 자주 쓰는 페이지는 메모리에 남겨 두어, 다음에는 디스크를 건너뜁니다.',
 k:'책에서 한 줄을 읽으려 해도 그 쪽을 펼쳐야 하는 것과 같습니다. 디스크는 한 글자씩이 아니라 한 쪽씩 읽습니다.',
 xe:'Say a delivery app\'s orders table holds 10M orders. The database stores them on disk in fixed-size slots called pages. A page is usually 8 KB (PostgreSQL) or 16 KB (MySQL) and holds dozens of orders. Even if you need only order 42, the whole page that holds it is read into memory. Pages used often stay in memory, so next time the disk is skipped.',ke:'To read one line of a book you still open the whole page. A disk reads page by page, not letter by letter.',
 f:[['app','ram','GET order 42'],{n:['ram','Not in memory']},['ram','disk','Read page 7'],{n:['disk','Page 7 = 8 KB']},['disk','ram','page 7','ack'],['ram','app','order 42','ack']]},
{t:'B-트리로 빨리 찾는다',te:'A B-tree finds it fast',se:'Pages form a sorted tree. Going from the root to a leaf takes only 3–4 page reads, even for 10M rows.',s:'페이지를 정렬된 나무 모양으로 엮는다. 위에서 아래로 3~4장만 읽으면 찾는다.',show:SHOW,e:act(['app','ram'],['ram','disk'],['disk','btree']),m:['B-트리','페이지 3~4장','빠른 읽기','도서관 안내판'],
 ps:{btree:'root → branch → leaf',disk:'3 pages read',app:'Found order 42'},
 x:'그런데 주문 42번이 몇 번째 페이지에 있는지는 어떻게 알까요? 대부분의 데이터베이스는 B-트리(B-tree)라는 정렬된 나무 모양으로 페이지를 엮습니다. 맨 위 루트(root) 페이지에는 "1~5,000번은 왼쪽" 같은 안내만 적혀 있습니다. 안내를 따라 내려가면, 맨 아래 잎(leaf) 페이지에 실제 주문이 있습니다. 페이지 하나에 안내가 수백 개씩 들어가서, 1,000만 건이어도 3~4번만 내려가면 찾습니다.',
 k:'도서관에서 층 안내 → 서가 번호 → 책 위치를 따라가는 것과 같습니다. 위쪽 페이지는 늘 쓰여 대개 메모리에 있으므로, 실제 디스크 읽기는 1~2번이면 됩니다.',
 xe:'But how does it know which page holds order 42? Most databases link pages into a sorted tree called a B-tree. The top root page holds only signposts like "1–5,000: go left". Follow them down, and the bottom leaf page holds the real order. One page fits hundreds of signposts, so even 10M rows take only 3–4 steps down.',ke:'It is like a library: floor guide, then shelf number, then the book. The top pages are used all the time and usually sit in memory, so only 1–2 real disk reads are needed.',
 f:[['app','ram','GET 42'],['ram','disk','root page'],{n:['btree','Root: 42 → left']},['ram','disk','branch page'],{n:['btree','Branch: → leaf 2']},['ram','disk','leaf page'],{n:['btree','Leaf: order 42']},['ram','app','order 42','ack']]},
{t:'제자리에서 고친다',te:'Update in place',se:'Changing order #42 edits its page in memory. Later the page is written back to the same spot on disk.',s:'B-트리는 메모리의 페이지를 고치고, 나중에 디스크의 원래 자리에 덮어쓴다.',show:SHOW,e:act(['app','ram'],['ram','disk']),m:['메모리의 페이지','아직 디스크엔 옛 값','제자리 수정','지우고 고쳐 쓰기'],
 ps:{app:'UPDATE 42 → on the way',ram:'Page 7: dirty',disk:'Still the old value'},
 x:'주문 42번의 상태가 "접수"에서 "배달 중"으로 바뀌었습니다. B-트리는 메모리에 올라온 페이지 7에서 그 칸만 고칩니다. 이렇게 고쳤지만 아직 디스크에 쓰지 않은 페이지를 더티 페이지(dirty page)라고 합니다. 나중에 이 페이지를 디스크의 원래 자리에 통째로 덮어씁니다. 그런데 덮어쓰기 전에 전원이 나가면, 메모리의 변경은 사라지고 디스크에는 옛 값만 남습니다.',
 k:'공책의 한 줄을 지우개로 지우고 다시 쓰는 방식입니다. 깔끔하지만, 쓰다가 멈추면 고친 내용을 잃을 수 있습니다.',
 xe:'Order 42 changes from "received" to "on the way". The B-tree edits just that slot in page 7, which is already in memory. A page that has been changed but not yet written to disk is called a dirty page. Later the whole page is written back over its old spot on disk. But if the power fails before that, the change in memory is gone and the disk still has the old value.',ke:'It is like erasing one line in a notebook and writing over it. Neat, but if you stop halfway you can lose the edit.',
 f:[['app','ram','UPDATE 42'],{n:['ram','status → on the way']},{n:['ram','Page 7: dirty']},{w:300},{n:['disk','Page 7: old value']},{n:['ram','Write back later']}]},
{t:'먼저 일지(WAL)에 적는다',te:'Write the log first',se:'Before touching pages, the change is appended to a log and saved. After a crash, the log is replayed.',s:'변경을 일지 끝에 먼저 적고 저장한 뒤 "완료"라고 답한다. 장애가 나면 일지로 되살린다.',show:SHOW,e:act(['app','wal'],['app','ram'],['wal','disk']),m:['WAL (일지)','끝에 덧붙이기','장애 복구','주방 주문표'],
 ps:{wal:'Line appended + saved',app:'Commit OK',disk:'Fixed by replay'},
 x:'그래서 데이터베이스는 페이지를 고치기 전에, 변경 내용을 WAL(write-ahead log, 미리 쓰는 일지)에 먼저 적습니다. 일지는 파일 끝에 한 줄씩 덧붙이기만 해서 빠릅니다. 일지가 디스크에 확실히 저장되면 앱에 "완료"라고 답하고, 더티 페이지는 나중에 한꺼번에 씁니다. 전원이 나갔다 다시 켜지면, 일지를 읽으며 빠진 변경을 페이지에 다시 적용합니다. 그래서 "완료"라고 답한 주문은 사라지지 않습니다.',
 k:'식당 주방에서 주문을 먼저 주문표에 적어 두는 것과 같습니다. 요리사가 깜빡해도 주문표를 보면 다시 만들 수 있습니다.',
 xe:'So before touching pages, the database first writes the change to the WAL (write-ahead log). The log only ever adds lines at the end, so it is fast. Once the log is safely on disk, the app is told "done", and dirty pages are written later in a batch. When power comes back after a failure, the database reads the log and reapplies any missing changes. That is why an order that got "done" is never lost.',ke:'A kitchen writes each order on a ticket first. If the cook forgets, the ticket tells them what to make again.',
 f:[['app','wal','42: on the way','push'],{n:['wal','Append + save']},['wal','app','OK','ack'],['app','ram','UPDATE 42'],{n:['ram','Page 7: dirty']},{w:300},{n:['ram','Power cut: memory gone']},['wal','disk','Replay log','push'],{n:['disk','Page 7 fixed']}]},
{t:'LSM 트리: 모았다가 한 번에',te:'LSM tree: collect, then flush',se:'New values go to the log and a sorted table in memory. When it fills up, it becomes a new sorted file on disk.',s:'새 값은 메모리의 정렬된 표에 모은다. 가득 차면 디스크에 새 파일로 한 번에 쓴다.',show:SHOW,e:act(['app','wal'],['app','ram'],['ram','disk'],['disk','lsm']),m:['멤테이블 → 새 파일','순서대로 길게 쓰기','빠른 쓰기','모아서 부치는 편지'],
 ps:{ram:'Memtable full: 64 MB',lsm:'+1 new sorted file',disk:'One long write'},
 x:'이번엔 주문 상태 변경이 1초에 수만 건씩 쏟아진다고 해 봅시다. 이럴 때는 LSM 트리(Log-Structured Merge tree)가 유리합니다. 새 값은 일지에 적은 뒤, 메모리 속 정렬된 표인 멤테이블(memtable)에 넣습니다. 멤테이블이 64 MB쯤 차면, 디스크에 새 정렬 파일(SSTable)로 한 번에 씁니다. 옛 파일은 고치지 않고 새 파일만 쌓기 때문에 쓰기가 매우 빠릅니다.',
 k:'편지를 한 통씩 우체국에 가져가지 않고, 가방에 모았다가 한 번에 부치는 방식입니다. 디스크는 여기저기 조금씩 쓰기보다 한곳에 길게 쓰기를 훨씬 잘합니다.',
 xe:'Now say order status changes pour in at tens of thousands per second. Here an LSM tree (Log-Structured Merge tree) does better. A new value is written to the log, then put into a sorted table in memory called the memtable. When the memtable fills to about 64 MB, it is written to disk in one go as a new sorted file (SSTable). Old files are never edited; new files just pile up, so writing is very fast.',ke:'Instead of taking letters to the post office one at a time, you fill a bag and mail them all at once. Disks are much better at one long write than many small scattered ones.',
 f:[['app','wal','42: delivered','push'],['app','ram','42: delivered'],{n:['ram','Memtable (sorted)']},{n:['ram','64 MB: full']},['ram','disk','Flush file','push'],{n:['lsm','L0: new file']}]},
{t:'여러 파일을 읽고, 가끔 합친다',te:'Read many files, merge them later',se:'A read checks memory, then the newest file, then older ones. Compaction merges files and drops old values.',s:'읽을 땐 최신 파일부터 찾는다. 뒤에서 컴팩션이 파일을 합치며 옛 값을 버린다.',show:SHOW,e:act(['app','ram'],['ram','disk'],['disk','lsm']),m:['LSM 파일들','여러 파일 확인','합치기 (컴팩션)','메모지를 공책에 정리'],
 ps:{app:'Newest value wins',lsm:'Compacted: 4 → 1 file'},
 x:'LSM 트리에서 주문 42번을 읽으려면, 먼저 멤테이블을 보고 없으면 가장 최근 파일부터 차례로 찾습니다. 42번이 여러 번 바뀌었다면 파일마다 옛 값이 남아 있어, 여러 파일을 뒤질 수도 있습니다. 블룸 필터(bloom filter, "이 파일엔 42번이 없다"를 빨리 알려 주는 작은 요약표)가 헛걸음을 줄여 줍니다. 뒤에서는 컴팩션(compaction)이 작은 파일 여러 개를 하나로 합치면서 옛 값을 버립니다. 그러면 파일 수가 줄어 읽기가 다시 빨라집니다.',
 k:'책상에 쌓인 메모지를 가끔 공책 한 권에 옮겨 적는 것과 같습니다. 정리하는 동안에는 디스크가 조금 더 바빠집니다.',
 xe:'To read order 42 from an LSM tree, check the memtable first, then the newest file, then older ones. If 42 changed many times, old values sit in several files, so a read may search several files. A bloom filter (a small summary that quickly says "42 is not in this file") saves wasted trips. In the background, compaction merges several small files into one and throws away old values. With fewer files, reads get fast again.',ke:'It is like copying the sticky notes piled on your desk into one notebook now and then. While you tidy up, the disk is a little busier.',
 f:[['app','ram','GET 42'],{n:['ram','Not in memtable']},['ram','disk','Newest file first'],{n:['lsm','Bloom: skip file 3']},['disk','app','42: delivered','ack'],{w:300},{n:['lsm','Compaction: 4 → 1']},{n:['disk','Old values dropped']}]},
{t:'증폭을 보고 고른다',te:'Choose by amplification',se:'B-trees rewrite whole pages but read fast. LSM trees write fast but may read more. Pick by workload.',s:'B-트리는 읽기에, LSM 트리는 쓰기에 강하다. 하는 일에 맞춰 고른다.',show:SHOW,e:act(['disk','btree'],['disk','lsm']),m:['B-트리 · LSM 트리','쓰기 증폭 · 읽기 증폭','읽기 많음 → B-트리','책장 정리 vs 상자 쌓기'],
 ps:{btree:'Best for many reads',lsm:'Best for many writes',app:'Pick by workload'},
 x:'쓰기 증폭(write amplification)은 데이터 1바이트를 저장하려고 디스크에 실제로 쓰는 양입니다. B-트리는 한 줄만 고쳐도 8 KB 페이지를 통째로 다시 쓰고, LSM 트리는 컴팩션 때마다 같은 데이터를 또 씁니다. 읽기 증폭(read amplification)은 값 하나를 찾으려고 읽는 페이지나 파일 수입니다. 정리하면 B-트리는 읽기가 고르게 빠르고, LSM 트리는 쓰기가 쏟아지는 곳에 강합니다. 그래서 주문·결제 표는 B-트리(PostgreSQL, MySQL), 로그나 위치 기록은 LSM 트리(RocksDB, Cassandra)가 잘 맞습니다.',
 k:'어느 쪽도 공짜가 아닙니다. B-트리는 쓸 때마다 정리하고, LSM 트리는 나중에 몰아서 정리할 뿐입니다.',
 xe:'Write amplification is how much the disk really writes to store 1 byte of data. A B-tree rewrites a whole 8 KB page even for one small change, and an LSM tree rewrites the same data at each compaction. Read amplification is how many pages or files you read to find one value. In short, B-trees read evenly fast, and LSM trees shine where writes pour in. So order and payment tables fit B-trees (PostgreSQL, MySQL), while logs and location records fit LSM trees (RocksDB, Cassandra).',ke:'Neither is free. A B-tree tidies up on every write; an LSM tree just tidies up later, all at once.',
 f:[{n:['btree','Read: one path down']},{n:['btree','Write: whole page']},{n:['lsm','Write: append only']},{n:['lsm','Read: maybe many files']},{n:['app','Mostly reads → B-tree']},{n:['app','Mostly writes → LSM']}]}];
const MLAB=['일하는 곳','디스크 일','핵심','비유'];
"""

FILES = r"""
const SCALE=.8;
const NODES={ph:{t:'ph',d:'영상을 올리고 보는 휴대폰입니다.',de:'The phone that uploads and plays the video.',l:'미나의 휴대폰',e:"Mina's phone",tile:'a'},api:{t:'srv',d:'파일 정보를 기록하고, 업로드용 서명 주소를 만들어 주는 서버입니다.',de:'The server that records file info and makes signed upload addresses.',chip:'API',l:'앱 서버',e:'App server',tile:'m'},db:{t:'db',d:'파일 자체가 아니라 키, 크기, 주인 같은 정보만 저장합니다.',de:'Stores only file info such as key, size and owner, not the file itself.',l:'데이터베이스',e:'Database',tile:'b'},
 bucket:{t:'bucket',d:'파일을 키라는 이름으로 통째로 넣고 꺼내는 저장소입니다. 여러 벌로 복사해 지킵니다.',de:'Storage where whole files are put and fetched by key. Keeps several copies.',l:'오브젝트 저장소',e:'Object storage',tile:'a'},queue:{t:'queue',d:'해야 할 변환 작업을 줄 세워 두는 곳입니다.',de:'Holds the conversion jobs waiting in line.',l:'작업 큐',e:'Job queue',tile:'w'},worker:{t:'wkr',d:'큐에서 작업을 꺼내 썸네일과 작은 화질 영상을 만듭니다.',de:'Takes jobs from the queue and makes thumbnails and smaller videos.',l:'변환 작업자',e:'Worker',tile:'m'},
 cdn:{t:'cdn',d:'세계 곳곳의 캐시 서버가 보는 사람 가까이에서 파일을 보내 줍니다.',de:'Cache servers around the world that send files from near the viewer.',l:'CDN',e:'CDN',tile:'g'},cold:{t:'cold',d:'잘 안 보는 오래된 파일을 싸게 보관하는 곳입니다. 꺼내는 데 오래 걸립니다.',de:'Cheap storage for old files nobody watches. Slow to get files back.',l:'아카이브',e:'Archive storage',tile:'b'}};
const LAND={ph:[0,.5],api:[.24,.02],db:[.54,.02],worker:[.88,.02],bucket:[.46,.66],queue:[.76,.5],cdn:[.14,1],cold:[1,.98]};
const PORT={api:[.18,0],db:[.82,0],ph:[.12,.33],worker:[.88,.33],bucket:[.38,.6],queue:[.9,.56],cdn:[.12,.96],cold:[.74,1]};
const ZONES=[];
const ALL=[['ph','api'],['api','db'],['api','bucket'],['ph','bucket'],['ph','cdn'],['cdn','bucket'],['bucket','queue'],['queue','worker'],['worker','bucket'],['worker','db'],['bucket','cold']];
const SHOW=['ph','api','db','bucket','queue','worker','cdn','cold'];
const STEPS=[
{t:'큰 파일은 DB에 넣지 않는다',te:'Keep big files out of the database',se:'The 200 MB video goes to object storage. The database keeps only a small row: key, size and owner.',s:'파일은 파일 전용 저장소에 두고, 데이터베이스에는 파일의 위치와 정보만 적는다.',show:SHOW,e:act(['api','db'],['api','bucket']),m:['DB에는 정보만','200 MB 영상','메타데이터','도서관 목록 카드'],
 ps:{ph:'trip.mp4 · 200 MB',db:'Row: key + size only',bucket:'Holds the 200 MB'},
 x:'미나가 여행 영상 200 MB를 앱에 올리려 합니다. 이 영상을 데이터베이스 표에 통째로 넣으면, 백업과 복제가 영상 크기만큼 무거워지고 메모리도 금방 찹니다. 데이터베이스는 작은 데이터를 빠르게 찾고 고치도록 만들어졌기 때문입니다. 그래서 파일은 파일 전용 저장소에 두고, 데이터베이스에는 "어디에 있는, 몇 MB짜리, 누구의 파일"이라는 작은 정보만 적습니다. 이렇게 파일을 설명하는 정보를 메타데이터(metadata)라고 합니다.',
 k:'도서관 목록 카드에는 책 내용이 아니라 책의 위치만 적혀 있습니다. 책은 서가에, 카드는 목록함에 따로 둡니다.',
 xe:'Mina wants to post a 200 MB trip video. If the video goes into a database table, backups and copies get 200 MB heavier and memory fills up fast. Databases are built to find and change small pieces of data quickly. So the file goes to a storage made for files, and the database keeps only a little note: "where it is, how big, whose". Information that describes a file like this is called metadata.',ke:'A library card lists where a book is, not what is inside it. Books go on shelves; cards go in the drawer.',
 f:[{n:['ph','trip.mp4 · 200 MB']},['api','db','INSERT video row'],{n:['db','key · size · owner']},['api','bucket','The file itself','push'],{n:['bucket','200 MB lives here']}]},
{t:'버킷과 키',te:'Buckets and keys',se:'Object storage keeps files in buckets. Each file is found by its key, like videos/mina/trip.mp4.',s:'파일을 버킷이라는 큰 통에 넣고, 키라는 이름으로 넣고 꺼낸다.',show:SHOW,e:act(['api','bucket'],['api','db']),m:['버킷','키로 넣고 꺼내기','통째로 바꾸기','물품 보관함'],
 ps:{bucket:'videos/mina/trip.mp4',db:'video 1 → key'},
 x:'오브젝트 저장소(object storage)는 파일을 통째로 넣고 꺼내는 거대한 창고입니다. 파일을 담는 큰 통을 버킷(bucket), 그 안의 파일 하나를 오브젝트(object)라고 부릅니다. 각 오브젝트는 키(key)라는 이름으로 찾는데, 미나의 영상은 "videos/mina/trip.mp4"입니다. 슬래시가 폴더처럼 보이지만, 실제로는 긴 이름 하나일 뿐입니다. 파일의 중간만 고칠 수는 없고, 바꾸려면 새 파일로 통째로 다시 올립니다.',
 k:'물품 보관함과 비슷합니다. 번호표(키)만 있으면 꺼낼 수 있지만, 안의 물건을 반만 바꾸지는 못합니다.',
 xe:'Object storage is a huge warehouse where you put and take whole files. The big container is called a bucket, and each file in it is an object. Each object is found by its name, the key; Mina\'s video is "videos/mina/trip.mp4". The slashes look like folders, but it is really just one long name. You cannot edit the middle of a file; to change it, you upload a whole new one.',ke:'It is like a locker. With the ticket (the key) you can take your things out, but you cannot swap half of what is inside.',
 f:[{n:['bucket','Key: videos/mina/trip.mp4']},['api','db','Save key'],{n:['db','video 1 → key']},['api','bucket','GET by key'],['bucket','api','whole object','ack']]},
{t:'복사본으로 지킨다',te:'Copies keep it safe',se:'The storage keeps 3 copies in 3 separate buildings. If a disk dies, it makes a new copy from the others.',s:'파일을 서로 다른 건물에 여러 벌 저장한다. 하나가 망가지면 남은 것으로 다시 채운다.',show:SHOW,e:act(['ph','bucket']),m:['버킷 (건물 3곳)','복사본 3벌','내구성','사진을 세 곳에 백업'],
 ps:{bucket:'3 copies · 3 zones',ph:'Video is safe'},
 x:'오브젝트 저장소는 파일을 받자마자 여러 벌로 나눠 저장합니다. 흔한 방식은 서로 다른 건물에 3벌을 두는 것인데, 이런 건물 단위를 가용 영역(availability zone, 전기와 네트워크를 따로 쓰는 데이터센터)이라고 부릅니다. 디스크 하나가 고장 나면, 저장소가 알아채고 남은 복사본에서 새 복사본을 만듭니다. 덕분에 미나의 영상은 디스크가 망가져도, 건물 하나가 정전되어도 남아 있습니다. 이렇게 데이터를 잃지 않는 정도를 내구성(durability)이라고 합니다.',
 k:'중요한 사진을 휴대폰, 노트북, 외장 하드에 하나씩 두는 것과 같습니다. 큰 저장소는 3벌 대신 파일을 조각과 복구용 조각으로 나눠(이레이저 코딩) 공간을 아끼기도 합니다.',
 xe:'Object storage saves several copies of a file as soon as it arrives. A common way is 3 copies in different buildings, called availability zones (data centers with their own power and network). If a disk breaks, the storage notices and makes a new copy from the ones left. So Mina\'s video survives a broken disk, or even a power cut in one building. How well data is kept from being lost is called durability.',ke:'It is like keeping a precious photo on your phone, laptop and an external drive. Big storage systems sometimes save space by splitting files into pieces plus repair pieces (erasure coding) instead of 3 full copies.',
 f:[['ph','bucket','trip.mp4','push'],{n:['bucket','Copy 1 · zone A']},{n:['bucket','Copy 2 · zone B']},{n:['bucket','Copy 3 · zone C']},{w:300},{n:['bucket','Disk in zone B down']},{n:['bucket','Re-copy from zone A']},{n:['bucket','3 copies again']}]},
{t:'서명된 URL로 바로 올린다',te:'Upload directly with a pre-signed URL',se:'The app server signs a short-lived URL. The phone sends the 200 MB straight to the bucket, not through the server.',s:'앱 서버는 허가증(서명된 주소)만 주고, 영상은 휴대폰이 저장소로 바로 보낸다.',show:SHOW,e:act(['ph','api'],['ph','bucket']),m:['휴대폰 → 버킷','사전 서명 URL','15분 뒤 만료','일회용 택배함 비밀번호'],
 ps:{api:'Signed URL · 15 min',ph:'PUT straight to bucket',bucket:'trip.mp4 uploaded'},
 x:'200 MB 영상이 앱 서버를 거쳐 가면, 서버는 업로드가 끝날 때까지 그 영상을 붙잡고 있어야 합니다. 그래서 휴대폰이 버킷에 바로 올리게 합니다. 먼저 앱 서버가 "이 키에, 15분 동안만, 올리기만 허락"이라는 서명을 붙인 주소, 곧 사전 서명 URL(pre-signed URL)을 만들어 줍니다. 휴대폰은 이 주소로 영상을 버킷에 직접 보냅니다. 서명은 서버만 아는 비밀 열쇠로 만들기 때문에, 누가 주소를 고치면 버킷이 거절합니다.',
 k:'택배 기사에게 "오늘 하루, 이 칸만 열리는" 일회용 비밀번호를 주는 것과 같습니다. 집주인(앱 서버)이 직접 짐을 받아 둘 필요가 없습니다.',
 xe:'If the 200 MB video goes through the app server, the server must hold on to it until the upload ends. So the phone uploads straight to the bucket instead. First the app server makes an address with a signature that says "this key only, for 15 minutes, upload only": a pre-signed URL. The phone sends the video to the bucket directly using that address. The signature is made with a secret key only the server knows, so if anyone changes the address, the bucket refuses it.',ke:'It is like giving a courier a one-time code that opens only one locker, only today. The owner (the app server) does not have to receive the package.',
 f:[['ph','api','Upload trip.mp4?'],{n:['api','Sign: key + 15 min']},['api','ph','Signed URL','ack'],['ph','bucket','200 MB','push'],{n:['bucket','Signature OK']},['bucket','ph','Uploaded','ack'],['ph','api','Done']]},
{t:'큐에 맡겨 변환한다',te:'Process later through a queue',se:'The upload drops a job in a queue. Workers make a thumbnail and smaller versions while Mina moves on.',s:'변환할 일을 큐에 넣어 두면, 작업자가 하나씩 꺼내 처리한다. 미나는 기다리지 않는다.',show:SHOW,e:act(['bucket','queue'],['queue','worker'],['worker','bucket'],['worker','db']),m:['큐 → 작업자','썸네일 · 720p · 480p','기다리지 않는다','세탁소 번호표'],
 ps:{queue:'1 job waiting',worker:'Thumb + 720p + 480p',db:'Status: ready'},
 x:'올라온 원본은 바로 보여 주기엔 너무 큽니다. 썸네일(작은 미리보기 그림)을 만들고, 720p나 480p 같은 작은 화질로 바꾸는 트랜스코딩(transcoding)이 필요합니다. 이 일은 몇 분이 걸리므로, 업로드가 끝나면 "trip.mp4를 변환하라"는 작업 쪽지를 큐(queue, 할 일을 줄 세워 두는 곳)에 넣습니다. 작업자(worker) 서버가 쪽지를 하나씩 꺼내 변환하고, 결과 파일을 다시 버킷에 저장합니다. 작업자가 도중에 멈추면 쪽지가 큐로 돌아가, 다른 작업자가 다시 처리합니다.',
 k:'세탁소에 옷을 맡기고 번호표를 받아 가는 것과 같습니다. 미나는 기다리지 않고, 앱에는 잠깐 "처리 중"이 보입니다.',
 xe:'The uploaded original is too big to show right away. We need a thumbnail (a small preview picture) and smaller versions like 720p and 480p, which is called transcoding. This takes minutes, so when the upload ends, a job note saying "convert trip.mp4" goes into a queue (a line of waiting tasks). A worker server takes notes one by one, converts the video, and saves the results back in the bucket. If a worker stops halfway, the note returns to the queue and another worker does it again.',ke:'It is like leaving clothes at a dry cleaner and getting a ticket. Mina does not wait; the app briefly shows "processing".',
 f:[['bucket','queue','New: trip.mp4','push'],{n:['queue','Job 1 waiting']},['queue','worker','Job 1'],{n:['worker','Thumbnail']},{n:['worker','720p · 480p']},['worker','bucket','3 new files','push'],['worker','db','Status: ready']]},
{t:'CDN이 가까이서 보낸다',te:'A CDN serves it from nearby',se:'Friends get the video from a nearby CDN server. Only the first request goes back to the bucket.',s:'세계 곳곳의 캐시 서버가 영상을 가까이서 보낸다. 처음 한 번만 원본에서 가져온다.',show:SHOW,e:act(['ph','cdn'],['cdn','bucket']),m:['CDN (가까운 곳)','처음만 원본에서','캐시 적중','동네 빵집 지점'],
 ps:{cdn:'Cache hit: 95%',bucket:'Origin: asked once',ph:'Video starts fast'},
 x:'미나의 영상을 부산과 도쿄의 친구들이 봅니다. 모두가 서울의 버킷까지 오면 멀고, 버킷도 바빠집니다. CDN(Content Delivery Network)은 세계 곳곳에 둔 캐시 서버로, 보는 사람과 가까운 곳에서 복사본을 보내 줍니다. 첫 요청이 오면 CDN이 버킷(원본, origin)에서 가져와 저장해 두고, 그 뒤 요청에는 바로 답합니다. 보통 요청의 90% 넘게를 CDN이 처리해서, 버킷은 가끔만 불립니다.',
 k:'인기 빵을 본점에서만 팔지 않고 동네 지점마다 진열해 두는 것과 같습니다. 옛 복사본이 남지 않도록, 파일을 바꿀 때는 키에 버전을 붙여 새 이름으로 올립니다.',
 xe:'Friends in Busan and Tokyo watch Mina\'s video. If everyone comes all the way to the bucket in Seoul, it is far and the bucket gets busy. A CDN (Content Delivery Network) is a set of cache servers around the world that send a copy from close to the viewer. On the first request the CDN fetches from the bucket (the origin) and keeps it; after that it answers right away. Usually the CDN handles over 90% of requests, so the bucket is asked only now and then.',ke:'It is like a popular bakery stocking its bread in every neighborhood branch, not just the main shop. To avoid stale copies, a changed file is uploaded under a new key with a version in its name.',
 f:[['ph','cdn','GET trip_720p'],{n:['cdn','Miss (first time)']},['cdn','bucket','Fetch','push'],['bucket','cdn','trip_720p','ack'],['cdn','ph','video','ack'],['ph','cdn','GET again'],{n:['cdn','Hit!']},['cdn','ph','video','ack']]},
{t:'오래된 파일은 싼 곳으로',te:'Move old files to cheaper storage',se:'A lifecycle rule moves files nobody watches to cheaper, slower archive storage after 90 days.',s:'날짜 규칙을 정해 두면, 오래된 파일이 싸고 느린 저장소로 자동으로 옮겨진다.',show:SHOW,e:act(['bucket','cold']),m:['아카이브 저장소','90일 뒤 자동 이동','보관료 절약','계절 지난 옷 창고'],
 ps:{bucket:'Rule: 90 days → archive',cold:'trip.mp4 since day 91'},
 x:'영상은 올린 첫 주에 많이 보고, 몇 달 뒤에는 거의 보지 않습니다. 그래서 수명 주기 규칙(lifecycle rule)을 정해 두면, 저장소가 날짜를 보고 파일을 자동으로 옮깁니다. 예를 들어 "90일이 지나면 아카이브(archive) 저장소로"라고 적어 둡니다. 아카이브는 보관료가 몇 분의 1로 싸지만, 꺼내려면 몇 분에서 몇 시간이 걸립니다. 다 쓴 임시 파일은 7일 뒤 지우라는 규칙도 함께 둡니다.',
 k:'자주 입는 옷은 옷장에, 계절 지난 옷은 창고 상자에 넣는 것과 같습니다. 꺼낼 때 조금 기다려도 괜찮은 파일만 옮깁니다.',
 xe:'Videos are watched a lot in the first week and hardly at all months later. So you set a lifecycle rule, and the storage moves files automatically by date. For example: "after 90 days, move to archive storage". Archive storage costs a fraction as much, but getting a file back takes minutes to hours. A second rule can delete leftover temporary files after 7 days.',ke:'It is like keeping everyday clothes in the closet and last season\'s clothes in a storage box. Move only files that can wait a little when you need them.',
 f:[{n:['bucket','Rule: 90 days → archive']},{w:300},['bucket','cold','trip.mp4 (day 91)','push'],{n:['cold','Cheap · slow to fetch']},{n:['bucket','Hot: new videos']}]}];
const MLAB=['파일이 있는 곳','핵심 장치','얻는 것','비유'];
"""

out.update({
    "napkin": lesson(TPL, title="어림 계산", h1="만들기 전에 냅킨에 계산하기",
                     lead="하루 사용자 100만 명인 사진 앱에는 서버가 몇 대 필요할까요? 자릿수, 초당 요청 수, 피크, 저장 공간, 대역폭, 서버 수, 지연 시간을 7단계로 어림해 보세요.",
                     aria="어림 계산 구성도", note="모든 숫자는 설명을 위한 어림값입니다.",
                     rtitle="Napkin Math", data=FOUND_ICONS + NAPKIN),
    "storage": lesson(TPL, title="저장 엔진", h1="데이터베이스는 디스크에 어떻게 적을까",
                      lead="배달 앱의 주문 42번이 디스크에 어떻게 저장되는지 따라갑니다. 페이지, B-트리, 제자리 수정, WAL, LSM 트리, 컴팩션, 증폭을 7단계로 살펴보세요.",
                      aria="저장 엔진 구성도", note="페이지와 파일 크기는 널리 쓰이는 기본값 예시입니다.",
                      rtitle="Storage Engines", data=FOUND_ICONS + STORAGE),
    "files": lesson(TPL, title="파일과 미디어 저장", h1="200 MB 영상은 어디에 저장될까",
                    lead="미나가 올린 여행 영상 하나가 저장되고, 변환되고, 친구들에게 배달되기까지. 오브젝트 저장소, 키, 복사본, 사전 서명 URL, 큐, CDN, 수명 주기를 7단계로 따라가 보세요.",
                    aria="파일과 미디어 저장 구성도", note="크기와 기간은 설명을 위한 예시입니다.",
                    rtitle="Files & Media", data=FOUND_ICONS + FILES),
})
