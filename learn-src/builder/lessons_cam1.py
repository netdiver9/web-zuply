# Camera lessons, part 1 (domain: 카메라): exposure triangle, capturing motion, light & flash.
# Executed by build_one.py / build_lessons.py.

# ---- custom isometric icons, shared by the lessons below ----
CAM_ICONS = r"""
const DEV_EXTRA=(n,s)=>{let g='',top;const f1=v=>(+v).toFixed(1),OL='var(--ol)',Pt=(u,v,z=0)=>[u-v,(u+v)*ISO-z],
 TX=(x,y,sz,c,t)=>`<text x="${f1(x)}" y="${f1(y)}" style="font:700 ${f1(sz)}px 'Space Grotesk',sans-serif;fill:${c};text-anchor:middle;dominant-baseline:central">${t}</text>`,
 CYL=(r,h,z0,side,tp,mid='')=>{const ry=r*ISO;return `<path class="ol" d="M${f1(-r)} ${f1(-z0-h)}V${f1(-z0)}A${f1(r)} ${f1(ry)} 0 0 0 ${f1(r)} ${f1(-z0)}V${f1(-z0-h)}Z" fill="${side}"/>`+mid+`<ellipse class="ol" cx="0" cy="${f1(-z0-h)}" rx="${f1(r)}" ry="${f1(ry)}" fill="${tp}"/>`},
 LEG=(x1,y1,x2,y2,w,c='#aab4bc')=>`<path d="M${f1(x1)} ${f1(y1)}L${f1(x2)} ${f1(y2)}" stroke="${OL}" stroke-width="${f1(w+2.4)}" stroke-linecap="round"/><path d="M${f1(x1)} ${f1(y1)}L${f1(x2)} ${f1(y2)}" stroke="${c}" stroke-width="${f1(w)}" stroke-linecap="round"/>`,
 STAND=(h,w)=>LEG(0,-h,f1(-s*.22),s*.02,w)+LEG(0,-h,s*.03,-s*.13,w)+LEG(0,-h,s*.22,s*.05,w)+LEG(0,-h,0,-h-s*.02,w),
 RING=(cx,cy,r,fill,cls='')=>`<g transform="matrix(1 ${ISO} 0 1 ${f1(cx)} ${f1(cy)})"><circle r="${f1(r)}" fill="${fill}" ${cls}/></g>`,
 LENS=(c0,R,L,N=9)=>{let o='';const [cx,cy]=c0;for(let i=0;i<=N;i++){const k=L*i/N;o+=RING(cx-k,cy+k*ISO,R,i===N?'#1b2128':'#2a3138',`stroke="${OL}" stroke-width="1.6"`)}
  const fx=cx-L,fy=cy+L*ISO;o+=RING(fx,fy,R*.78,'#3a4148')+RING(fx,fy,R*.6,'#3c82e0')+RING(fx,fy,R*.26,'#0b1117')+RING(fx-R*.22,fy-R*.3,R*.13,'#fff" opacity=".6');
  const k2=L*.55;o+=`<g transform="matrix(1 ${ISO} 0 1 ${f1(cx-k2)} ${f1(cy+k2*ISO)})"><path d="M${f1(-R)} 0A${f1(R)} ${f1(R)} 0 0 0 ${f1(R)} 0" fill="none" stroke="#e5484d" stroke-width="1.4"/></g>`;return o};
 if(n.t==='scn'){const pz=s*.16;
  g=csh(s*.18,s*.18)+box(s*.16,s*.16,pz,0,['#e9845a','#c8643c','#a24d2c'],{top:`<ellipse cx="0" cy="0" rx="${s*.12}" ry="${s*.12}" fill="#6b4a2f"/>`})+
   `<path d="M0 ${-pz-s*.05}C${s*.02} ${-pz-s*.25} ${-s*.03} ${-pz-s*.35} 0 ${-pz-s*.5}" stroke="#2f8f5b" stroke-width="2.4" fill="none" stroke-linecap="round"/>`+
   `<path d="M0 ${-pz-s*.25}q${s*.14} ${-s*.04} ${s*.16} ${-s*.14}q${-s*.12} ${-s*.02} ${-s*.16} ${s*.14}z" fill="#5ec393" stroke="#1b2a22" stroke-width="1"/>`;
  const fy=-pz-s*.58;for(let i=0;i<6;i++){const a=i*Math.PI/3;g+=`<ellipse cx="${(Math.cos(a)*s*.09).toFixed(1)}" cy="${(fy+Math.sin(a)*s*.09).toFixed(1)}" rx="${s*.07}" ry="${s*.05}" transform="rotate(${i*60} ${(Math.cos(a)*s*.09).toFixed(1)} ${(fy+Math.sin(a)*s*.09).toFixed(1)})" fill="#ff8fa3" stroke="#1b2a22" stroke-width="1"/>`}
  g+=`<circle cx="0" cy="${fy}" r="${s*.055}" fill="#ffc233" stroke="#1b2a22" stroke-width="1"/>`;
  const sx=-s*.42,sy=-s*.72;g+=`<circle cx="${sx}" cy="${sy}" r="${s*.1}" fill="#ffc233" stroke="#1b2a22" stroke-width="1.2"/>`+[...Array(8)].map((_,i)=>{const a=i*Math.PI/4;return `<path d="M${(sx+Math.cos(a)*s*.14).toFixed(1)} ${(sy+Math.sin(a)*s*.14).toFixed(1)}L${(sx+Math.cos(a)*s*.2).toFixed(1)} ${(sy+Math.sin(a)*s*.2).toFixed(1)}" stroke="#f5a300" stroke-width="2" stroke-linecap="round"/>`}).join('');
  top=fy-s*.18;return {g,top}}
 if(n.t==='lens'){const r=s*.34,ry=r*ISO,h=s*.5;g=`<ellipse class="sh" cx="0" cy="${ry*.35}" rx="${r*1.12}" ry="${ry*.85}"/>`+
   `<path class="ol" d="M${-r} ${-h}V0A${r} ${ry} 0 0 0 ${r} 0V${-h}Z" fill="#2a3138"/>`;
  for(const f of [.25,.45,.62])g+=`<path d="M${-r} ${-h*f}A${r} ${ry} 0 0 0 ${r} ${-h*f}" fill="none" stroke="#5b6670" stroke-width="2.2"/>`;
  g+=`<path d="M${-r} ${-h*.82}A${r} ${ry} 0 0 0 ${r} ${-h*.82}" fill="none" stroke="#e5484d" stroke-width="1.6"/>`+
   `<ellipse class="ol" cx="0" cy="${-h}" rx="${r}" ry="${ry}" fill="#1b2128"/><ellipse cx="0" cy="${-h}" rx="${r*.82}" ry="${ry*.82}" fill="#3c82e0"/>`;
  const hx=[...Array(6)].map((_,i)=>{const a=i*Math.PI/3+Math.PI/6;return `${(Math.cos(a)*r*.38).toFixed(1)},${(-h+Math.sin(a)*r*.38*ISO).toFixed(1)}`}).join(' ');
  g+=`<polygon points="${hx}" fill="#0b1117" stroke="#9fc4f5" stroke-width="1"/>`+`<ellipse cx="${-r*.35}" cy="${-h-ry*.35}" rx="${r*.22}" ry="${ry*.14}" fill="#fff" opacity=".55" transform="rotate(-12 ${-r*.35} ${-h-ry*.35})"/>`;
  return {g,top:-h-ry}}
 if(n.t==='shut'){const U=s*.3,V=s*.24,Z=s*.3;let st='';for(let i=0;i<5;i++)st+=`<rect x="${-U*.8}" y="${-V*.8+i*V*.32}" width="${U*1.6}" height="${V*.26}" rx="1" fill="${i<2?'#3a4047':'#565f68'}"/>`;
  g=csh(U,V)+box(U,V,Z,0,DARK,{top:`<rect x="${-U*.86}" y="${-V*.86}" width="${U*1.72}" height="${V*1.72}" rx="2" fill="#15191c"/>`+st,rf:LED(V*.4,Z*.35,s*.022,'#e5484d')});return {g,top:-(U+V)*ISO-Z}}
 if(n.t==='sens'){const A=s*.36,L=s*.27;const C=['#e5484d','#2ebd6b','#2ebd6b','#3c82e0'];let px='';const k=4,c=2*L*.86/k;
  for(let j=0;j<k;j++)for(let i=0;i<k;i++)px+=`<rect x="${-L*.86+i*c+.6}" y="${-L*.86+j*c+.6}" width="${c-1.2}" height="${c-1.2}" fill="${C[(j%2)*2+(i%2)]}"/>`;
  g=csh(A,A)+box(A,A,s*.05,0,PCB)+box(L,L,s*.06,s*.05,['#e0b450','#c39433','#a27a25'],{top:`<rect x="${-L*.92}" y="${-L*.92}" width="${L*1.84}" height="${L*1.84}" fill="#11161b"/>`+px});return {g,top:-(A+A)*ISO-s*.11}}
 // mode dial on a top plate, with a small exposure-compensation knob
 if(n.t==='dial'){const U=s*.42,V=s*.3,Z=s*.07;g=csh(U,V)+box(U,V,Z,0,DARK,{rf:LED(V*.3,Z*.5,s*.018,'#2ee58a')});
  const knob=(u,v,r,h,inner)=>{const [x,y]=Pt(u,v,Z);let kn='';const ry=r*ISO;for(let i=0;i<16;i++){const xx=-r+(i+.5)*2*r/16,yy=ry*Math.sqrt(Math.max(0,1-(xx/r)**2));kn+=`M${f1(xx)} ${f1(-h+yy+h*.12)}V${f1(yy-h*.12)}`}
   return `<g transform="translate(${f1(x)} ${f1(y)})">`+CYL(r,h,0,'#3a4148','#2a3138',`<path d="${kn}" stroke="#5b6670" stroke-width="1.2"/>`)+inner(r,h,ry)+`</g>`};
  g+=knob(s*.18,-s*.1,s*.13,s*.08,(r,h,ry)=>TX(0,-h,s*.11,'#f4f7f9','±'));
  g+=knob(-s*.1,s*.04,s*.27,s*.13,(r,h,ry)=>{const md=['M','A','S','P'],sel=n.mode||'A';let o=`<ellipse cx="0" cy="${f1(-h)}" rx="${f1(r*.34)}" ry="${f1(ry*.34)}" fill="#3a4148" stroke="#15191c" stroke-width="1"/>`;
   md.forEach((m,i)=>{const a=(155-i*40)*Math.PI/180,x=Math.cos(a)*r*.68,y=-h+Math.sin(a)*ry*.68;o+=(m===sel?`<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(s*.062)}" fill="#2ee58a"/>`:'')+TX(x,y,s*.1,m===sel?'#0b1117':'#f4f7f9',m)});
   return o+`<path d="M0 ${f1(-h+ry*.98)}l${f1(-s*.03)} ${f1(s*.05)}h${f1(s*.06)}z" fill="#e5484d" stroke="#15191c" stroke-width=".8"/>`});
  top=-Z-s*.13-s*.27*ISO-s*.03;return {g,top}}
 // camera-back screen showing a histogram
 if(n.t==='hist'){const U=s*.34,V=s*.07,Z=s*.48,z0=s*.05,W=2*U;let hp=`M${f1(W*.12)} ${f1(Z*.8)}`;
  for(let i=0;i<=40;i++){const t=i/40,y=.62*Math.exp(-(((t-.42)/.17)**2))+.3*Math.exp(-(((t-.16)/.07)**2))+.12*Math.exp(-(((t-.75)/.08)**2));hp+=`L${f1(W*(.12+.76*t))} ${f1(Z*.8-Z*.58*y)}`}
  hp+=`L${f1(W*.88)} ${f1(Z*.8)}Z`;
  const lf=`<rect x="${f1(W*.05)}" y="${f1(Z*.07)}" width="${f1(W*.9)}" height="${f1(Z*.86)}" rx="3" fill="#0b1117"/>`+
   [.31,.5,.69].map(x=>`<path d="M${f1(W*x)} ${f1(Z*.16)}V${f1(Z*.8)}" stroke="#2a3a46" stroke-width="1"/>`).join('')+
   `<path d="${hp}" fill="#e9eef2" opacity=".92"/><path d="M${f1(W*.1)} ${f1(Z*.8)}H${f1(W*.9)}" stroke="#9fc4f5" stroke-width="1.2"/>`+
   `<path d="M${f1(W*.12)} ${f1(Z*.88)}h${f1(W*.18)}" stroke="#55616b" stroke-width="2.4"/><path d="M${f1(W*.7)} ${f1(Z*.88)}h${f1(W*.18)}" stroke="#f4f7f9" stroke-width="2.4"/>`;
  g=csh(U,V*2.2)+box(U*.9,V*2.4,z0,0,DARK)+box(U,V,Z,z0,DARK,{lf,rf:LED(V,Z*.15,s*.016,'#2ee58a')});top=-(U+V)*ISO-Z-z0;return {g,top}}
 // the resulting photo, printed and standing on a small wooden base
 if(n.t==='photo'){const U=s*.3,V=s*.04,Z=s*.54,z0=s*.04,W=2*U,x0=W*.08,y0=Z*.07,w=W*.84,h=Z*.68,yb=y0+h;
  const lf=`<rect x="${f1(x0)}" y="${f1(y0)}" width="${f1(w)}" height="${f1(h)}" fill="#8cc8f0"/><rect x="${f1(x0)}" y="${f1(y0+h*.45)}" width="${f1(w)}" height="${f1(h*.2)}" fill="#bfe0f5"/>`+
   `<circle cx="${f1(x0+w*.74)}" cy="${f1(y0+h*.28)}" r="${f1(h*.12)}" fill="#ffc233" stroke="#1b2a22" stroke-width=".9"/>`+
   `<path d="M${f1(x0)} ${f1(yb)}V${f1(y0+h*.62)}L${f1(x0+w*.3)} ${f1(y0+h*.3)}L${f1(x0+w*.52)} ${f1(y0+h*.6)}L${f1(x0+w*.66)} ${f1(y0+h*.48)}L${f1(x0+w)} ${f1(y0+h*.78)}V${f1(yb)}Z" fill="#2f8f5b" stroke="#1b2a22" stroke-width=".9"/>`+
   `<path d="M${f1(x0+w*.2)} ${f1(y0+h*.42)}L${f1(x0+w*.3)} ${f1(y0+h*.3)}L${f1(x0+w*.4)} ${f1(y0+h*.44)}L${f1(x0+w*.33)} ${f1(y0+h*.4)}L${f1(x0+w*.27)} ${f1(y0+h*.45)}Z" fill="#fff"/>`+
   `<path d="M${f1(x0)} ${f1(yb)}V${f1(y0+h*.86)}Q${f1(x0+w*.5)} ${f1(y0+h*.7)} ${f1(x0+w)} ${f1(y0+h*.88)}V${f1(yb)}Z" fill="#5ec393"/>`+
   `<rect x="${f1(x0)}" y="${f1(y0)}" width="${f1(w)}" height="${f1(h)}" fill="none" stroke="#1b2a22" stroke-width="1"/>`+
   `<path d="M${f1(x0+w*.05)} ${f1(Z*.86)}h${f1(w*.4)}" stroke="#c4ccd2" stroke-width="1.6" stroke-linecap="round"/>`;
  g=csh(U,V*3)+box(U*1.06,V*3,z0,0,['#d9a866','#b8864a','#956a36'])+box(U,V,Z,z0,['#ffffff','#f6f8fa','#c4ccd2'],{lf});top=-(U+V)*ISO-Z-z0;return {g,top}}
 // red sports car with optional speed lines
 if(n.t==='car'){const U=s*.36,V=s*.16,Z=s*.12,z0=s*.07,W=2*U;
  const lf=[.2,.8].map(x=>`<circle cx="${f1(W*x)}" cy="${f1(Z)}" r="${f1(z0*1.05)}" fill="#15191c" stroke="${OL}" stroke-width="1.2"/><circle cx="${f1(W*x)}" cy="${f1(Z)}" r="${f1(z0*.48)}" fill="#c4ccd2"/>`).join('')+
   `<path d="M${f1(W*.4)} ${f1(Z*.18)}V${f1(Z*.85)}" stroke="#a52d31" stroke-width="1"/><rect x="${f1(W*.46)}" y="${f1(Z*.3)}" width="${f1(W*.07)}" height="${f1(Z*.12)}" rx="1" fill="#15191c"/>`;
  const rf=`<rect x="${f1(2*V*.1)}" y="${f1(Z*.22)}" width="${f1(2*V*.2)}" height="${f1(Z*.28)}" rx="1.5" fill="#fff3b0" stroke="${OL}" stroke-width=".8"/><rect x="${f1(2*V*.7)}" y="${f1(Z*.22)}" width="${f1(2*V*.2)}" height="${f1(Z*.28)}" rx="1.5" fill="#fff3b0" stroke="${OL}" stroke-width=".8"/><rect x="${f1(2*V*.36)}" y="${f1(Z*.55)}" width="${f1(2*V*.28)}" height="${f1(Z*.2)}" rx="1" fill="#15191c"/>`;
  let sl='';if(n.speed!==false)for(const [v,z,l] of [[-V*.5,z0+Z*.5,.3],[V*.3,z0+Z*1.4,.22],[V*.9,z0+Z*.3,.26]]){const [a,b]=Pt(-U-s*.07,v,z),[c,d]=Pt(-U-s*(.07+l),v,z);sl+=`<path d="M${f1(a)} ${f1(b)}L${f1(c)} ${f1(d)}" stroke="#9ea9b2" stroke-width="2.2" stroke-linecap="round"/>`}
  const cu=U*.5,cv=V*.86,cz=Z*.95,[tx,ty]=Pt(-U*.12,0);
  const clf=`<path d="M${f1(2*cu*.08)} ${f1(cz*.2)}H${f1(2*cu*.46)}V${f1(cz*.8)}H${f1(2*cu*.08)}Z" fill="#9fd3f5" stroke="${OL}" stroke-width=".8"/><path d="M${f1(2*cu*.54)} ${f1(cz*.2)}H${f1(2*cu*.9)}V${f1(cz*.8)}H${f1(2*cu*.54)}Z" fill="#9fd3f5" stroke="${OL}" stroke-width=".8"/>`;
  const crf=`<rect x="${f1(2*cv*.1)}" y="${f1(cz*.15)}" width="${f1(2*cv*.8)}" height="${f1(cz*.7)}" rx="2" fill="#bfe4fa" stroke="${OL}" stroke-width=".8"/>`;
  g=csh(U,V)+sl+box(U,V,Z,z0,['#ef5b5f','#c93a3f','#a52d31'],{lf,rf})+`<g transform="translate(${f1(tx)} ${f1(ty)})">${box(cu,cv,cz,z0+Z,['#c93a3f','#f4f7f9','#d6dce1'],{lf:clf,rf:crf})}</g>`;
  top=ty-(cu+cv)*ISO-z0-Z-cz;return {g,top}}
 // camera body with a protruding lens
 if(n.t==='cam'){const U=s*.3,V=s*.16,Z=s*.3,W=2*U;
  const lf=`<rect x="${f1(W*.03)}" y="${f1(Z*.12)}" width="${f1(W*.2)}" height="${f1(Z*.82)}" rx="3" fill="#22272c"/>`+[.3,.45,.6,.75].map(y=>`<path d="M${f1(W*.06)} ${f1(Z*y)}h${f1(W*.14)}" stroke="#3a4148" stroke-width="1"/>`).join('')+LED(W*.88,Z*.18,s*.016,'#e5484d');
  const [hx,hy]=Pt(U*.1,0,Z),[bx,by]=Pt(-U*.62,V*.1,Z);
  g=csh(U,V*1.6)+box(U,V,Z,0,DARK,{lf,rf:`<rect x="${f1(2*V*.2)}" y="${f1(Z*.25)}" width="${f1(2*V*.6)}" height="${f1(Z*.45)}" rx="2" fill="#15191c"/>`})+
   `<g transform="translate(${f1(hx)} ${f1(hy)})">${box(U*.32,V*.75,Z*.28,0,['#3a4148','#30363c','#22272c'])}</g>`+
   `<g transform="translate(${f1(bx)} ${f1(by)})">${CYL(s*.045,s*.03,0,'#a52d31','#e5484d')}</g>`+
   LENS(Pt(U*.12,V,Z*.5),Z*.38,s*.14)+(n.chip?TX(Pt(U*.6,0,Z)[0],Pt(U*.6,0,Z)[1]-s*.01,s*.08,'#c4ccd2',n.chip):'');
  top=-(U+V)*ISO-Z-Z*.28-s*.02;return {g,top}}
 // tripod carrying a small camera
 if(n.t==='tri'){const H=s*.6,cu=s*.15,cv=s*.09,cz=s*.14;
  g=`<ellipse class="sh" cx="0" cy="${f1(s*.02)}" rx="${f1(s*.3)}" ry="${f1(s*.12)}"/>`+LEG(0,-H,s*.03,-s*.13,3.2)+LEG(0,-H,-s*.24,s*.03,3.2)+LEG(0,-H,s*.25,s*.05,3.2)+
   LEG(0,-H*.55,0,-H*.85,4,'#5b6670')+`<circle cx="0" cy="${f1(-H)}" r="${f1(s*.04)}" fill="#3a4148" stroke="${OL}" stroke-width="1.4"/>`+
   `<g transform="translate(0 ${f1(-H-s*.02)})">${box(cu,cv,cz,0,DARK)}${LENS(Pt(cu*.1,cv,cz*.5),cz*.36,s*.07,6)}</g>`+
   (n.chip?`<g transform="translate(${f1(s*.24)} ${f1(-H*.45)})"><rect x="${f1(-s*.1)}" y="${f1(-s*.06)}" width="${f1(s*.2)}" height="${f1(s*.12)}" rx="${f1(s*.03)}" fill="#2ee58a" stroke="${OL}" stroke-width="1.2"/>${TX(0,0,s*.08,'#0b1117',n.chip)}</g>`:'');
  top=-H-s*.02-(cu+cv)*ISO-cz;return {g,top}}
 // speedlight flash firing
 if(n.t==='flash'){const bu=s*.11,bv=s*.09,bz=s*.24,hu=s*.2,hv=s*.11,hz=s*.15,z1=s*.04+bz,W=2*hu;
  const lf=`<rect x="${f1(W*.07)}" y="${f1(hz*.14)}" width="${f1(W*.86)}" height="${f1(hz*.72)}" rx="2" fill="#fff7cc" stroke="#e0b450" stroke-width="1"/>`+[.3,.5,.7].map(x=>`<path d="M${f1(W*x)} ${f1(hz*.2)}V${f1(hz*.8)}" stroke="#f3d27a" stroke-width=".8"/>`).join('');
  const [cx,cy]=Pt(0,hv,z1+hz*.5);let ray='';if(n.fire!==false)for(let i=-2;i<=2;i++){const a=Math.atan2(ISO,-1)+i*.32,r0=s*.08,r1=s*(.2+(i%2?0:.06));ray+=`<path d="M${f1(cx+Math.cos(a)*r0)} ${f1(cy+Math.sin(a)*r0)}L${f1(cx+Math.cos(a)*r1)} ${f1(cy+Math.sin(a)*r1)}" stroke="#f5a300" stroke-width="2.2" stroke-linecap="round"/>`}
  g=csh(bu*1.4,bv*1.4)+box(bu*1.15,bv*1.15,s*.04,0,METAL)+box(bu,bv,bz,s*.04,DARK,{rf:`<rect x="${f1(2*bv*.15)}" y="${f1(bz*.2)}" width="${f1(2*bv*.7)}" height="${f1(bz*.32)}" rx="1.5" fill="#9fd3f5" stroke="#15191c" stroke-width=".8"/>`+LED(2*bv*.5,bz*.72,s*.018,'#e5484d')})+
   box(hu,hv,hz,z1,DARK,{lf})+`<ellipse cx="${f1(cx-s*.05)}" cy="${f1(cy+s*.03)}" rx="${f1(s*.2)}" ry="${f1(s*.1)}" fill="#fff3b0" opacity=".28"/>`+ray;
  top=-(hu+hv)*ISO-z1-hz;return {g,top}}
 // sun rising over a hill
 if(n.t==='sun'){const sy=-s*.5,r=s*.17,c=n.c||'#ffb020';let ry='';for(let i=0;i<12;i++){const a=i*Math.PI/6;ry+=`<path d="M${f1(Math.cos(a)*r*1.3)} ${f1(sy+Math.sin(a)*r*1.3)}L${f1(Math.cos(a)*r*1.75)} ${f1(sy+Math.sin(a)*r*1.75)}" stroke="#f5a300" stroke-width="2.4" stroke-linecap="round"/>`}
  g=`<ellipse class="sh" cx="0" cy="${f1(s*.03)}" rx="${f1(s*.4)}" ry="${f1(s*.14)}"/>`+ry+`<circle cx="0" cy="${f1(sy)}" r="${f1(r*1.12)}" fill="${c}" opacity=".3"/><circle class="ol" cx="0" cy="${f1(sy)}" r="${f1(r)}" fill="${c}"/><circle cx="${f1(-r*.3)}" cy="${f1(sy-r*.3)}" r="${f1(r*.35)}" fill="#ffe08a"/>`+
   `<path class="ol" d="M${f1(-s*.42)} ${f1(s*.02)}Q${f1(-s*.2)} ${f1(-s*.42)} ${f1(s*.06)} ${f1(-s*.22)}Q${f1(s*.26)} ${f1(-s*.36)} ${f1(s*.42)} ${f1(s*.02)}Z" fill="#5ec393"/>`+
   `<path d="M${f1(-s*.08)} ${f1(-s*.04)}Q${f1(s*.12)} ${f1(-s*.22)} ${f1(s*.36)} ${f1(-s*.02)}" fill="none" stroke="#2f8f5b" stroke-width="1.6" stroke-linecap="round"/>`;
  top=sy-r*1.75;return {g,top}}
 // softbox on a light stand
 if(n.t==='sbox'){const U=s*.27,V=s*.06,Z=s*.36,z0=s*.4,W=2*U;
  const [bx,by]=Pt(0,-V*2.4);
  const lf=`<rect x="${f1(W*.06)}" y="${f1(Z*.07)}" width="${f1(W*.88)}" height="${f1(Z*.86)}" rx="2" fill="#ffffff" stroke="#e3e8ec" stroke-width="1"/><rect x="${f1(W*.2)}" y="${f1(Z*.2)}" width="${f1(W*.6)}" height="${f1(Z*.6)}" rx="4" fill="#fff7d6" opacity=".9"/>`;
  g=STAND(z0*.95,2.8)+`<g transform="translate(${f1(bx)} ${f1(by)})">${box(U*.45,V*1.6,Z*.45,z0+Z*.27,DARK)}</g>`+box(U,V,Z,z0,['#3a4148','#f6f8fa','#22272c'],{lf})+
   `<ellipse cx="${f1(-V*2.4)}" cy="${f1(-z0-Z*.4)}" rx="${f1(s*.12)}" ry="${f1(s*.2)}" fill="#fff7d6" opacity=".25" transform="rotate(-30 ${f1(-V*2.4)} ${f1(-z0-Z*.4)})"/>`;
  top=-(U+V)*ISO-Z-z0;return {g,top}}
 // round reflector on a stand
 if(n.t==='refl'){const cy=-s*.58,rx=s*.28,ry=s*.2,c=n.c||'#f3c54a';
  g=STAND(s*.36,2.6)+`<g transform="rotate(-24 0 ${f1(cy)})"><ellipse cx="${f1(s*.02)}" cy="${f1(cy+s*.02)}" rx="${f1(rx)}" ry="${f1(ry)}" fill="#3a4148" class="ol"/><ellipse class="ol" cx="0" cy="${f1(cy)}" rx="${f1(rx)}" ry="${f1(ry)}" fill="${c}"/>`+
   `<ellipse cx="0" cy="${f1(cy)}" rx="${f1(rx*.8)}" ry="${f1(ry*.8)}" fill="none" stroke="#ffe08a" stroke-width="1.4"/><path d="M${f1(-rx*.55)} ${f1(cy-ry*.35)}Q${f1(-rx*.2)} ${f1(cy-ry*.75)} ${f1(rx*.3)} ${f1(cy-ry*.62)}" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".85"/></g>`;
  top=cy-ry*1.4;return {g,top}}
 // portrait subject (head and shoulders), lit from the left
 if(n.t==='face'){const hy=-s*.5,hr=s*.135,c=n.c||'#3c82e0';
  g=`<ellipse class="sh" cx="0" cy="${f1(s*.02)}" rx="${f1(s*.32)}" ry="${f1(s*.11)}"/>`+
   `<path class="ol" d="M${f1(-s*.3)} 0C${f1(-s*.3)} ${f1(-s*.22)} ${f1(-s*.18)} ${f1(-s*.3)} 0 ${f1(-s*.3)}C${f1(s*.18)} ${f1(-s*.3)} ${f1(s*.3)} ${f1(-s*.22)} ${f1(s*.3)} 0Z" fill="${c}"/>`+
   `<path d="M${f1(s*.04)} ${f1(-s*.29)}C${f1(s*.18)} ${f1(-s*.28)} ${f1(s*.29)} ${f1(-s*.2)} ${f1(s*.3)} 0H${f1(s*.06)}Z" fill="#000" opacity=".16"/>`+
   `<rect class="ol" x="${f1(-s*.05)}" y="${f1(hy+hr*.7)}" width="${f1(s*.1)}" height="${f1(s*.12)}" fill="#e8b48a"/><path d="M${f1(-s*.08)} ${f1(-s*.3)}L0 ${f1(-s*.22)}L${f1(s*.08)} ${f1(-s*.3)}" fill="#fff" stroke="${OL}" stroke-width="1.2"/>`+
   `<ellipse class="ol" cx="0" cy="${f1(hy)}" rx="${f1(hr)}" ry="${f1(hr*1.15)}" fill="#f2c29b"/>`+
   `<path d="M${f1(hr*.15)} ${f1(hy-hr*1.1)}A${f1(hr)} ${f1(hr*1.15)} 0 0 1 ${f1(hr*.15)} ${f1(hy+hr*1.12)}Q${f1(hr*.45)} ${f1(hy)} ${f1(hr*.15)} ${f1(hy-hr*1.1)}Z" fill="#c98a62" opacity=".45"/>`+
   `<path class="ol" d="M${f1(-hr*1.02)} ${f1(hy+hr*.1)}C${f1(-hr*1.15)} ${f1(hy-hr*1.5)} ${f1(hr*1.15)} ${f1(hy-hr*1.5)} ${f1(hr*1.02)} ${f1(hy+hr*.1)}C${f1(hr*.8)} ${f1(hy-hr*.6)} ${f1(-hr*.2)} ${f1(hy-hr*.75)} ${f1(-hr*1.02)} ${f1(hy+hr*.1)}Z" fill="#3a2a1f"/>`+
   `<circle cx="${f1(-hr*.38)}" cy="${f1(hy+hr*.1)}" r="${f1(s*.014)}" fill="#1b2a22"/><circle cx="${f1(hr*.38)}" cy="${f1(hy+hr*.1)}" r="${f1(s*.014)}" fill="#1b2a22"/>`+
   `<path d="M${f1(-hr*.3)} ${f1(hy+hr*.55)}Q0 ${f1(hy+hr*.8)} ${f1(hr*.3)} ${f1(hy+hr*.55)}" fill="none" stroke="#a5553a" stroke-width="1.4" stroke-linecap="round"/>`;
  g=`<g transform="scale(1.22)">${g}</g>`;top=(hy-hr*1.4)*1.22;return {g,top}}
 return null};
const SCALE=.82;
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
"""


EXPOSURE = r"""
const NODES={scene:{t:'scn',l:'피사체와 빛',e:'Scene + light',tile:'g',d:'흐린 날 공원의 친구. 이 장면의 빛이 사진의 재료가 된다.',de:'A friend in the park on a cloudy day. The light from this scene is what the photo is made of.'},lens:{t:'lens',l:'조리개',e:'Aperture',tile:'w',d:'렌즈 안의 구멍. 크게 열수록 빛이 많이 들어오고 배경이 흐려진다.',de:'The hole inside the lens. Opening it wider lets in more light and blurs the background.'},shutter:{t:'shut',l:'셔터',e:'Shutter speed',tile:'w',d:'빛을 받는 시간을 정한다. 두 배 오래 열면 빛도 두 배 들어온다.',de:'Sets how long light comes in. Twice as long means twice the light.'},sensor:{t:'sens',l:'센서 · ISO',e:'Sensor · ISO',tile:'v',d:'빛을 숫자로 바꾸는 판. ISO는 그 신호를 키워 밝게 하지만 잡음도 늘린다.',de:'Turns light into numbers. ISO boosts the signal for brightness, but adds noise.'},dial:{t:'dial',mode:'A',l:'모드 다이얼 · 노출계',e:'Mode dial + meter',tile:'a',d:'무엇을 내가 정할지 고르는 다이얼과, 장면의 빛을 재는 노출계.',de:'A dial to choose which settings you control, plus a meter that measures the scene’s light.'},photo:{t:'photo',l:'사진 결과',e:'Photo result',tile:'b',d:'세 설정이 만든 최종 사진. 너무 어둡거나 밝은지 여기서 보인다.',de:'The final photo from the three settings. You can see here if it is too dark or too bright.'},hist:{t:'hist',l:'히스토그램',e:'Histogram',tile:'m',d:'사진의 밝기 분포 그래프. 왼쪽은 어두운 곳, 오른쪽은 밝은 곳이다.',de:'A graph of the photo’s brightness. The left side is dark tones, the right side is bright.'}};
const LAND={scene:[0,.05],lens:[.3,.05],shutter:[.62,.05],sensor:[1,.3],dial:[.16,.95],hist:[.62,.98],photo:[1,.98]};
const PORT={scene:[.12,0],lens:[.88,0],shutter:[.88,.33],sensor:[.88,.66],dial:[.14,.42],hist:[.14,1],photo:[.88,1]};
const ZONES=[];
const ALL=[['scene','lens'],['lens','shutter'],['shutter','sensor'],['sensor','photo'],['photo','hist'],['dial','lens'],['dial','shutter'],['dial','sensor']];
const SHOW=['scene','lens','shutter','sensor','dial','photo','hist'];
const PIPE=[['scene','lens'],['lens','shutter'],['shutter','sensor'],['sensor','photo']];
const STEPS=[
{t:'밝기는 세 손잡이로 정한다',te:'Three knobs set the brightness',se:'Aperture, shutter speed and ISO together decide how bright the photo turns out.',s:'조리개, 셔터 속도, ISO. 이 세 가지가 함께 사진의 밝기를 정한다.',show:SHOW,e:act(...PIPE),m:['조리개 · 셔터 · ISO','f/5.6 · 1/250 s · ISO 100','알맞은 밝기','양동이에 물 받기'],
 ps:{lens:'f/5.6',shutter:'1/250 s',sensor:'ISO 100',photo:'Just right'},
 x:'노출은 사진이 받은 빛의 양, 곧 사진의 밝기를 말합니다. 밝기를 정하는 손잡이는 세 개입니다. 조리개(렌즈 안에서 빛이 지나는 구멍의 크기), 셔터 속도(그 구멍이 열려 있는 시간), ISO(받은 빛 신호를 키우는 정도)입니다. 흐린 날 공원에서 친구를 찍는다고 해 봅시다. 조리개는 f/5.6, 셔터는 1/250 s, ISO는 100으로 두면 알맞은 밝기의 사진이 나옵니다.',
 k:'양동이에 물을 받는 것과 같습니다. 수도꼭지를 얼마나 여는지가 조리개, 얼마나 오래 트는지가 셔터입니다. ISO는 라디오 볼륨처럼 신호를 키우는데, 잡음도 함께 커집니다.',xe:'Exposure is the amount of light a photo receives, in other words how bright it is. Three knobs set the brightness: the aperture (the size of the hole light passes through inside the lens), the shutter speed (how long that hole stays open) and ISO (how much the light signal is boosted). Say you are photographing a friend in the park on a cloudy day. Set the aperture to f/5.6, the shutter to 1/250 s and ISO to 100, and the photo comes out just right.',ke:'It is like filling a bucket with water. How far you open the tap is the aperture, and how long you run it is the shutter. ISO boosts the signal like a radio’s volume knob, but it makes the noise louder too.',
 f:[{n:['scene','Friend · cloudy park']},['scene','lens','Light'],{n:['lens','f/5.6']},['lens','shutter','Light'],{n:['shutter','1/250 s']},['shutter','sensor','Light','push'],{n:['sensor','ISO 100']},['sensor','photo','Image','ack'],{n:['photo','Just right']}]},
{t:'스톱: 빛을 두 배씩 센다',te:'Stops: counting light in doubles',se:'One stop means twice or half the light. Opening the aperture one stop doubles the brightness.',s:'1스톱은 빛이 두 배(또는 절반)가 되는 것. 조리개를 1스톱 열면 사진이 두 배 밝아진다.',show:SHOW,e:act(...PIPE),m:['조리개','f/5.6 → f/4','+1스톱 (빛 2배)','계단 한 칸'],
 ps:{lens:'f/4 · +1 stop',shutter:'1/250 s',sensor:'ISO 100',photo:'Too bright (2× light)'},
 x:'스톱은 빛의 양을 세는 단위입니다. 1스톱 밝게 하면 빛이 두 배가 되고, 1스톱 어둡게 하면 절반이 됩니다. 조리개를 f/5.6에서 f/4로 열면 구멍의 넓이가 두 배가 되어 1스톱 밝아집니다. 셔터와 ISO는 그대로 두었으니, 친구 사진은 두 배 밝게 나옵니다. 이번에는 조금 너무 밝습니다.',
 k:'f 뒤의 숫자는 작을수록 구멍이 큽니다. 셔터를 두 배 오래 열거나 ISO를 두 배로 올려도, 똑같이 1스톱 밝아집니다.',xe:'A stop is a unit for counting light. One stop brighter means twice the light; one stop darker means half. Opening the aperture from f/5.6 to f/4 doubles the hole’s area, so the photo gets one stop brighter. The shutter and ISO stay the same, so your friend’s photo comes out twice as bright. This time it is a little too bright.',ke:'The smaller the number after f, the bigger the hole. Leaving the shutter open twice as long or doubling ISO also makes it exactly one stop brighter.',
 f:[{n:['lens','f/5.6 → f/4']},['scene','lens','2× light'],['lens','shutter','2× light'],['shutter','sensor','+1 stop','push'],['sensor','photo','Image'],{n:['photo','Too bright']}]},
{t:'하나를 주고 하나를 받는다',te:'Trading one stop for another',se:'Speed up the shutter one stop to cancel the stop you gained, and the brightness is back to normal.',s:'조리개로 얻은 1스톱을 셔터에서 1스톱 덜어 내면 밝기는 처음과 같아진다.',show:SHOW,e:act(...PIPE),m:['조리개 ↔ 셔터','f/4 · 1/500 s','변화 없음 (±0)','시소'],
 ps:{lens:'f/4',shutter:'1/250 → 1/500 s',sensor:'ISO 100',photo:'Just right again'},
 x:'방금 사진은 조리개를 열어서 두 배 밝아졌습니다. 이번에는 셔터를 1/250 s에서 1/500 s로 빠르게 합니다. 빛을 받는 시간이 절반이 되니 1스톱 어두워집니다. 조리개로 얻은 1스톱과 셔터로 잃은 1스톱이 서로 맞바뀌어, 사진은 처음과 같은 밝기로 돌아옵니다.',
 k:'시소처럼 한쪽을 올리면 다른 쪽을 내려 균형을 맞춥니다. 밝기는 같아도 조리개를 연 사진은 배경이 더 흐리고, 빠른 셔터는 움직임을 더 잘 멈춥니다.',xe:'The last photo got twice as bright because you opened the aperture. Now speed up the shutter from 1/250 s to 1/500 s. The light time is halved, so it gets one stop darker. The stop gained from the aperture and the stop lost from the shutter cancel out, and the photo is back to its original brightness.',ke:'Like a seesaw, raise one side and lower the other to stay balanced. The brightness is the same, but the wider aperture blurs the background more, and the faster shutter freezes motion better.',
 f:[{n:['lens','f/4 (+1 stop)']},['scene','lens','2× light'],{n:['shutter','1/500 s (−1 stop)']},['lens','shutter','Half the time'],['shutter','sensor','Same light','push'],['sensor','photo','Image'],{n:['photo','Just right again']}]},
{t:'반쯤 맡기기: A · S · P · M 모드',te:'Camera modes: A, S, P and M',se:'In A mode you choose the aperture and the camera picks the shutter speed for you.',s:'A 모드에서는 내가 조리개를 정하고, 카메라가 셔터 속도를 맞춰 준다.',show:SHOW,e:act(['dial','lens'],['dial','shutter'],['dial','sensor']),m:['모드 다이얼','A 모드 · f/4 → 1/500 s','카메라가 맞춤','자동 변속기'],
 ps:{dial:'Mode A',lens:'f/4 (you)',shutter:'1/500 s (camera)',photo:'Just right'},
 x:'세 손잡이를 매번 다 맞추기는 번거롭습니다. 모드 다이얼은 무엇을 내가 정하고 무엇을 카메라에 맡길지 고르는 손잡이입니다. A(조리개 우선) 모드에서 조리개를 f/4로 정하면, 카메라가 빛을 재서 셔터를 1/500 s로 알아서 고릅니다. S(셔터 우선)는 반대로 셔터를 내가 정합니다. P(프로그램)는 둘 다 카메라가, M(수동)은 모두 내가 정합니다.',
 k:'자동차의 자동 변속기와 비슷합니다. 나는 가고 싶은 방향만 정하고, 기어는 차가 고릅니다. 배경 흐림이 중요하면 A, 움직임이 중요하면 S를 고르면 됩니다.',xe:'Setting all three knobs every time is a hassle. The mode dial lets you choose what you set yourself and what you leave to the camera. In A (aperture priority) mode, set the aperture to f/4 and the camera measures the light and picks 1/500 s for the shutter on its own. S (shutter priority) is the opposite: you set the shutter. In P (program) the camera sets both, and in M (manual) you set everything.',ke:'It is like an automatic gearbox in a car. You choose where to go, and the car picks the gear. Choose A when background blur matters and S when motion matters.',
 f:[{n:['dial','Mode A']},['dial','lens','f/4 (you)','push'],['lens','dial','Measure light','ack'],{n:['dial','Needs 1/500 s']},['dial','shutter','1/500 s (auto)','push'],['dial','sensor','ISO 100'],{n:['photo','Just right']}]},
{t:'측광: 카메라는 평균을 회색으로 본다',te:'Metering: the camera expects gray',se:'The meter tries to make the whole scene medium gray, so a bright sky behind your friend darkens the face.',s:'노출계는 장면 전체를 중간 밝기로 맞추려 해서, 밝은 하늘을 등진 얼굴은 어둡게 찍힌다.',show:SHOW,e:act(['scene','lens'],['dial','lens'],['dial','shutter'],['shutter','sensor'],['sensor','photo']),m:['노출계','셔터 1/1000 s로 바뀜','얼굴 −1스톱','평균 점수만 보는 심판'],
 ps:{scene:'Bright sky behind',dial:'Meter: too bright',shutter:'1/1000 s',photo:'Face too dark'},
 x:'카메라 안의 노출계(빛의 양을 재는 장치)는 장면 전체를 평균 내어 "중간 회색" 밝기에 맞추려 합니다. 이번엔 친구가 밝은 하늘 앞에 섰습니다. 노출계는 하늘 때문에 장면이 너무 밝다고 판단합니다. 그래서 셔터를 1/1000 s로 빠르게 줄입니다. 그 결과 하늘은 괜찮지만 친구 얼굴은 어둡게 나옵니다.',
 k:'반 평균 점수만 보고 모든 학생을 판단하는 심판과 같습니다. 하얀 눈밭이 칙칙한 회색으로, 검은 고양이가 잿빛으로 찍히는 것도 같은 이유입니다.',xe:'The light meter inside the camera (a device that measures light) averages the whole scene and tries to make it “middle gray.” This time your friend stands in front of a bright sky. The meter decides the scene is too bright because of the sky, so it speeds the shutter up to 1/1000 s. As a result the sky looks fine, but your friend’s face comes out dark.',ke:'It is like a judge who rates every student by the class average. It is also why white snow turns dull gray and a black cat turns ashy gray in photos.',
 f:[{n:['scene','Friend + bright sky']},['scene','lens','Lots of sky light'],['lens','dial','Measure','ack'],{n:['dial','Average: too bright']},['dial','shutter','1/1000 s','push'],['shutter','sensor','Less light'],['sensor','photo','Image'],{n:['photo','Face too dark']}]},
{t:'노출 보정: "조금 더 밝게"',te:'Exposure compensation (±EV)',se:'Dial in +1 EV and the camera shoots one stop brighter than its meter suggests.',s:'+1 EV를 주면 카메라는 노출계 판단보다 1스톱 밝게 찍는다.',show:SHOW,e:act(['dial','shutter'],['scene','lens'],['lens','shutter'],['shutter','sensor'],['sensor','photo']),m:['노출 보정 다이얼','+1 EV · 1/500 s','+1스톱 (빛 2배)','"조금 더 맵게" 주문'],
 ps:{dial:'+1 EV',shutter:'1/1000 → 1/500 s',photo:'Face looks right'},
 x:'노출 보정(EV)은 카메라에게 "네 판단보다 밝게(또는 어둡게) 찍어 줘"라고 알려 주는 다이얼입니다. +1 EV는 1스톱 밝게라는 뜻입니다. +1 EV를 주면 카메라는 조리개는 그대로 두고 셔터를 1/500 s로 늦춥니다. 빛이 두 배 들어와서, 친구 얼굴이 제 밝기로 나옵니다.',
 k:'식당에서 "조금 더 맵게"라고 주문하는 것과 같습니다. 요리는 주방(카메라)이 하고, 나는 방향만 알려 줍니다. 눈밭은 +로, 검은 배경 앞에서는 −로 보정합니다.',xe:'Exposure compensation (EV) is a dial that tells the camera, “Make it brighter (or darker) than you think.” +1 EV means one stop brighter. With +1 EV, the camera keeps the aperture and slows the shutter to 1/500 s. Twice the light comes in, and your friend’s face comes out at the right brightness.',ke:'It is like asking a restaurant to make your dish “a little spicier.” The kitchen (the camera) does the cooking; you just give the direction. Use + for snowy scenes and − in front of dark backgrounds.',
 f:[{n:['dial','+1 EV']},['dial','shutter','1/500 s','push'],['scene','lens','Light'],['lens','shutter','Light'],['shutter','sensor','2× light','push'],['sensor','photo','Image'],{n:['photo','Face looks right']}]},
{t:'히스토그램으로 확인한다',te:'Reading the histogram',se:'The histogram counts pixels from dark (left) to bright (right); a spike at the right edge means white, detail-free sky.',s:'히스토그램은 어두운 점(왼쪽)부터 밝은 점(오른쪽)까지 개수를 센 그래프다.',show:SHOW,e:act(['dial','shutter'],['shutter','sensor'],['sensor','photo'],['photo','hist']),m:['히스토그램','+1 → +0.7 EV','하얀 하늘을 지킴','시험 점수 분포표'],
 ps:{hist:'Clear of right edge',dial:'+0.7 EV',photo:'Face + clouds kept'},
 x:'히스토그램은 사진의 밝기 분포를 보여 주는 그래프입니다. 왼쪽은 어두운 부분, 오른쪽은 밝은 부분입니다. 높이는 그 밝기를 가진 화소(사진을 이루는 작은 점)의 개수입니다. 그래프가 오른쪽 벽에 붙어 솟았다면, 하늘 일부가 새하얗게 날아가 구름이 사라졌다는 뜻입니다. 보정을 +0.7 EV로 살짝 줄이면 그래프가 벽에서 떨어지고, 얼굴과 구름이 모두 남습니다.',
 k:'시험 점수 분포표처럼 "몇 개의 점이 얼마나 밝은지"를 보는 그림입니다. 하얗게 날아간 부분은 나중에 고칠 수 없으니, 오른쪽 벽에 닿기 직전까지만 밝게 찍습니다.',xe:'A histogram is a graph of how brightness is spread across the photo. The left side is dark areas and the right side is bright areas. The height shows how many pixels (the tiny dots that make up a photo) have that brightness. If the graph piles up against the right wall, part of the sky has blown out to pure white and the clouds are gone. Dial the compensation back slightly to +0.7 EV and the graph pulls away from the wall, keeping both the face and the clouds.',ke:'Like a chart of test scores, it shows “how many dots are how bright.” Blown-out white cannot be fixed later, so expose only as bright as just before the graph touches the right wall.',
 f:[['sensor','photo','Image'],['photo','hist','Count pixels'],{n:['hist','Spike at right edge']},{n:['photo','Sky: pure white']},['dial','shutter','+0.7 EV','push'],['shutter','sensor','Light'],['sensor','photo','Image'],['photo','hist','Count again'],{n:['hist','Fits inside']}]}];
const MLAB=['조절하는 것','설정 값','밝기 변화','비유'];
"""

MOTION = r"""
const NODES={flash:{t:'flash',l:'플래시',e:'Flash',tile:'a',d:'순간적으로 강한 빛을 내는 장치. 아주 짧은 빛으로 움직임을 멈춘다.',de:'A burst of strong light. Its very short flash freezes motion.'},car:{t:'car',l:'달리는 자동차',e:'Moving car',tile:'g',d:'시속 60 km로 지나가는 차. 셔터가 열린 동안 움직이면 번져 찍힌다.',de:'A car passing at 60 km/h. If it moves while the shutter is open, it smears.'},steady:{t:'tri',chip:'IS',l:'삼각대 · 손떨림 보정',e:'Tripod + stabilizer',tile:'m',d:'카메라 흔들림을 막는 받침대와 보정 장치. 느린 셔터에서도 선명하게 한다.',de:'A tripod and stabilizer that stop camera shake, keeping slow shutter shots sharp.'},cam:{t:'cam',l:'카메라와 렌즈',e:'Camera + lens',tile:'w',d:'차를 향해 겨눈 카메라와 렌즈. 따라 돌리면 패닝 사진이 된다.',de:'The camera and lens aimed at the car. Swinging it along with the car makes a panning shot.'},shutter:{t:'shut',l:'셔터',e:'Shutter',tile:'w',d:'빛을 받는 시간을 정한다. 빠르면 멈추고, 느리면 움직임이 흐른다.',de:'Sets the exposure time. Fast freezes motion; slow lets it blur.'},sensor:{t:'sens',l:'센서',e:'Sensor',tile:'v',d:'빛을 받아 기록하는 판. 전자 셔터는 이 판을 위에서 아래로 줄줄이 읽는다.',de:'Records the light. An electronic shutter reads it line by line from top to bottom.'},photo:{t:'photo',l:'사진 결과',e:'Photo result',tile:'b',d:'셔터 속도와 움직임이 만든 최종 사진. 선명한지 번졌는지 보인다.',de:'The final photo from shutter speed and motion. Shows whether it is sharp or blurred.'}};
const LAND={flash:[0,.05],car:[0,.95],steady:[.33,.05],cam:[.33,.95],shutter:[.66,.95],sensor:[1,.5],photo:[.68,.05]};
const PORT={flash:[.12,0],steady:[.88,0],car:[.12,.34],cam:[.88,.34],shutter:[.88,.68],sensor:[.12,.68],photo:[.5,1]};
const ZONES=[];
const ALL=[['flash','car'],['car','cam'],['steady','cam'],['cam','shutter'],['shutter','sensor'],['sensor','photo']];
const SHOW=['flash','car','steady','cam','shutter','sensor','photo'];
const PIPE=[['car','cam'],['cam','shutter'],['shutter','sensor'],['sensor','photo']];
const STEPS=[
{t:'셔터가 열린 동안의 움직임이 찍힌다',te:'Blur = speed × shutter time',se:'Whatever moves while the shutter is open is smeared across the photo.',s:'셔터가 열려 있는 동안 차가 움직인 만큼 사진에 번져 찍힌다.',show:SHOW,e:act(...PIPE),m:['달리는 자동차','1/100 s','17 cm 번짐','붓으로 쓱 그은 선'],
 ps:{car:'60 km/h',shutter:'1/100 s',photo:'Car smeared'},
 x:'셔터 속도는 셔터가 열려 있는 시간입니다. 사진은 그 시간 동안 들어온 빛을 모두 겹쳐 담습니다. 시속 60 km로 달리는 차는 1초에 약 17 m를 갑니다. 셔터를 1/100 s 동안 열면 그사이 차가 17 cm 움직입니다. 그래서 사진 속 차가 옆으로 길게 번집니다.',
 k:'붓을 종이에 댄 채 손을 움직이면 선이 길게 그어지는 것과 같습니다. 셔터가 오래 열릴수록, 차가 빠를수록 선이 길어집니다.',xe:'Shutter speed is how long the shutter stays open, and the photo stacks up all the light that comes in during that time. A car going 60 km/h travels about 17 m every second. With the shutter open for 1/100 s, the car moves 17 cm in that time. That is why the car smears sideways into a long streak in the photo.',ke:'It is like moving your hand while the brush stays on the paper: you draw a long line. The longer the shutter is open and the faster the car, the longer the line.',
 f:[{n:['car','60 km/h']},['car','cam','Light'],['cam','shutter','Light'],{n:['shutter','Open 1/100 s']},['shutter','sensor','Moving image','push'],{n:['sensor','Car moved 17 cm']},['sensor','photo','Image'],{n:['photo','Car smeared']}]},
{t:'빠른 셔터로 순간을 멈춘다',te:'Freezing action with a fast shutter',se:'At 1/2000 s the car barely moves, so it looks frozen; open the aperture and raise ISO to keep it bright.',s:'1/2000 s면 차가 거의 움직이지 못해 멈춘 듯 찍힌다. 대신 빛이 줄어 밝기를 보충한다.',show:SHOW,e:act(...PIPE),m:['달리는 자동차','1/2000 s · f/2.8 · ISO 800','1 cm도 안 움직임','눈 깜빡할 새'],
 ps:{cam:'f/2.8',shutter:'1/2000 s',sensor:'ISO 800',photo:'Car frozen, sharp'},
 x:'같은 차를 셔터 1/2000 s로 찍어 봅니다. 그 짧은 사이에 차는 1 cm도 움직이지 못해, 멈춘 것처럼 선명하게 찍힙니다. 대신 빛을 받는 시간이 1/20로 줄어 사진이 아주 어두워집니다. 그래서 조리개를 f/2.8로 활짝 열어 빛을 더 받습니다. 그래도 모자란 밝기는 ISO를 800으로 올려 채웁니다.',
 k:'눈을 깜빡하는 아주 짧은 순간에 본 장면만 남기는 것과 같습니다. 운동 경기나 날아가는 새는 1/1000 s보다 빠르게 찍는 것이 기본입니다.',xe:'Now shoot the same car at 1/2000 s. In that tiny moment the car moves less than 1 cm, so it comes out sharp, as if frozen. But the light time drops to 1/20, so the photo becomes very dark. So you open the aperture all the way to f/2.8 to take in more light. Any brightness still missing is made up by raising ISO to 800.',ke:'It is like keeping only what you saw in the blink of an eye. For sports or birds in flight, shooting faster than 1/1000 s is the basic rule.',
 f:[{n:['shutter','1/2000 s']},{n:['cam','Open to f/2.8']},['car','cam','Light'],['cam','shutter','Light'],['shutter','sensor','Short burst','push'],{n:['sensor','ISO 800 boost']},['sensor','photo','Image'],{n:['photo','Car frozen, sharp']}]},
{t:'일부러 흐르게: 삼각대와 느린 셔터',te:'Blur on purpose with a tripod',se:'On a tripod at 1/4 s, the road stays sharp and only the moving car flows.',s:'삼각대에 고정하고 1/4 s로 찍으면 도로는 선명하고 달리는 차만 흐른다.',show:SHOW,e:act(['steady','cam'],...PIPE),m:['같은 도로의 자동차','1/4 s · 삼각대','차만 흐름','붓으로 쓸어 그리기'],
 ps:{car:'Dusk · same road',steady:'Tripod: locked',shutter:'1/4 s',photo:'Road sharp, car flows'},
 x:'흐림을 일부러 쓰기도 합니다. 해 질 무렵 같은 도로에서 카메라를 삼각대(다리 셋 달린 받침대)에 고정합니다. 그리고 셔터를 1/4 s 동안 엽니다. 카메라가 꼼짝하지 않으니 도로와 나무는 선명합니다. 움직이는 차만 길게 흘러, 사진에 속도감이 생깁니다.',
 k:'붓으로 쓸어 그리듯 움직이는 것만 흐르게 하는 기법입니다. 폭포를 이렇게 찍으면 물줄기가 비단처럼 부드럽게 이어집니다.',xe:'Sometimes you want blur on purpose. At dusk on the same road, fix the camera on a tripod (a three-legged stand). Then open the shutter for 1/4 s. Because the camera does not move at all, the road and trees stay sharp. Only the moving cars stream into long trails, giving the photo a sense of speed.',ke:'This technique blurs only what moves, like sweeping a brush. Shoot a waterfall this way and the water flows smoothly like silk.',
 f:[{n:['car','Dusk, same road']},{n:['steady','Tripod + 2 s timer']},['steady','cam','Hold still','beat'],['car','cam','Light'],['cam','shutter','Light'],{n:['shutter','Open 1/4 s']},['shutter','sensor','Long exposure','push'],['sensor','photo','Image'],{n:['photo','Road sharp, car flows']}]},
{t:'손떨림을 막는 법',te:'Camera shake and stabilization',se:'Handheld, shoot faster than 1/focal length; stabilization lets you go much slower for still subjects.',s:'손으로 들 땐 셔터를 1/초점거리보다 빠르게. 손떨림 보정을 켜면 더 느려도 된다.',show:SHOW,e:act(['steady','cam'],['cam','shutter'],['shutter','sensor'],['sensor','photo']),m:['손에 든 카메라','200 mm · 1/15 s','IS로 흔들림 상쇄','흔들리는 배 위의 물컵'],
 ps:{cam:'200 mm · handheld',steady:'IS on',shutter:'1/15 s',photo:'Parked car sharp'},
 x:'이번엔 삼각대 없이, 망원 렌즈로 주차된 차를 손에 들고 찍습니다. 손은 숨 쉬고 맥박이 뛰는 것만으로도 조금씩 흔들립니다. 경험 법칙은 "셔터를 1/초점거리(렌즈가 얼마나 당겨 보이는지 나타내는 mm 숫자)보다 빠르게"입니다. 200 mm 렌즈라면 1/200 s보다 빨라야 합니다. 손떨림 보정(IS, 흔들림 반대로 렌즈나 센서를 움직이는 장치)을 켜면 1/15 s로도 선명하게 찍힙니다.',
 k:'흔들리는 배 위에서 물컵을 손목으로 맞춰 쏟아지지 않게 하는 것과 같습니다. 다만 보정은 카메라 흔들림만 잡고, 차가 움직여 생기는 번짐은 막지 못합니다.',xe:'This time, with no tripod, you hand-hold a telephoto lens to shoot a parked car. Your hands shake a little just from breathing and your heartbeat. The rule of thumb is “use a shutter faster than 1/focal length” (the mm number that shows how much the lens zooms in). With a 200 mm lens, that means faster than 1/200 s. Turn on image stabilization (IS, which moves the lens or sensor against the shake) and even 1/15 s comes out sharp.',ke:'It is like tilting your wrist to keep a glass of water from spilling on a rocking boat. But stabilization only fixes camera shake. It cannot stop the blur from a moving car.',
 f:[{n:['car','Parked']},{n:['cam','200 mm handheld']},{n:['shutter','Rule: ≥ 1/200 s']},['steady','cam','Gyro senses shake','beat'],{n:['steady','Sensor shifts back']},['cam','shutter','Steady image'],{n:['shutter','1/15 s']},['shutter','sensor','Light','push'],['sensor','photo','Image'],{n:['photo','Sharp']}]},
{t:'패닝: 차를 따라 돌며 찍는다',te:'Panning with a moving car',se:'Swing the camera with the car at 1/30 s: the car stays sharp and the background streaks.',s:'1/30 s로 차를 따라 카메라를 돌리면 차는 선명하고 배경은 줄무늬처럼 흐른다.',show:SHOW,e:act(...PIPE),m:['지나가는 자동차','1/30 s · 패닝','배경만 흐름','나란히 달리는 기차'],
 ps:{car:'60 km/h',cam:'Swing with the car',shutter:'1/30 s',photo:'Sharp car, streaky bg'},
 x:'패닝은 지나가는 차를 카메라로 따라 돌리며 찍는 방법입니다. 차를 화면의 같은 자리에 둔 채 허리를 돌리면서, 1/30 s로 셔터를 누릅니다. 카메라가 차와 같이 움직이니 차는 센서 위에서 거의 멈춰 있습니다. 대신 가만히 있던 배경이 가로줄처럼 흐릅니다. 그래서 차는 선명한데 속도감은 아주 크게 느껴집니다.',
 k:'달리는 기차 안에서 나란히 달리는 옆 기차를 보면, 그 기차는 멈춘 듯하고 뒤 풍경만 휙휙 흐르는 것과 같습니다.',xe:'Panning means swinging the camera to follow a passing car as you shoot. Keep the car in the same spot in the frame, turn at the waist, and press the shutter at 1/30 s. Because the camera moves with the car, the car barely moves on the sensor. Instead, the still background streaks into horizontal lines. So the car is sharp, yet the sense of speed feels huge.',ke:'It is like looking out of a moving train at another train running alongside: that train seems still, while the scenery behind it whooshes past.',
 f:[{n:['car','Passing →']},{n:['cam','Swing with the car']},['car','cam','Car stays put'],['cam','shutter','Light'],{n:['shutter','1/30 s']},['shutter','sensor','Car still, bg moves','push'],['sensor','photo','Image'],{n:['photo','Sharp car, streaky bg']}]},
{t:'롤링 셔터: 차가 기울어 찍힌다',te:'Rolling shutter skew',se:'An electronic shutter reads the sensor row by row, so a fast car has moved by the time the bottom rows are read.',s:'전자 셔터는 센서를 한 줄씩 차례로 읽어서, 빠른 차는 비스듬히 기울어 찍힌다.',show:SHOW,e:act(...PIPE),m:['지나가는 자동차','전자 셔터 · 연사','줄마다 시간 차','한 줄씩 읽는 스캐너'],
 ps:{shutter:'E-shutter · burst',sensor:'Rows read top→bottom',photo:'Car leans (skew)'},
 x:'연사는 셔터를 누르는 동안 1초에 수십 장씩 계속 찍는 기능입니다. 연사에 많이 쓰는 조용한 전자 셔터는 센서를 맨 위 줄부터 아래 줄까지 차례로 읽습니다. 다 읽는 데 약 1/60 s가 걸리고, 그사이 빠른 차는 앞으로 나아갑니다. 그래서 아래 줄일수록 차가 더 앞에 찍힙니다. 결국 바퀴와 차체가 비스듬히 기울어 보입니다.',
 k:'한 줄씩 읽는 스캐너 위에서 종이를 옆으로 끌면 글씨가 기울어지는 것과 같습니다. 센서 전체를 한 번에 읽는 "글로벌 셔터" 카메라는 이런 기울어짐이 없습니다.',xe:'Burst mode keeps shooting dozens of frames per second while you hold the shutter button. The quiet electronic shutter often used for bursts reads the sensor line by line, from the top row to the bottom. Reading it all takes about 1/60 s, and a fast car moves forward in that time. So the lower the row, the further ahead the car appears. In the end, the wheels and body look slanted.',ke:'It is like dragging paper sideways on a scanner that reads one line at a time: the text comes out slanted. “Global shutter” cameras, which read the whole sensor at once, do not have this slant.',
 f:[{n:['shutter','Burst · e-shutter']},['car','cam','Light'],['cam','shutter','Light'],['shutter','sensor','Frame','push'],{n:['sensor','Row 1 … row 4000']},{n:['car','Moved during readout']},['sensor','photo','Image'],{n:['photo','Car leans (skew)']}]},
{t:'플래시로 움직임을 얼린다',te:'Flash freezes motion',se:'In the dark, the tiny flash pulse, not the shutter, sets how long the light lasts.',s:'어두운 곳에서는 셔터가 아니라 아주 짧은 플래시 빛이 실제로 찍히는 시간을 정한다.',show:SHOW,e:act(['flash','car'],...PIPE),m:['밤에 지나가는 차','1/200 s · 플래시','빛은 1/10,000 s','번개 치는 순간'],
 ps:{car:'Night · slow pass',flash:'Pulse 1/10,000 s',shutter:'1/200 s · dark',photo:'Car frozen by flash'},
 x:'해가 진 어두운 길에서, 가까이 천천히 지나가는 차를 셔터 1/200 s로 찍습니다. 주변이 어두워서 셔터가 열려 있어도 빛은 거의 들어오지 않습니다. 이때 플래시가 터지면 사진의 빛은 거의 다 플래시에서 옵니다. 플래시 빛은 약 1/10,000 s 만에 꺼집니다. 그래서 차가 그 아주 짧은 순간의 모습으로 멈춰 찍힙니다.',
 k:'캄캄한 밤에 번개가 번쩍하면 빗방울이 공중에 멈춘 듯 보이는 것과 같습니다. 플래시 세기를 낮출수록 빛이 더 짧아져 더 잘 멈춥니다.',xe:'On a dark street after sunset, you shoot a car passing slowly up close at 1/200 s. Because it is dark, almost no light comes in even while the shutter is open. When the flash fires, nearly all the light in the photo comes from the flash. The flash goes out in about 1/10,000 s. So the car is frozen at that tiny instant.',ke:'It is like a lightning flash on a pitch-dark night making raindrops look frozen in the air. The lower the flash power, the shorter the burst, and the better it freezes motion.',
 f:[{n:['car','Night, slow pass']},{n:['shutter','Open 1/200 s']},['flash','car','Flash 1/10,000 s','push'],['car','cam','Short burst of light'],['cam','shutter','Light'],['shutter','sensor','Light','push'],['sensor','photo','Image'],{n:['photo','Car frozen by flash']}]}];
const MLAB=['주인공','셔터 속도','움직임 표현','비유'];
"""

LIGHTING = r"""
const NODES={sun:{t:'sun',l:'해',e:'Sun',tile:'a',d:'가장 큰 광원. 시간과 방향에 따라 빛이 딱딱하거나 따뜻해진다.',de:'The biggest light source. Time of day and direction make its light hard or warm.'},refl:{t:'refl',l:'반사판',e:'Reflector',tile:'a',d:'빛을 튕겨 그늘진 얼굴로 돌려보내는 둥근 판.',de:'A round panel that bounces light back into a shaded face.'},subj:{t:'face',l:'인물',e:'Friend',tile:'g',d:'사진에 담을 친구의 얼굴. 빛의 방향과 크기에 따라 모습이 바뀐다.',de:'Your friend’s face. It looks different depending on the light’s direction and size.'},sbox:{t:'sbox',l:'소프트박스',e:'Softbox',tile:'w',d:'빛을 넓은 흰 천으로 퍼뜨려 그림자를 부드럽게 하는 조명 상자.',de:'A light box that spreads light through wide white fabric to soften shadows.'},flash:{t:'flash',l:'외장 플래시',e:'Flash',tile:'m',d:'카메라에서 떼어 원하는 방향에서 터뜨리는 플래시.',de:'A flash used away from the camera so you can choose the light’s direction.'},cam:{t:'cam',l:'카메라',e:'Camera',tile:'w',d:'빛을 받아 사진을 찍는 카메라. 플래시와 함께 셔터 속도를 맞춘다.',de:'The camera taking the shot. Its shutter speed must work with the flash.'},photo:{t:'photo',l:'사진 결과',e:'Photo result',tile:'b',d:'빛의 방향, 크기, 거리가 만든 최종 인물 사진.',de:'The final portrait shaped by the light’s direction, size and distance.'}};
const LAND={sun:[0,.05],refl:[0,.95],subj:[.34,.6],sbox:[.38,0],flash:[.7,0],cam:[.7,.95],photo:[1,.48]};
const PORT={sun:[.12,0],sbox:[.88,0],subj:[.46,.38],flash:[.88,.56],refl:[.12,.68],cam:[.88,1],photo:[.22,1]};
const ZONES=[];
const ALL=[['sun','subj'],['sun','refl'],['refl','subj'],['sbox','subj'],['flash','sbox'],['cam','flash'],['subj','cam'],['cam','photo']];
const SHOW=['sun','refl','subj','sbox','flash','cam','photo'];
const STEPS=[
{t:'빛의 방향이 얼굴을 바꾼다',te:'Direction of light',se:'Front light flattens the face, side light shows its shape, and back light outlines the hair.',s:'정면에서 오는 빛은 납작하게, 옆에서 오는 빛은 입체적으로, 뒤에서 오는 빛은 윤곽을 빛나게 한다.',show:SHOW,e:act(['sun','subj'],['subj','cam'],['cam','photo']),m:['해','옆에서 90°','입체감이 강함','손전등으로 비춘 조각상'],
 ps:{sun:'Side light',subj:'Half the face shaded',photo:'Strong 3D shape'},
 x:'같은 친구 얼굴도 빛이 오는 방향에 따라 달라 보입니다. 정면광(카메라 쪽에서 오는 빛)은 그림자가 거의 없어서 얼굴이 납작해 보입니다. 측광(옆에서 오는 빛)은 얼굴 절반에 그림자를 만들어 코와 볼의 굴곡이 살아납니다. 역광(뒤에서 오는 빛)은 머리카락 테두리를 빛나게 하지만, 얼굴은 어두워집니다.',
 k:'어두운 방에서 손전등으로 조각상을 비춰 보면, 옆에서 비출 때 모양이 가장 또렷합니다. 인물 사진은 정면과 옆의 중간인 45° 방향을 가장 많이 씁니다.',xe:'The same friend’s face looks different depending on where the light comes from. Front light (from the camera’s side) casts almost no shadows, so the face looks flat. Side light casts a shadow over half the face and brings out the shape of the nose and cheeks. Back light (from behind) makes a glowing rim around the hair, but the face gets dark.',ke:'Shine a flashlight on a statue in a dark room and its shape is clearest when lit from the side. Portraits most often use light at 45°, halfway between front and side.',
 f:[{n:['sun','From the side']},['sun','subj','Light from the side','push'],{n:['subj','Half in shadow']},['subj','cam','Light'],['cam','photo','Image'],{n:['photo','Strong 3D shape']}]},
{t:'딱딱한 빛과 부드러운 빛',te:'Hard light vs soft light',se:'A light that looks small from the subject makes crisp shadows; a big, close light makes soft ones.',s:'피사체에서 볼 때 광원이 작으면 그림자가 또렷하고, 크면 부드럽다.',show:SHOW,e:act(['sun','subj'],['sbox','subj'],['subj','cam'],['cam','photo']),m:['해 · 소프트박스','소프트박스 1 m 앞','그림자 경계가 부드러움','맨 전구 vs 갓 씌운 등'],
 ps:{sun:'Noon: hard light',sbox:'Big + close: soft',photo:'Soft shadow edges'},
 x:'딱딱한 빛은 그림자 경계가 칼로 자른 듯 또렷한 빛이고, 부드러운 빛은 경계가 흐릿하게 번지는 빛입니다. 이 차이는 피사체에서 본 광원의 크기로 정해집니다. 한낮의 해는 너무 멀어서 하늘의 작은 점처럼 보이고, 친구 코 밑에 진한 그림자를 만듭니다. 소프트박스(빛을 넓은 흰 천으로 퍼뜨리는 조명 상자)를 1 m 앞에 두면, 빛이 얼굴을 감싸 그림자가 부드러워집니다.',
 k:'맨 전구와 갓을 씌운 스탠드의 차이입니다. 흐린 날에는 구름 낀 하늘 전체가 커다란 소프트박스가 되어 얼굴이 곱게 찍힙니다.',xe:'Hard light makes shadows with sharp, knife-cut edges; soft light makes shadows with fuzzy, blended edges. The difference comes from how big the light source looks from the subject. The midday sun is so far away it looks like a small dot in the sky, and it casts a dark shadow under your friend’s nose. Put a softbox (a light box that spreads light through wide white fabric) 1 m away and the light wraps around the face, softening the shadows.',ke:'It is the difference between a bare bulb and a lamp with a shade. On a cloudy day the whole overcast sky becomes one giant softbox, and faces look smooth.',
 f:[{n:['sun','Small dot in the sky']},['sun','subj','Hard light'],{n:['subj','Crisp shadows']},{n:['sbox','Big source, close']},['sbox','subj','Soft light','push'],{n:['subj','Soft shadows']},['subj','cam','Light'],['cam','photo','Image'],{n:['photo','Soft shadow edges']}]},
{t:'골든 아워: 해가 낮을 때',te:'Golden hour',se:'Just after sunrise and before sunset, low sunlight is warm, soft and comes from the side.',s:'해 뜬 직후와 해 지기 전, 낮게 깔린 햇빛은 따뜻하고 부드럽다.',show:SHOW,e:act(['sun','subj'],['subj','cam'],['cam','photo']),m:['낮게 뜬 해','해 지기 1시간 전','따뜻하고 부드러움','모닥불 빛'],
 ps:{sun:'Golden hour · low',subj:'Warm side glow',photo:'Warm, long shadows'},
 x:'골든 아워는 해 뜬 직후와 해 지기 전, 각각 1시간쯤의 시간입니다. 해가 낮게 뜨면 햇빛이 두꺼운 공기층을 비스듬히 지나옵니다. 그동안 푸른빛은 흩어지고 붉은빛이 남아, 빛이 따뜻한 주황색이 됩니다. 빛이 옆에서 낮게 들어오니 친구 얼굴에 부드러운 입체감과 긴 그림자가 생깁니다.',
 k:'모닥불 앞에 앉은 얼굴처럼 따뜻하게 보입니다. 같은 장소라도 정오보다 이 시간에 훨씬 좋은 사진이 나옵니다.',xe:'Golden hour is the hour or so just after sunrise and just before sunset. When the sun is low, sunlight travels at an angle through a thick layer of air. Along the way the blue light scatters away and the red stays, so the light turns a warm orange. Because it comes in low from the side, your friend’s face gets soft depth and long shadows.',ke:'Faces look warm, like sitting in front of a campfire. Even in the same place, this time of day gives much better photos than noon.',
 f:[{n:['sun','Low, near the horizon']},['sun','subj','Warm, soft light','push'],{n:['subj','Warm glow']},['subj','cam','Light'],['cam','photo','Image'],{n:['photo','Warm, long shadows']}]},
{t:'반사판으로 그림자를 채운다',te:'Fill shadows with a reflector',se:'A reflector bounces sunlight back into the shaded face of a backlit subject.',s:'반사판은 햇빛을 그늘진 얼굴 쪽으로 되돌려 보낸다.',show:SHOW,e:act(['sun','subj'],['sun','refl'],['refl','subj'],['subj','cam'],['cam','photo']),m:['반사판','얼굴 앞 1 m','그늘이 밝아짐','거울로 햇빛 비추기'],
 ps:{sun:'Behind: rim glow',refl:'Bounces light back',photo:'Face lit, hair glows'},
 x:'이번엔 해를 친구 뒤에 둡니다. 머리카락은 반짝이지만 얼굴은 그늘이 져서 어둡습니다. 반사판(빛을 튕겨 보내는 둥근 판)을 얼굴 앞 1 m쯤에서 기울이면, 햇빛이 그늘진 얼굴로 되돌아갑니다. 금색 판은 따뜻한 빛을, 흰색 판은 은은한 빛을 돌려줍니다.',
 k:'거울로 햇빛을 튕겨 벽을 비추는 장난과 같습니다. 반사판이 없으면 흰 벽이나 흰 종이도 같은 일을 합니다.',xe:'This time, put the sun behind your friend. The hair sparkles, but the face is in shade and dark. Tilt a reflector (a round panel that bounces light) about 1 m in front of the face and the sunlight bounces back onto the shaded face. A gold panel returns warm light, and a white panel returns gentle light.',ke:'It is like the trick of bouncing sunlight onto a wall with a mirror. Without a reflector, a white wall or a sheet of white paper does the same job.',
 f:[{n:['sun','Behind the friend']},['sun','subj','Rim light'],{n:['subj','Face in shade']},['sun','refl','Sunlight'],{n:['refl','Tilt toward face']},['refl','subj','Bounced light','push'],{n:['subj','Face lit']},['subj','cam','Light'],['cam','photo','Image'],{n:['photo','Face lit, hair glows']}]},
{t:'플래시를 카메라에서 떼어 낸다',te:'On-camera vs off-camera flash',se:'Flash from the camera looks flat; moved to the side behind a softbox, it shapes the face.',s:'카메라 위 플래시는 얼굴을 납작하게, 옆으로 뺀 플래시는 입체적으로 비춘다.',show:SHOW,e:act(['cam','flash'],['flash','sbox'],['sbox','subj'],['subj','cam'],['cam','photo']),m:['외장 플래시','옆 45° · 무선','작은 빛 → 큰 빛','손전등에 한지 대기'],
 ps:{flash:'Off-camera · 45°',sbox:'Spreads the flash',photo:'Soft, shaped light'},
 x:'카메라 위의 내장 플래시는 렌즈 바로 위에서 정면으로 터집니다. 빛이 작고 정면이라 그림자가 딱딱하고 얼굴이 납작하게 찍힙니다. 외장 플래시(카메라와 따로 쓰는 플래시)를 친구 옆 45° 쪽에 두고 무선으로 터뜨리면, 빛의 방향을 고를 수 있습니다. 여기에 소프트박스를 씌우면 작은 플래시가 큰 광원이 되어 빛이 부드러워집니다.',
 k:'손전등 앞에 한지를 대면 빛이 넓고 부드러워지는 것과 같습니다. 플래시를 흰 천장으로 향하게 해도 천장 전체가 큰 광원이 됩니다.',xe:'The built-in flash on top of the camera fires straight ahead from just above the lens. Because the light is small and head-on, shadows are hard and the face looks flat. Put an external flash (one used separately from the camera) at 45° to your friend’s side and fire it wirelessly, and you can choose the light’s direction. Add a softbox, and the small flash becomes a large light source, so the light gets soft.',ke:'It is like holding thin paper in front of a flashlight: the light becomes wide and soft. Pointing the flash at a white ceiling also turns the whole ceiling into a big light source.',
 f:[{n:['cam','Built-in: flat']},['cam','flash','Wireless trigger','push'],{n:['flash','Fire from 45°']},['flash','sbox','Flash'],{n:['sbox','Small → big source']},['sbox','subj','Soft light','push'],['subj','cam','Light'],['cam','photo','Image'],{n:['photo','Soft, shaped light']}]},
{t:'플래시 동조 속도',te:'Flash sync speed',se:'Faster than about 1/250 s, the shutter is only a moving slit, so part of the frame misses the flash.',s:'셔터가 너무 빠르면 좁은 틈만 지나가서, 사진 일부가 플래시 빛을 놓친다.',show:SHOW,e:act(['cam','flash'],['flash','sbox'],['sbox','subj'],['subj','cam'],['cam','photo']),m:['셔터 + 플래시','1/1000 s → 1/250 s','띠 없이 고르게','두 장의 커튼'],
 ps:{cam:'1/250 s (sync)',flash:'Fires fully open',photo:'Even, no dark band'},
 x:'셔터는 앞막과 뒷막, 두 장의 커튼으로 되어 있습니다. 셔터가 느리면 앞막이 다 열린 뒤에 뒷막이 닫히므로, 센서 전체가 열린 순간에 플래시가 터질 수 있습니다. 셔터를 1/1000 s로 올리면 두 막 사이의 좁은 틈만 센서 위를 지나갑니다. 그래서 플래시를 못 받은 부분이 검은 띠로 남습니다. 플래시를 쓸 땐 셔터를 동조 속도(보통 1/250 s)보다 느리게 둡니다.',
 k:'두 장의 커튼으로 창문을 여닫는다고 생각해 보세요. 커튼이 활짝 열린 순간에 번쩍해야 방 전체가 밝아집니다.',xe:'The shutter is made of two curtains, a front curtain and a rear curtain. At slow speeds the rear curtain closes only after the front one has fully opened, so the flash can fire while the whole sensor is uncovered. Raise the shutter to 1/1000 s and only a narrow slit between the two curtains travels across the sensor. So the part that missed the flash is left as a black band. When using flash, keep the shutter slower than the sync speed (usually 1/250 s).',ke:'Think of opening and closing a window with two curtains. The flash has to go off while the curtains are fully open for the whole room to light up.',
 f:[{n:['cam','1/1000 s: slit only']},['cam','flash','Fire'],['flash','sbox','Flash'],['sbox','subj','Light'],['subj','cam','Light'],['cam','photo','Image'],{n:['photo','Dark band at bottom']},{n:['cam','Set 1/250 s']},['cam','flash','Fire (fully open)','push'],['flash','sbox','Flash'],['sbox','subj','Light'],['subj','cam','Light'],['cam','photo','Image'],{n:['photo','Even, no band']}]},
{t:'거리가 두 배면 빛은 1/4',te:'Inverse-square falloff',se:'Double the distance from the light and only a quarter of the light arrives: two stops darker.',s:'조명과의 거리가 두 배가 되면 빛은 1/4, 즉 2스톱 어두워진다.',show:SHOW,e:act(['flash','sbox'],['sbox','subj'],['subj','cam'],['cam','photo']),m:['소프트박스','1 m → 2 m','빛 1/4 (−2스톱)','물뿌리개 물줄기'],
 ps:{sbox:'Moved 1 m → 2 m',subj:'1/4 light',cam:'f/8 → f/4',photo:'Bright again'},
 x:'빛은 멀리 갈수록 넓게 퍼져서 약해집니다. 거리가 두 배가 되면 빛은 4분의 1로 줄어듭니다(역제곱 법칙). 소프트박스를 친구에게서 1 m에 두고 f/8로 알맞게 찍었다고 해 봅시다. 소프트박스를 2 m로 옮기면 빛이 2스톱 줄어 사진이 어두워집니다. 조리개를 f/4로 열면 밝기가 돌아옵니다.',
 k:'물뿌리개를 멀리 들수록 물줄기가 넓게 퍼져, 한 곳에 떨어지는 물이 줄어드는 것과 같습니다. 그래서 조명에서 먼 뒤쪽 벽은 친구보다 훨씬 어둡게 찍힙니다.',xe:'Light spreads out and weakens as it travels. When the distance doubles, the light drops to a quarter (the inverse square law). Say the softbox is 1 m from your friend and f/8 gives the right exposure. Move the softbox to 2 m and the light drops by 2 stops, so the photo gets darker. Open the aperture to f/4 and the brightness comes back.',ke:'It is like holding a watering can higher: the spray spreads wider, so less water lands in one spot. That is why the back wall, far from the light, comes out much darker than your friend.',
 f:[{n:['sbox','At 1 m: f/8']},['sbox','subj','Light ×1'],{n:['sbox','Move to 2 m']},['sbox','subj','Light ×1/4','push'],{n:['subj','−2 stops']},{n:['cam','Open f/8 → f/4']},['subj','cam','Light'],['cam','photo','Image'],{n:['photo','Bright again']}]}];
const MLAB=['빛을 만드는 곳','설정 값','빛의 성질','비유'];
"""

out.update({
    "exposure": lesson(TPL, title="노출 삼각형", h1="사진의 밝기는 어떻게 정해질까",
                       lead="조리개, 셔터 속도, ISO 세 손잡이가 사진의 밝기를 정합니다. 공원에서 친구를 찍으며 스톱, 맞바꾸기, 촬영 모드, 측광, 노출 보정, 히스토그램을 7단계로 따라가 보세요.",
                       aria="노출 삼각형 구성도", note="설정 값은 일반적인 디지털 카메라 기준 예시입니다.",
                       rtitle="The Exposure Triangle", data=CAM_ICONS + EXPOSURE),
    "motion": lesson(TPL, title="움직임 찍기", h1="움직임을 멈출까, 흐르게 할까",
                     lead="셔터가 열린 시간만큼 움직임이 사진에 남습니다. 달리는 자동차 한 대로 순간 포착, 일부러 흐르게, 손떨림, 패닝, 롤링 셔터, 플래시를 7단계로 따라가 보세요.",
                     aria="움직임 촬영 구성도", note="속도와 설정 값은 설명을 위한 일반적인 예시입니다.",
                     rtitle="Capturing Motion", data=CAM_ICONS + MOTION),
    "lighting": lesson(TPL, title="빛과 조명", h1="좋은 사진은 빛을 고르는 데서 시작한다",
                       lead="빛의 방향과 크기, 시간대가 사진의 분위기를 바꿉니다. 친구 한 명의 인물 사진으로 빛의 방향, 부드러운 빛, 골든 아워, 반사판, 플래시, 동조 속도, 거리에 따른 밝기를 7단계로 따라가 보세요.",
                       aria="빛과 조명 구성도", note="거리와 설정 값은 설명을 위한 일반적인 예시입니다.",
                       rtitle="Light & Flash", data=CAM_ICONS + LIGHTING),
})
