# Camera lessons, batch 3: color & white balance, smartphone cameras, how video works.
# ICONS defines the custom isometric drawings (DEV_EXTRA) shared by the three lessons.

ICONS = r"""
const DEV_EXTRA=(n,s)=>{let g='',top;const f1=v=>(+v).toFixed(1),T=(u,v)=>`translate(${f1(u-v)} ${f1((u+v)*ISO)})`,
 PAL=p=>[`url(#t-${p})`,`var(--${p}3)`,`var(--${p}4)`],LIGHT=['#f4f6f8','#d6dce1','#b9c2c9'];
 if(n.t==='scn'){const pz=s*.16;
  g=csh(s*.18,s*.18)+box(s*.16,s*.16,pz,0,['#e9845a','#c8643c','#a24d2c'],{top:`<ellipse cx="0" cy="0" rx="${s*.12}" ry="${s*.12}" fill="#6b4a2f"/>`})+
   `<path d="M0 ${-pz-s*.05}C${s*.02} ${-pz-s*.25} ${-s*.03} ${-pz-s*.35} 0 ${-pz-s*.5}" stroke="#2f8f5b" stroke-width="2.4" fill="none" stroke-linecap="round"/>`+
   `<path d="M0 ${-pz-s*.25}q${s*.14} ${-s*.04} ${s*.16} ${-s*.14}q${-s*.12} ${-s*.02} ${-s*.16} ${s*.14}z" fill="#5ec393" stroke="#1b2a22" stroke-width="1"/>`;
  const fy=-pz-s*.58;for(let i=0;i<6;i++){const a=i*Math.PI/3,cx=f1(Math.cos(a)*s*.09),cy=f1(fy+Math.sin(a)*s*.09);g+=`<ellipse cx="${cx}" cy="${cy}" rx="${s*.07}" ry="${s*.05}" transform="rotate(${i*60} ${cx} ${cy})" fill="#ff8fa3" stroke="#1b2a22" stroke-width="1"/>`}
  g+=`<circle cx="0" cy="${fy}" r="${s*.055}" fill="#ffc233" stroke="#1b2a22" stroke-width="1"/>`;
  const sx=-s*.42,sy=-s*.72;g+=`<circle cx="${sx}" cy="${sy}" r="${s*.1}" fill="#ffc233" stroke="#1b2a22" stroke-width="1.2"/>`+[...Array(8)].map((_,i)=>{const a=i*Math.PI/4;return `<path d="M${f1(sx+Math.cos(a)*s*.14)} ${f1(sy+Math.sin(a)*s*.14)}L${f1(sx+Math.cos(a)*s*.2)} ${f1(sy+Math.sin(a)*s*.2)}" stroke="#f5a300" stroke-width="2" stroke-linecap="round"/>`}).join('');
  top=fy-s*.18}
 else if(n.t==='man'){const f=v=>f1(v),lg=-s*.34,tw=s*.17,th=s*.34,ty=lg-th,hr=s*.11,hy=ty-hr*1.15,sx=s*.42,sy=-s*.92;
  g=csh(s*.16,s*.16)+`<ellipse cx="0" cy="0" rx="${f(s*.16)}" ry="${f(s*.16*ISO)}" fill="#c9d3da"/>`+
   `<path class="ol" d="M${f(-tw*.55)} 0V${f(lg)}H${f(-tw*.05)}V0ZM${f(tw*.05)} 0V${f(lg)}H${f(tw*.55)}V0Z" fill="#2a3a5c"/>`+
   `<path class="ol" d="M${f(-tw)} ${f(lg+s*.02)}V${f(ty+tw*.6)}Q${f(-tw)} ${f(ty)} 0 ${f(ty)}Q${f(tw)} ${f(ty)} ${f(tw)} ${f(ty+tw*.6)}V${f(lg+s*.02)}Z" fill="#f4f6f8"/>`+
   `<path d="M${f(-tw*.35)} ${f(ty+s*.01)}L0 ${f(ty+s*.07)}L${f(tw*.35)} ${f(ty+s*.01)}" fill="none" stroke="#b9c2c9" stroke-width="1.2"/>`+
   `<circle class="ol" cx="0" cy="${f(hy)}" r="${f(hr)}" fill="#f2c9a0"/><path d="M${f(-hr)} ${f(hy-hr*.1)}Q${f(-hr)} ${f(hy-hr*1.2)} 0 ${f(hy-hr*1.15)}Q${f(hr)} ${f(hy-hr*1.2)} ${f(hr)} ${f(hy-hr*.1)}Q${f(hr*.2)} ${f(hy-hr*.6)} ${f(-hr)} ${f(hy-hr*.1)}Z" fill="#3a2a22"/>`;
  if(n.sun)g+=`<circle cx="${sx}" cy="${sy}" r="${s*.1}" fill="#ff9a3c" stroke="#1b2a22" stroke-width="1.2"/>`+[...Array(8)].map((_,i)=>{const q=i*Math.PI/4;return `<path d="M${f(sx+Math.cos(q)*s*.14)} ${f(sy+Math.sin(q)*s*.14)}L${f(sx+Math.cos(q)*s*.2)} ${f(sy+Math.sin(q)*s*.2)}" stroke="#f5a300" stroke-width="2" stroke-linecap="round"/>`}).join('');
  top=Math.min(hy-hr-s*.12,n.sun?sy-s*.22:0)}
 else if(n.t==='sens'){const A=s*.36,L=s*.27;const C=['#e5484d','#2ebd6b','#2ebd6b','#3c82e0'];let px='';const k=4,c=2*L*.86/k;
  for(let j=0;j<k;j++)for(let i=0;i<k;i++)px+=`<rect x="${f1(-L*.86+i*c+.6)}" y="${f1(-L*.86+j*c+.6)}" width="${f1(c-1.2)}" height="${f1(c-1.2)}" fill="${C[(j%2)*2+(i%2)]}"/>`;
  g=csh(A,A)+box(A,A,s*.05,0,PCB)+box(L,L,s*.06,s*.05,['#e0b450','#c39433','#a27a25'],{top:`<rect x="${f1(-L*.92)}" y="${f1(-L*.92)}" width="${f1(L*1.84)}" height="${f1(L*1.84)}" fill="#11161b"/>`+px});top=-(A+A)*ISO-s*.11}
 else if(n.t==='sd'){const U=s*.2,V=s*.27,Z=s*.05;
  g=csh(U,V)+box(U,V,Z,0,['#3c82e0','#2a62b0','#1f4a86'],{top:`<path d="M${f1(-U*.85)} ${f1(-V*.85)}H${f1(U*.4)}L${f1(U*.85)} ${f1(-V*.45)}V${f1(V*.85)}H${f1(-U*.85)}Z" fill="#2f6fd6" stroke="#9fc4f5" stroke-width=".8"/>`+[...Array(5)].map((_,i)=>`<rect x="${f1(-U*.7+i*U*.28)}" y="${f1(-V*.78)}" width="${f1(U*.18)}" height="${f1(V*.28)}" fill="#e0b450"/>`).join('')+`<text x="0" y="${f1(V*.35)}" text-anchor="middle" dominant-baseline="central" style="font:700 ${(s*.13).toFixed(0)}px 'Space Grotesk',sans-serif;fill:#fff">${n.chip||'SD'}</text>`});
  top=-(U+V)*ISO-Z}
 else if(n.t==='lamp'){const bz=s*.05,ph=s*.26,r=s*.13,cy=-bz-ph-s*.09-r*.75,bc=cy-r*.2,sk=s*.055;
  let ray='';for(let i=0;i<9;i++){const a=Math.PI*(1+i/8),c=Math.cos(a),q=Math.sin(a);ray+=`<path d="M${f1(c*r*1.45)} ${f1(bc+q*r*1.45)}L${f1(c*r*1.95)} ${f1(bc+q*r*1.95)}" stroke="#f5a300" stroke-width="2" stroke-linecap="round"/>`}
  g=csh(s*.2,s*.2)+box(s*.19,s*.19,bz,0,DARK,{top:`<circle r="${f1(s*.05)}" fill="#e5484d"/>`})+box(s*.022,s*.022,ph,bz,LIGHT)+
   `<circle cx="0" cy="${f1(bc)}" r="${f1(s*.36)}" fill="#ffa53a" opacity=".14"/><circle cx="0" cy="${f1(bc)}" r="${f1(s*.24)}" fill="#ffa53a" opacity=".26"/>`+ray+
   `<rect class="ol" x="${f1(-sk)}" y="${f1(cy+r*.72)}" width="${f1(2*sk)}" height="${f1(s*.1)}" rx="1.5" fill="#aab4bc"/>`+
   `<path d="M${f1(-sk)} ${f1(cy+r*.72+s*.035)}h${f1(2*sk)}M${f1(-sk)} ${f1(cy+r*.72+s*.065)}h${f1(2*sk)}" stroke="#6b757e" stroke-width="1"/>`+
   `<path class="ol" d="M${f1(-sk*.9)} ${f1(cy+r*.74)}C${f1(-sk)} ${f1(cy+r*.3)} ${f1(-r)} ${f1(cy+r*.15)} ${f1(-r)} ${f1(bc)}A${f1(r)} ${f1(r)} 0 1 1 ${f1(r)} ${f1(bc)}C${f1(r)} ${f1(cy+r*.15)} ${f1(sk)} ${f1(cy+r*.3)} ${f1(sk*.9)} ${f1(cy+r*.74)}Z" fill="#ffd36b"/>`+
   `<path d="M${f1(-s*.025)} ${f1(cy+r*.7)}V${f1(bc)}l${f1(s*.012)} ${f1(-s*.03)}l${f1(s*.012)} ${f1(s*.03)}l${f1(s*.012)} ${f1(-s*.03)}l${f1(s*.012)} ${f1(s*.03)}V${f1(cy+r*.7)}" fill="none" stroke="#b35a00" stroke-width="1.2" stroke-linejoin="round"/>`+
   `<ellipse cx="${f1(-r*.42)}" cy="${f1(bc-r*.45)}" rx="${f1(r*.2)}" ry="${f1(r*.12)}" fill="#fff" opacity=".7" transform="rotate(-35 ${f1(-r*.42)} ${f1(bc-r*.45)})"/>`;
  top=bc-r*2}
 else if(n.t==='kbar'){const U=s*.5,V=s*.13,Z=s*.08,C=['#ff7a1a','#ff9a3c','#ffb866','#ffd9a6','#fff4e2','#e6f0ff','#bcd6ff','#8db8ff'],cw=2*U/C.length;
  const tp=C.map((c,i)=>`<rect x="${f1(-U+i*cw)}" y="${f1(-V)}" width="${f1(cw+.5)}" height="${f1(2*V)}" fill="${c}"/>`).join('')+`<rect class="olt" x="${f1(-U)}" y="${f1(-V)}" width="${f1(2*U)}" height="${f1(2*V)}" fill="none"/>`;
  let lf='';for(let i=1;i<C.length;i++)lf+=`<path d="M${f1(i*cw)} ${f1(Z*.15)}v${f1(Z*(i%2?.4:.7))}" stroke="#55616b" stroke-width="1.1"/>`;
  const px=U*.12;
  g=csh(U,V)+box(U,V,Z,0,LIGHT,{top:tp,lf})+`<g transform="${T(px,0)}">${box(s*.022,V*1.25,s*.17,Z,['#ffffff','#e5484d','#b8363a'])}</g>`+
   `<circle class="ol" cx="${f1(-U*1.02)}" cy="${f1(-V*.2-Z-s*.1)}" r="${f1(s*.055)}" fill="#ff8a2a"/><circle class="ol" cx="${f1(U*.92)}" cy="${f1((U)*ISO*.9-Z-s*.32)}" r="${f1(s*.055)}" fill="#8db8ff"/>`;
  top=-(U+V)*ISO-Z-s*.2}
 else if(n.t==='gcard'){const U=s*.33,V=s*.025,Z=s*.56,z0=s*.06,W=2*U,m=W*.07;
  const lf=`<rect x="${f1(m)}" y="${f1(Z*.06)}" width="${f1(W-2*m)}" height="${f1(Z*.3)}" fill="#f7f7f4"/>`+`<rect x="${f1(m)}" y="${f1(Z*.36)}" width="${f1(W-2*m)}" height="${f1(Z*.36)}" fill="#8e9296"/>`+
   `<rect x="${f1(m)}" y="${f1(Z*.72)}" width="${f1(W-2*m)}" height="${f1(Z*.22)}" fill="#1e2226"/>`+
   `<text x="${f1(W/2)}" y="${f1(Z*.54)}" text-anchor="middle" dominant-baseline="central" style="font:700 ${(s*.12).toFixed(0)}px 'Space Grotesk',sans-serif;fill:#f4f6f8">18%</text>`;
  g=csh(U,s*.12)+box(U*1.02,s*.1,z0,0,DARK)+box(U,V,Z,z0,LIGHT,{lf});top=-(U+V)*ISO-Z-z0}
 else if(n.t==='pic'){const U=s*.34,V=s*.025,Z=s*.52,z0=s*.06,W=2*U,m=W*.07,ix=m,iy=Z*.07,iw=W-2*m,ih=Z*.74;
  const lf=`<rect x="${f1(ix)}" y="${f1(iy)}" width="${f1(iw)}" height="${f1(ih)}" fill="#8fc8ff"/>`+`<circle cx="${f1(ix+iw*.75)}" cy="${f1(iy+ih*.28)}" r="${f1(ih*.12)}" fill="#ffd36b"/>`+
   `<path d="M${f1(ix)} ${f1(iy+ih*.8)}L${f1(ix+iw*.3)} ${f1(iy+ih*.36)}L${f1(ix+iw*.52)} ${f1(iy+ih*.66)}L${f1(ix+iw*.68)} ${f1(iy+ih*.5)}L${f1(ix+iw)} ${f1(iy+ih*.82)}V${f1(iy+ih)}H${f1(ix)}Z" fill="#4fb27f"/>`+
   `<path d="M${f1(ix+iw*.3)} ${f1(iy+ih*.36)}L${f1(ix+iw*.38)} ${f1(iy+ih*.48)}L${f1(ix+iw*.22)} ${f1(iy+ih*.48)}Z" fill="#fff"/>`+
   `<rect class="olt" x="${f1(ix)}" y="${f1(iy)}" width="${f1(iw)}" height="${f1(ih)}" fill="none"/>`;
  g=csh(U,s*.12)+box(U*1.02,s*.1,z0,0,DARK)+box(U,V,Z,z0,['#ffffff','#f4f6f8','#d6dce1'],{lf});top=-(U+V)*ISO-Z-z0}
 else if(n.t==='bump'){const U=s*.3,V=s*.46,Z=s*.045,b=s*.21,bZ=s*.04,cu=-U+b+s*.035,cv=-V+b+s*.035;
  const lens=(x,y,r)=>`<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r)}" fill="#20262c" stroke="#c3ccd3" stroke-width="1.4"/><circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r*.68)}" fill="#14233f"/><circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r*.34)}" fill="#3c82e0"/><circle cx="${f1(x-r*.3)}" cy="${f1(y-r*.3)}" r="${f1(r*.16)}" fill="#fff" opacity=".7"/>`;
  const tp=`<rect x="${f1(-b*.9)}" y="${f1(-b*.9)}" width="${f1(b*1.8)}" height="${f1(b*1.8)}" rx="${f1(b*.35)}" fill="#3b3456"/>`+lens(-b*.44,-b*.44,b*.37)+lens(-b*.44,b*.44,b*.37)+lens(b*.46,0,b*.37)+
   `<circle cx="${f1(b*.5)}" cy="${f1(-b*.62)}" r="${f1(b*.12)}" fill="#ffe9a8" stroke="#8a7a3a" stroke-width=".6"/><circle cx="${f1(b*.5)}" cy="${f1(b*.62)}" r="${f1(b*.07)}" fill="#11161b"/>`;
  g=csh(U,V)+box(U,V,Z,0,['#6c5f96','#4d4472','#3a3358'],{top:`<rect x="${f1(-U*.2)}" y="${f1(V*.2)}" width="${f1(U*.4)}" height="${f1(U*.4)}" rx="${f1(U*.2)}" fill="#7d71a8"/>`})+
   `<g transform="${T(cu,cv)}">${box(b,b,bZ,Z,['#5a4f80','#463d66','#352e4e'],{top:tp})}</g>`;top=-(U+V)*ISO-Z-bZ}
 else if(n.t==='stack'){const U=s*.3,V=s*.22,Z=s*.02,gap=s*.06,N=5;g=csh(U,V);
  for(let i=0;i<N;i++){const lit=i===N-1,bg=lit?'#2c4a7a':'#1b2a4a';
   g+=box(U,V,Z,i*gap,['#f4f6f8','#d6dce1','#b9c2c9'],{top:`<rect x="${f1(-U*.86)}" y="${f1(-V*.82)}" width="${f1(U*1.72)}" height="${f1(V*1.64)}" fill="${bg}"/>`+
    `<circle cx="${f1(U*.45)}" cy="${f1(-V*.35)}" r="${f1(V*.22)}" fill="#ffe9a8" opacity="${lit?1:.55}"/>`+
    `<path d="M${f1(-U*.86)} ${f1(V*.82)}L${f1(-U*.3)} ${f1(V*.05)}L${f1(U*.1)} ${f1(V*.45)}L${f1(U*.45)} ${f1(V*.2)}L${f1(U*.86)} ${f1(V*.6)}V${f1(V*.82)}Z" fill="${lit?'#4b6f9e':'#2a3f5f'}"/>`})}
  top=-(U+V)*ISO-(N-1)*gap-Z}
 else if(n.t==='depth'){const U=s*.34,V=s*.03,Z=s*.52,z0=s*.06,W=2*U,m=W*.06;
  const lf=`<rect x="${f1(m)}" y="${f1(Z*.06)}" width="${f1(W-2*m)}" height="${f1(Z*.88)}" fill="#22262b"/>`+
   `<rect x="${f1(m)}" y="${f1(Z*.66)}" width="${f1(W-2*m)}" height="${f1(Z*.28)}" fill="#4a5058"/>`+
   `<rect x="${f1(W*.12)}" y="${f1(Z*.3)}" width="${f1(W*.12)}" height="${f1(Z*.42)}" fill="#7d838b"/>`+
   `<circle cx="${f1(W*.56)}" cy="${f1(Z*.36)}" r="${f1(Z*.13)}" fill="#f4f4f4"/>`+
   `<path d="M${f1(W*.3)} ${f1(Z*.94)}Q${f1(W*.32)} ${f1(Z*.58)} ${f1(W*.56)} ${f1(Z*.55)}Q${f1(W*.8)} ${f1(Z*.58)} ${f1(W*.82)} ${f1(Z*.94)}Z" fill="#e6e6e6"/>`;
  g=csh(U,s*.12)+box(U*1.02,s*.1,z0,0,DARK)+box(U,V,Z,z0,DARK,{lf});top=-(U+V)*ISO-Z-z0}
 else if(n.t==='film'){const U=s*.48,V=s*.025,Z=s*.32,z0=s*.06,W=2*U;let lf='';
  for(let i=0;i<12;i++){const x=W*(.025+i*.0825);lf+=`<rect x="${f1(x)}" y="${f1(Z*.05)}" width="${f1(W*.04)}" height="${f1(Z*.09)}" rx="1" fill="#f4f6f8"/><rect x="${f1(x)}" y="${f1(Z*.86)}" width="${f1(W*.04)}" height="${f1(Z*.09)}" rx="1" fill="#f4f6f8"/>`}
  for(let i=0;i<4;i++){const x=W*(.02+i*.245),w=W*.225,y=Z*.2,h=Z*.6,bx=x+w*(.2+i*.2),by=y+h*[.62,.36,.3,.6][i];
   lf+=`<rect x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" fill="#a9d4ff"/><rect x="${f1(x)}" y="${f1(y+h*.78)}" width="${f1(w)}" height="${f1(h*.22)}" fill="#5ec393"/><circle cx="${f1(bx)}" cy="${f1(by)}" r="${f1(h*.13)}" fill="#ffc233" stroke="#1b2a22" stroke-width=".8"/>`}
  g=csh(U,s*.12)+box(U*.9,s*.1,z0,0,DARK)+box(U,V,Z,z0,['#2a3138','#1b1f23','#15181b'],{lf});top=-(U+V)*ISO-Z-z0}
 else if(n.t==='codec'){const U=s*.32,V=s*.26,Z=s*.27,W=2*U;
  const ch=(x,d)=>`<path d="M${f1(x)} ${f1(-V*.45)}L${f1(x+d)} 0L${f1(x)} ${f1(V*.45)}" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>`;
  const lf=`<rect x="${f1(W*.08)}" y="${f1(Z*.2)}" width="${f1(W*.84)}" height="${f1(Z*.5)}" rx="2" fill="#1d2430"/><text x="${f1(W*.5)}" y="${f1(Z*.45)}" text-anchor="middle" dominant-baseline="central" style="font:700 ${(s*.15).toFixed(0)}px 'Space Grotesk',sans-serif;fill:#c9b8ff">${n.chip||'CODEC'}</text>`;
  const rf=LED(V*.5,Z*.45,s*.024,'#2ee58a')+LED(V*1.0,Z*.45,s*.024,'#2ee58a')+LED(V*1.5,Z*.45,s*.024,'#f5a300');
  g=csh(U,V)+box(U,V,Z,0,PAL('v'),{lf,rf,top:ch(-U*.75,U*.32)+ch(-U*.3,U*.32)+ch(U*.75,-U*.32)+ch(U*.3,-U*.32)});top=-(U+V)*ISO-Z}
 else if(n.t==='mic'){const bz=s*.045,ph=s*.22,w=s*.1,h=s*.28,y1=-bz-ph-s*.03,y0=y1-h;let gr='';
  for(let i=1;i<6;i++)gr+=`<path d="M${f1(-w*.8)} ${f1(y0+h*i*.11+h*.04)}h${f1(w*1.6)}" stroke="#6b757e" stroke-width=".9"/>`;
  g=csh(s*.18,s*.18)+box(s*.17,s*.17,bz,0,DARK)+box(s*.022,s*.022,ph,bz,LIGHT)+
   `<path d="M${f1(-w*1.35)} ${f1(y0+h*.45)}V${f1(y1-h*.1)}Q${f1(-w*1.35)} ${f1(y1+s*.04)} 0 ${f1(y1+s*.04)}Q${f1(w*1.35)} ${f1(y1+s*.04)} ${f1(w*1.35)} ${f1(y1-h*.1)}V${f1(y0+h*.45)}" fill="none" stroke="#55616b" stroke-width="2.2" stroke-linecap="round"/>`+
   `<rect class="ol" x="${f1(-w)}" y="${f1(y0)}" width="${f1(2*w)}" height="${f1(h)}" rx="${f1(w)}" fill="#d6dce1"/>`+gr+
   `<rect x="${f1(-w)}" y="${f1(y0+h*.66)}" width="${f1(2*w)}" height="${f1(h*.1)}" fill="#2a3138"/>`+
   `<ellipse cx="${f1(-w*.4)}" cy="${f1(y0+h*.2)}" rx="${f1(w*.22)}" ry="${f1(h*.1)}" fill="#fff" opacity=".7"/>`+wv(0,y0+h*.35,s*1.15,2);
  top=y0-s*.06}
 else if(n.t==='vcam'){const U=s*.32,V=s*.19,Z=s*.26,W=2*U,hu=s*.07;
  const lf=`<rect x="${f1(W*.1)}" y="${f1(Z*.2)}" width="${f1(W*.42)}" height="${f1(Z*.46)}" rx="2" fill="url(#mscr)"/>`+
   `<circle cx="${f1(W*.18)}" cy="${f1(Z*.34)}" r="${f1(Z*.06)}" fill="#e5484d"/><text x="${f1(W*.24)}" y="${f1(Z*.34)}" dominant-baseline="central" style="font:700 ${(s*.08).toFixed(0)}px 'Space Grotesk',sans-serif;fill:#f4f6f8">REC</text>`+
   `<rect x="${f1(W*.62)}" y="${f1(Z*.3)}" width="${f1(W*.26)}" height="${f1(Z*.4)}" rx="${f1(Z*.1)}" fill="#22272c"/>`;
  const glass=`<circle cx="${f1(V*.8)}" cy="${f1(Z*.4)}" r="${f1(Z*.36)}" fill="#20262c" stroke="#8a959e" stroke-width="1.2"/><circle cx="${f1(V*.8)}" cy="${f1(Z*.4)}" r="${f1(Z*.24)}" fill="#14233f"/><circle cx="${f1(V*.8)}" cy="${f1(Z*.4)}" r="${f1(Z*.12)}" fill="#3c82e0"/><circle cx="${f1(V*.68)}" cy="${f1(Z*.3)}" r="${f1(Z*.05)}" fill="#fff" opacity=".7"/>`;
  g=csh(U+hu,V)+box(U,V,Z,0,DARK,{lf,rf:LED(V*1.6,Z*.2,s*.022,'#e5484d')})+
   `<g transform="${T(-U*.1,0)}">${box(U*.55,s*.03,s*.07,Z,['#3a4148','#262c31','#1c2025'])}</g>`+
   `<g transform="${T(U+hu,0)}">${box(hu,V*.8,Z*.8,Z*.1,['#3a4148','#262c31','#1c2025'],{rf:glass})}</g>`+LED(-U*.55+V*0,-(U*.55-V)*ISO*0-Z-s*.06-(-U*.55)*ISO*0,s*.026,'#e5484d');
  top=-(U+V)*ISO-Z-s*.08}
 else return null;
 return {g,top}};
"""


COLOR = ICONS + r"""
const SCALE=.82;
const NODES={lamp:{t:'lamp',l:'조명',e:'Light source',tile:'a'},card:{t:'gcard',l:'그레이 카드',e:'Gray card',tile:'w'},sensor:{t:'sens',l:'이미지 센서',e:'Image sensor',tile:'v'},kbar:{t:'kbar',l:'색온도 눈금',e:'Color temp (K)',tile:'w'},wb:{t:'cpu',chip:'WB',l:'화이트밸런스',e:'White balance · ISP',tile:'g'},photo:{t:'pic',l:'사진 결과',e:'Photo result',tile:'b'},screen:{t:'mon',scr:'D65',l:'모니터',e:'Display',tile:'w'}};
const LAND={lamp:[0,.05],card:[.33,.05],sensor:[.66,.05],kbar:[1,.42],wb:[.66,.95],photo:[.33,.95],screen:[0,.95]};
const PORT={lamp:[.14,0],card:[.84,.1],sensor:[.2,.34],kbar:[.84,.5],wb:[.3,.7],photo:[.86,.94],screen:[.14,1]};
const ZONES=[];
const ALL=[['lamp','card'],['card','sensor'],['sensor','wb'],['kbar','wb'],['wb','photo'],['photo','screen']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const SHOW=['lamp','card','sensor','kbar','wb','photo','screen'];
const STEPS=[
{t:'빛에는 색이 있다',te:'Light has a color',se:'Every light has a slight tint, written as a color temperature in kelvin: low is orange, high is blue.',s:'조명마다 빛의 색이 조금씩 다르다. 이 색을 색온도라는 숫자로 나타낸다.',show:SHOW,e:act(['lamp','card'],['kbar','wb']),m:['조명','3200K (거실 전구)','아직 찍기 전','달군 쇠의 색'],
 ps:{lamp:'Room bulb · 3200K',kbar:'1900K ··· 7000K+',photo:'Not taken yet'},
 x:'거실 전구 아래에서 흰 셔츠를 입은 지수를 찍으려고 합니다. 전구 빛은 하얗게 보이지만, 사실은 노란빛을 조금 띱니다. 이렇게 빛이 얼마나 노랗거나 파란지를 나타내는 숫자를 색온도라고 하고, 단위는 K(켈빈)입니다. 촛불은 약 1900K, 거실 전구는 약 3200K로 주황빛입니다. 한낮의 햇빛은 약 5600K로 하얗고, 그늘은 7000K가 넘어 푸르스름합니다.',
 k:'숫자가 낮을수록 주황, 높을수록 파랑입니다. 쇠를 달구면 처음엔 붉다가, 더 뜨거워지면 하얗고 푸르게 빛나는 것과 같은 순서입니다.',
 f:[{n:['lamp','Candle ~1900K']},{n:['lamp','Room bulb 3200K']},{n:['kbar','Sunlight 5600K']},{n:['kbar','Shade 7000K+']},['lamp','card','Warm light','push']]},
{t:'흰 셔츠가 주황색으로 찍힌다',te:'The white shirt turns orange',se:'Your brain removes the bulb’s tint, but the sensor records the light as it is: lots of red, little blue.',s:'눈에는 흰 셔츠가 카메라에는 주황색으로 찍힌다. 센서는 빛을 있는 그대로 적기 때문이다.',show:SHOW,e:act(['lamp','card'],['card','sensor'],['sensor','wb'],['wb','photo']),m:['센서','카메라 5600K · 전구 3200K','셔츠가 주황색','노란 선글라스'],
 ps:{wb:'Set for sunlight 5600K',sensor:'Red high · blue low',photo:'Shirt looks orange'},
 x:'카메라가 햇빛(5600K)에 맞춰진 채로 지수를 찍어 봅니다. 눈으로 보면 셔츠는 분명 흰색입니다. 우리 뇌가 전구의 노란빛을 알아서 빼고 보기 때문입니다. 하지만 센서(빛을 숫자로 바꾸는 카메라 속 부품)는 들어온 빛을 그대로 적습니다. 전구 빛에는 빨간 빛이 많고 파란 빛이 적어서, 사진 속 셔츠는 주황색이 됩니다.',
 k:'노란 선글라스를 끼고 본 세상과 같습니다. 카메라에는 뇌가 없으니, 선글라스를 벗겨 줄 설정이 따로 필요합니다.',
 f:[['lamp','card','3200K light'],{n:['card','Brain: “white”']},['card','sensor','More red, less blue','push'],{n:['sensor','Records it as is']},['sensor','wb','Red-heavy data'],{n:['wb','Expects 5600K']},['wb','photo','Orange shirt']]},
{t:'화이트밸런스로 흰색을 되찾는다',te:'White balance brings white back',se:'White balance turns red down and blue up until a gray object has equal red, green and blue.',s:'화이트밸런스는 빨강은 줄이고 파랑은 키워, 회색이 회색으로 찍히게 맞춘다.',show:SHOW,e:act(['sensor','wb'],['kbar','wb'],['wb','photo']),m:['화이트밸런스 (ISP)','WB 3200K','셔츠가 다시 흰색','저울 맞추기'],
 ps:{kbar:'Set to 3200K',wb:'Red down · blue up',photo:'Shirt is white again'},
 x:'화이트밸런스(WB)는 흰색이 흰색으로 찍히도록 색을 바로잡는 기능입니다. 회색 카드를 찍으면 센서는 빨강 210, 파랑 90처럼 빨강이 큰 값을 적습니다. 카메라를 3200K에 맞추면 빨강은 줄이고 파랑은 키워서 세 색을 모두 150으로 맞춥니다. 빨강·초록·파랑이 같으면 회색이고, 이 보정을 사진의 모든 점에 똑같이 적용합니다. 이 계산은 카메라 속 사진 처리 칩(ISP)이 하고, 지수의 셔츠는 다시 흰색이 됩니다.',
 k:'양팔 저울을 맞추는 일과 같습니다. 무거운 빨강 쪽은 덜고, 가벼운 파랑 쪽은 더해 수평을 맞춥니다.',
 f:[{n:['kbar','Choose 3200K']},['kbar','wb','3200K'],{n:['wb','Red ×0.7']},{n:['wb','Blue ×1.7']},['wb','photo','Neutral','ack'],{n:['photo','White is white']}]},
{t:'자동, 프리셋, 그레이 카드',te:'Auto, preset or gray card',se:'Auto WB guesses, a preset picks a light type, and a gray card lets the camera measure the light exactly.',s:'자동은 짐작하고, 프리셋은 조명 종류를 고르고, 그레이 카드는 직접 잰다.',show:SHOW,e:act(['lamp','card'],['card','sensor'],['sensor','wb'],['wb','photo']),m:['그레이 카드 → ISP','사용자 지정 3150K','피부·셔츠 정확','자로 재기'],
 ps:{card:'Reference: 18% gray',wb:'Custom WB · 3150K',photo:'Accurate skin + shirt'},
 x:'자동 화이트밸런스(AWB)는 카메라가 사진을 보고 조명 색을 짐작하는 방식입니다. 대개 잘 맞지만, 원래 주황색인 노을까지 회색으로 "고쳐" 버리기도 합니다. 프리셋은 "전구", "맑음", "그늘"처럼 조명 종류를 사람이 직접 고르는 방식입니다. 가장 정확한 방법은 지수 옆에 그레이 카드(빛을 18%만 반사하는 회색 판)를 두고 한 장 찍는 것입니다. 카메라는 이 카드가 회색이 되도록 계산해 3150K 같은 딱 맞는 값을 정합니다.',
 k:'자동은 눈대중, 프리셋은 메뉴판에서 고르기, 그레이 카드는 자로 직접 재는 것과 같습니다. 영상을 찍을 때는 색이 출렁이지 않도록 값을 고정해 둡니다.',
 f:[{n:['wb','Auto: guessing…']},['lamp','card','Same light'],['card','sensor','Gray card shot','push'],{n:['sensor','Measure the gray']},['sensor','wb','Card color'],{n:['wb','Custom 3150K']},['wb','photo','True colors','ack']]},
{t:'조명이 섞이면 한쪽이 틀어진다',te:'Mixed light: one side goes off',se:'One white balance covers the whole photo, so two light colors cannot both look right.',s:'WB는 사진 전체에 한 값만 줄 수 있어서, 색이 다른 두 빛을 동시에 맞출 수 없다.',show:SHOW,e:act(['lamp','card'],['card','sensor'],['sensor','wb'],['wb','photo']),m:['조명','3200K + 5600K','창 쪽이 파랑','색안경 두 개'],
 ps:{lamp:'Bulb 3200K + window',wb:'One WB: 3200K',photo:'Face OK · window blue'},
 x:'이번에는 창가에서 전구를 켜고 지수를 찍습니다. 지수 얼굴의 한쪽은 3200K 전구 빛을, 다른 쪽은 5600K 햇빛을 받습니다. 그런데 WB는 사진 전체에 한 가지 값만 적용합니다. 3200K로 맞추면 전구 쪽 얼굴은 자연스럽지만, 창 쪽 볼과 창밖은 파랗게 나옵니다. 가장 쉬운 해결책은 전구를 끄고 한 가지 빛으로만 찍는 것입니다.',
 k:'한 사람에게 색안경 두 개를 동시에 벗겨 줄 수는 없습니다. 그래서 사진가는 빛의 종류를 하나로 맞추는 일부터 합니다.',
 f:[{n:['lamp','Bulb 3200K']},{n:['lamp','Window 5600K']},['lamp','card','Two colors','push'],['card','sensor','Warm + cool'],['sensor','wb','Mixed light'],{n:['wb','Pick one: 3200K']},['wb','photo','Window side blue']]},
{t:'RAW로 찍으면 나중에 고칠 수 있다',te:'RAW lets you fix it later',se:'A JPEG bakes the white balance in, while a RAW file keeps the sensor data and stores WB as a note.',s:'JPEG는 WB를 사진에 굳혀 버리지만, RAW는 WB를 메모로만 붙여 나중에 바꿀 수 있다.',show:SHOW,e:act(['sensor','wb'],['wb','photo'],['photo','screen']),m:['사진 파일','RAW','나중에 깨끗이 고침','연필 메모'],
 ps:{wb:'WB kept as a note',photo:'RAW · fix WB later',screen:'Edit 5600K → 3200K'},
 x:'JPEG(가장 흔한 사진 파일 형식)는 찍는 순간 WB를 사진에 굳혀서 저장합니다. 그래서 나중에 색을 크게 바꾸면 하늘에 줄무늬가 생기는 등 사진이 상하기 쉽습니다. RAW는 센서가 잰 숫자를 손대지 않고 그대로 담은 "날것" 파일입니다. WB는 사진에 굳히지 않고 "3200K로 보여 줄 것"이라는 메모로만 붙여 둡니다. 컴퓨터에서 이 메모만 바꾸면, 찍을 때 설정을 바꾼 것처럼 색을 깨끗하게 고칠 수 있습니다.',
 k:'JPEG는 볼펜으로, RAW는 연필로 쓴 메모와 같습니다. 대신 RAW 파일은 JPEG보다 2~4배 큽니다.',
 f:[['sensor','wb','Untouched data'],{n:['wb','Not baked in']},['wb','photo','RAW + WB note','ack'],['photo','screen','Open in editor'],{n:['screen','Slide to 3200K']},{n:['photo','No damage']}]},
{t:'화면도 맞춰야 같은 색으로 보인다',te:'The screen must be calibrated too',se:'Picture styles and color profiles shape the final look, and a calibrated screen shows it truthfully.',s:'사진의 색 정보와 모니터의 흰색이 맞아야, 누가 봐도 같은 색으로 보인다.',show:SHOW,e:act(['wb','photo'],['photo','screen']),m:['모니터','sRGB · 6500K','어디서나 같은 흰색','조율된 악기'],
 ps:{wb:'Style: Standard · sRGB',photo:'Same white everywhere',screen:'Calibrated to 6500K'},
 x:'카메라는 마지막으로 사진 스타일(진하게, 부드럽게 같은 색감 설정)을 입힙니다. 사진에는 색 프로필(이 숫자가 어떤 색인지 알려 주는 설명서)도 붙는데, 웹에서는 sRGB가 표준입니다. 그런데 모니터마다 흰색이 조금씩 달라서, 같은 사진도 화면마다 다르게 보입니다. 측색기(화면 색을 재는 작은 기계)로 모니터의 흰색을 6500K에 맞추는 일을 모니터 보정이라고 합니다. 보정된 화면이라야 지수의 흰 셔츠를 다른 사람도 같은 흰색으로 봅니다.',
 k:'사진 파일이 악보라면 모니터는 악기입니다. 악기를 조율해 두어야 악보대로 소리가 납니다.',
 f:[{n:['wb','Picture style']},['wb','photo','sRGB photo','ack'],{n:['photo','Profile: sRGB']},['photo','screen','Display'],{n:['screen','White = 6500K']},{n:['screen','Same on every screen']}]}];
const MLAB=['지금 일하는 곳','설정 값','사진 결과','비유'];
"""

PHONECAM = ICONS + r"""
const SCALE=.82;
const NODES={scene:{t:'man',sun:1,l:'공원의 민호',e:'Friend · Minho',tile:'g'},bump:{t:'bump',l:'카메라 모듈',e:'Camera bump · 3 lenses',tile:'v'},sensor:{t:'sens',l:'작은 이미지 센서',e:'Tiny sensor',tile:'v'},frames:{t:'stack',l:'프레임 버퍼',e:'Frame buffer',tile:'b'},npu:{t:'cpu',chip:'NPU',l:'AP (ISP + NPU)',e:'AP · ISP + NPU',tile:'g'},depth:{t:'depth',l:'깊이 지도',e:'Depth map',tile:'w'},photo:{t:'pic',l:'사진 결과',e:'Photo result',tile:'a'}};
const LAND={scene:[0,.05],bump:[.33,.05],sensor:[.66,.05],frames:[1,.38],npu:[.66,.95],photo:[.3,.95],depth:[1,1]};
const PORT={scene:[.14,0],bump:[.84,.1],sensor:[.2,.34],frames:[.84,.5],npu:[.3,.7],photo:[.12,1],depth:[.86,.96]};
const ZONES=[];
const ALL=[['scene','bump'],['bump','sensor'],['sensor','frames'],['frames','npu'],['npu','depth'],['npu','photo']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const SHOW=['scene','bump','sensor','frames','npu','depth','photo'];
const STEPS=[
{t:'렌즈가 세 개인 이유',te:'Why three lenses',se:'A phone is too thin for a zoom lens, so it carries three fixed cameras: ultra-wide, main and telephoto.',s:'폰은 너무 얇아 줌렌즈를 넣을 수 없어서, 보는 범위가 다른 카메라 세 개를 단다.',show:SHOW,e:act(['scene','bump'],['bump','sensor']),m:['카메라 모듈','0.5× · 1× · 5×','공원이 넓게','안경 세 개'],
 ps:{scene:'Minho, far away',bump:'0.5× · 1× · 5×',photo:'1× · wide park view'},
 x:'저녁 공원에서 멀리 서 있는 친구 민호를 스마트폰으로 찍어 봅니다. 폰 뒤의 렌즈 세 개는 보는 범위가 서로 다른, 따로따로인 카메라입니다. 초광각은 공원 전체를, 메인은 민호와 주변을, 망원은 민호를 크게 담습니다. 큰 카메라는 렌즈 속 유리를 앞뒤로 움직여 확대하지만, 두께가 1 cm도 안 되는 폰에는 그럴 공간이 없습니다. 그래서 망원 렌즈는 거울로 빛을 옆으로 꺾어 폰 안에 눕혀 넣기도 합니다(잠망경 방식).',
 k:'도수가 다른 안경 세 개를 들고 다니며 바꿔 쓰는 것과 같습니다. 가장 자주 쓰는 메인 카메라에 가장 좋은 센서가 들어갑니다.',
 f:[{n:['bump','Ultra-wide 0.5×']},{n:['bump','Main 1×']},{n:['bump','Telephoto 5×']},['scene','bump','Light'],['bump','sensor','Main camera','push'],['npu','photo','Wide view','ack']]},
{t:'확대하면 카메라가 바뀐다',te:'Zooming switches cameras',se:'Between lenses the phone crops the main image; at 5× it hands over to the telephoto camera.',s:'렌즈 사이 배율에서는 메인 사진을 잘라 키우고, 5×가 되면 망원 카메라로 넘어간다.',show:SHOW,e:act(['scene','bump'],['bump','sensor'],['npu','photo']),m:['카메라 모듈 + AP','1× → 5×','민호가 크게','이어달리기'],
 ps:{bump:'Zoom 5× → telephoto',photo:'Minho fills the frame'},
 x:'민호가 멀리 있어서 화면을 두 손가락으로 벌려 확대합니다. 1×와 5× 사이에서는 메인 카메라 사진의 가운데를 잘라 키웁니다(디지털 줌). 잘라 낸 만큼 화소가 줄어서, 많이 키울수록 조금씩 흐려집니다. 배율이 5×에 닿으면 폰은 망원 카메라로 바꿔 찍습니다. 두 카메라를 미리 함께 켜 두고 색과 밝기를 맞춰 두기 때문에, 화면은 거의 튀지 않습니다.',
 k:'이어달리기와 같습니다. 다음 주자(망원)가 미리 나란히 달리다가 바통을 받으니 흐름이 끊기지 않습니다.',
 f:[{n:['bump','1× main']},{n:['bump','3×: crop main']},{n:['bump','5×: telephoto']},['bump','sensor','Telephoto image','push'],['npu','photo','Close-up','ack']]},
{t:'작은 화소 4개를 하나로 묶는다',te:'Pixel binning',se:'Four tiny neighboring pixels are read as one big pixel: fewer pixels, but much less noise.',s:'이웃한 작은 화소 4개를 하나로 묶어, 화소 수는 줄지만 사진이 깨끗해진다.',show:SHOW,e:act(['bump','sensor'],['sensor','frames']),m:['이미지 센서','48 MP → 12 MP','잡음이 줄어듦','컵 4개 → 양동이 1개'],
 ps:{sensor:'48 MP → 12 MP (4-in-1)',photo:'Less noise · 12 MP'},
 x:'폰의 이미지 센서(빛을 받아 숫자로 바꾸는 판)는 손톱만큼 작습니다. 그 안에 빛을 받는 작은 칸인 화소가 4,800만 개(48 MP)나 들어 있습니다. 칸이 작으면 칸마다 받는 빛이 적어서, 해 질 무렵 사진에 자글자글한 잡음(노이즈)이 생깁니다. 그래서 폰은 이웃한 같은 색 칸 4개를 한 칸처럼 묶어 읽는데, 이것을 픽셀 비닝이라고 합니다. 사진은 12 MP로 작아지지만, 한 칸이 받는 빛은 4배가 되어 깨끗해집니다.',
 k:'작은 컵 4개로 빗물을 받다가, 큰 양동이 하나로 바꾸는 것과 같습니다. 햇빛이 밝을 때는 묶지 않고 48 MP 그대로 찍기도 합니다.',
 f:[['bump','sensor','Dim light'],{n:['sensor','48M tiny pixels']},{n:['sensor','Join 4 → 1']},['sensor','frames','12 MP frame','push'],{n:['frames','Cleaner image']}]},
{t:'여러 장을 합치는 HDR',te:'Merging frames: HDR',se:'The phone merges dark frames that keep the sky with a bright frame that shows the face.',s:'하늘에 맞춘 어두운 사진과 얼굴에 맞춘 밝은 사진을 합쳐, 둘 다 살린다.',show:SHOW,e:act(['sensor','frames'],['frames','npu'],['npu','photo']),m:['프레임 버퍼 → AP','어두운 8장 + 밝은 1장','하늘·얼굴 모두 보임','오려 붙이기'],
 ps:{frames:'8 dark + 1 bright',npu:'Merge = HDR',photo:'Sky and face both OK'},
 x:'민호 뒤로 노을이 지고 있습니다. 하늘은 아주 밝고 얼굴은 어두워서, 한 장으로는 하늘이 하얗게 날아가거나 얼굴이 까맣게 묻힙니다. 그래서 폰은 카메라 앱이 켜져 있는 동안 계속 찍어서, 프레임 버퍼(사진을 잠깐 보관하는 메모리)에 쌓아 둡니다. 셔터를 누르면 하늘에 맞춘 어두운 사진 8장과 얼굴에 맞춘 밝은 사진 1장을 꺼내 합칩니다. 이 합성을 HDR이라 하고, 폰의 두뇌 칩인 AP가 계산합니다.',
 k:'어두운 사진에서는 하늘을, 밝은 사진에서는 얼굴을 오려 붙이는 것과 같습니다. 셔터를 누르기 전부터 찍고 있어서 셔터가 늦게 눌리는 일도 거의 없습니다.',
 f:[{n:['frames','Always saving']},['sensor','frames','Frames'],{n:['frames','Tap! pick 9']},['frames','npu','8 dark + 1 bright','push'],{n:['npu','Line up + merge']},['npu','photo','HDR photo','ack']]},
{t:'밤에도 밝은 야간 모드',te:'Night mode',se:'In the dark the phone takes many frames over a few seconds, lines them up and averages away the noise.',s:'어두우면 몇 초 동안 여러 장을 찍어 위치를 맞추고 평균을 내, 잡음을 지운다.',show:SHOW,e:act(['bump','sensor'],['sensor','frames'],['frames','npu'],['npu','photo']),m:['AP + 자이로','3초 · 16장','밝고 깨끗한 밤 사진','연필 덧그리기'],
 ps:{frames:'16 frames · 3 s',npu:'Line up + average',photo:'Bright night photo'},
 x:'해가 완전히 지고 가로등만 남았습니다. 야간 모드를 켜면 화면에 "3초"가 뜨고, 그동안 폰은 사진을 16장쯤 찍습니다. 손이 조금씩 흔들리므로, 자이로 센서(폰의 기울기를 재는 부품)로 각 장의 위치를 다시 맞춥니다. 여러 장을 겹쳐 평균을 내면, 장마다 제멋대로 생긴 잡음은 서로 묻히고 빛은 모입니다. 16장을 합치면 잡음이 약 4분의 1로 줄어, 눈으로 볼 때보다 밝은 사진이 나옵니다.',
 k:'흐린 연필 선을 여러 번 덧그리면 선은 진해지고, 실수로 찍힌 점들은 묻히는 것과 같습니다.',
 f:[{n:['bump','Hold still · 3 s']},['bump','sensor','Dim light'],['sensor','frames','16 frames','push'],{n:['frames','Drop blurry ones']},['frames','npu','Good frames'],{n:['npu','Line up by gyro']},{n:['npu','Average']},['npu','photo','Bright, clean','ack']]},
{t:'배경을 흐리는 인물 모드',te:'Portrait mode and depth',se:'The phone estimates how far away each point is, then blurs things more the farther they are.',s:'사진의 점마다 거리를 적은 깊이 지도를 만들고, 멀리 있는 것일수록 더 흐린다.',show:SHOW,e:act(['scene','bump'],['bump','sensor'],['frames','npu'],['npu','depth'],['npu','photo']),m:['NPU + 깊이 지도','민호 1.2 m · 나무 10 m','배경만 흐림','두 눈으로 거리 재기'],
 ps:{depth:'Face near · trees far',npu:'Find person (AI)',photo:'Sharp face, soft trees'},
 x:'이번에는 가까이 선 민호의 얼굴은 또렷하고 뒤 나무는 흐린 인물 사진을 찍습니다. 폰 렌즈는 작아서 큰 카메라처럼 배경이 저절로 흐려지지 않습니다. 그래서 폰은 깊이 지도, 즉 사진의 점마다 얼마나 멀리 있는지 적은 지도를 만듭니다. 두 카메라가 조금 다른 위치에서 본 차이로 거리를 재고, 인공지능이 사람의 윤곽을 찾아 다듬습니다. 그다음 1.2 m 앞의 민호는 그대로 두고, 멀리 있는 나무일수록 더 많이 흐립니다.',
 k:'두 눈으로 보면 거리를 알 수 있는 것과 같은 원리입니다. 머리카락이나 안경테 가장자리는 아직 실수가 잦은 곳입니다.',
 f:[['scene','bump','Two views'],{n:['bump','Slightly different']},['frames','npu','Image pair'],{n:['npu','Find person (AI)']},['npu','depth','Distance per point','push'],{n:['depth','White = near']},['npu','photo','Blur by distance','ack']]},
{t:'이 모든 계산이 1초 안에',te:'All done in under a second',se:'The AP’s photo chip and AI chip run every step in under a second, then save a small HEIC or a big RAW.',s:'AP 안의 사진 처리 칩과 인공지능 칩이 1초 안에 모든 계산을 끝내고 파일로 저장한다.',show:SHOW,e:act(['sensor','frames'],['frames','npu'],['npu','depth'],['npu','photo']),m:['AP (ISP + NPU)','1초 안에 완료','HEIC 3 MB','주머니 속 사진관'],
 ps:{npu:'All done in < 1 s',frames:'Buffer cleared',photo:'HEIC 3 MB · RAW 75 MB'},
 x:'셔터를 누르고 사진이 앨범에 뜨기까지 1초도 걸리지 않습니다. 그사이 AP 안의 ISP(사진 처리 칩)는 합성과 잡음 제거를 합니다. NPU(인공지능 계산 칩)는 하늘과 피부를 찾아 따로 다듬는데, 1초에 수십조 번을 계산할 만큼 빠릅니다. 완성된 사진은 보통 HEIC(크기를 줄인 사진 형식)로 약 3 MB입니다. 나중에 직접 보정하고 싶다면 RAW로 저장할 수 있는데, 한 장이 약 75 MB나 됩니다.',
 k:'스마트폰 사진은 "찍는다"기보다 "계산한다"에 가깝습니다. 주머니 속에 아주 빠른 사진관이 하나 들어 있는 셈입니다.',
 f:[['frames','npu','Frames'],{n:['npu','ISP: clean up']},{n:['npu','NPU: sky + skin']},['npu','depth','Depth'],['npu','photo','HEIC 3 MB','ack'],{n:['photo','Or RAW 75 MB']}]}];
const MLAB=['지금 일하는 곳','설정 값','사진 결과','비유'];
"""

VIDEO = ICONS + r"""
const SCALE=.82;
const NODES={cam:{t:'vcam',l:'비디오 카메라',e:'Video camera',tile:'w'},strip:{t:'film',l:'프레임',e:'Frames',tile:'a'},codec:{t:'codec',chip:'H.265',l:'코덱 (압축)',e:'Codec · compressor',tile:'v'},file:{t:'sd',chip:'MP4',l:'동영상 파일',e:'Video file',tile:'b'},mic:{t:'mic',l:'마이크',e:'Microphone',tile:'g'},cloud:{t:'srv',chip:'CDN',l:'스트리밍 서버',e:'Streaming server',tile:'m'},viewer:{t:'mon',scr:'4K',l:'할머니의 화면',e:'Viewer · Grandma',tile:'w'}};
const LAND={cam:[0,.05],strip:[.33,.05],codec:[.66,.05],file:[1,.05],mic:[.3,.95],cloud:[.68,.95],viewer:[1,.95]};
const PORT={cam:[.14,0],strip:[.84,.1],codec:[.56,.36],mic:[.1,.46],file:[.88,.62],cloud:[.36,.8],viewer:[.86,1]};
const ZONES=[];
const ALL=[['cam','strip'],['strip','codec'],['mic','codec'],['codec','file'],['file','cloud'],['cloud','viewer']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const SHOW=['cam','strip','codec','file','mic','cloud','viewer'];
const STEPS=[
{t:'동영상은 빠르게 넘기는 사진',te:'Video is a fast series of photos',se:'A video is many still frames shown quickly; 30 per second already looks like smooth motion.',s:'동영상은 사진을 1초에 수십 장씩 빠르게 넘겨 움직이는 것처럼 보이게 한 것이다.',show:SHOW,e:act(['cam','strip']),m:['카메라','30 fps','1분 = 1,800장','책 모서리 그림'],
 ps:{cam:'30 fps',strip:'1,800 frames / min',file:'Not saved yet'},
 x:'공원에서 하준이가 공을 차는 모습을 1분 동안 찍어 봅니다. 동영상 카메라는 사실 사진을 아주 빠르게 연달아 찍습니다. 한 장 한 장을 프레임이라 하고, 1초에 찍는 프레임 수를 fps라고 합니다. 30 fps로 1분을 찍으면 사진이 1,800장 생깁니다. 영화는 보통 24 fps를 쓰고, 빠른 운동 경기는 60 fps로 찍으면 더 부드럽습니다.',
 k:'책 모서리에 그림을 그려 빠르게 넘기면 움직이는 것처럼 보이는 것과 같습니다. 슬로모션은 240 fps처럼 아주 많이 찍어 천천히 트는 것으로, 1초가 8초로 늘어납니다.',
 f:[{n:['cam','Record']},['cam','strip','Frame 1'],['cam','strip','Frame 2'],['cam','strip','Frame 3'],{n:['strip','30 every second']},{n:['cam','Slow-mo: 240 fps']}]},
{t:'셔터는 프레임 수의 두 배 분의 1',te:'The 180° shutter rule',se:'Set the shutter to about 1 over twice the frame rate, like 1/50 s at 24 fps, for natural motion.',s:'24 fps면 셔터를 1/50초로. 살짝 번져야 움직임이 자연스럽다.',show:SHOW,e:act(['cam','strip']),m:['카메라','24 fps · 1/50초','부드러운 움직임','붓 자국'],
 ps:{cam:'24 fps · 1/50 s',strip:'Ball: soft motion blur',file:'Smooth motion'},
 x:'셔터 속도는 프레임 한 장이 빛을 받는 시간입니다. 영상에서는 공처럼 움직이는 것이 살짝 번져야 오히려 자연스럽게 보입니다. 그래서 셔터를 "1 ÷ (fps × 2)"초로 맞추는 180도 셔터 규칙을 씁니다. 24 fps라면 1/50초쯤이고, 30 fps라면 1/60초입니다. 셔터가 1/1000초처럼 너무 빠르면 공이 프레임마다 뚝뚝 끊겨 보입니다.',
 k:'붓으로 그은 선이 살짝 번져야 속도감이 느껴지는 것과 같습니다. 한낮에 너무 밝으면 셔터를 바꾸지 말고 ND 필터(렌즈용 선글라스)로 빛을 줄입니다.',
 f:[{n:['cam','Shutter 1/50 s']},['cam','strip','Soft blur','push'],{n:['strip','Smooth motion']},{n:['cam','Try 1/1000 s']},['cam','strip','Choppy'],{n:['cam','Back to 1/50 s']}]},
{t:'해상도가 정하는 데이터 양',te:'Resolution sets the data size',se:'A 4K frame has four times the pixels of 1080p, so one raw minute of 4K is over 20 GB.',s:'4K는 1080p보다 화소가 4배 많아서, 압축하지 않으면 1분에 20 GB가 넘는다.',show:SHOW,e:act(['cam','strip'],['strip','codec']),m:['프레임','4K · 830만 화소','1분에 22 GB','모자이크 타일'],
 ps:{strip:'4K = 8.3 MP per frame',codec:'Raw: 370 MB/s',file:'Raw: 22 GB / min'},
 x:'해상도는 프레임 한 장에 들어가는 화소(점)의 수입니다. 1080p(풀 HD)는 한 장에 약 200만 화소입니다. 4K는 약 830만 화소로, 1080p보다 4배 많습니다. 압축하지 않고 4K를 30 fps로 찍으면 1초에 약 370 MB가 쌓입니다. 하준이의 1분 영상이 22 GB가 넘는 셈이라, 이대로는 휴대폰에 몇 개 담지도 못합니다.',
 k:'해상도는 모자이크 타일의 개수와 같습니다. 타일이 많을수록 그림은 섬세하지만, 옮겨야 할 짐도 그만큼 늘어납니다.',
 f:[{n:['strip','1080p: 2 MP']},{n:['strip','4K: 8.3 MP']},['strip','codec','12 MB / frame','push'],{n:['codec','370 MB every second']},{n:['codec','Too big!']}]},
{t:'코덱은 바뀐 부분만 적는다',te:'Codecs save only the changes',se:'The codec stores a full keyframe now and then, and for the frames in between it saves only what changed.',s:'코덱은 가끔 전체 그림을 저장하고, 그 사이 프레임은 바뀐 부분만 적는다.',show:SHOW,e:act(['strip','codec'],['codec','file']),m:['코덱','H.265','약 1/30 크기','바뀐 것만 적기'],
 ps:{strip:'Keyframe + changes',codec:'H.265 · about 1/30',file:'4K30 · 100 Mbps'},
 x:'코덱은 영상을 작게 줄이는(압축하는) 프로그램이나 칩으로, 앞뒤 프레임이 거의 같다는 점을 이용합니다. 1초에 한 번쯤은 그림 전체를 담은 키프레임을 저장합니다. 그 사이 프레임에는 "공이 오른쪽으로 조금 움직였다"처럼 바뀐 부분만 적습니다(차이 프레임). 이렇게 하면 크기가 약 30분의 1로 줄어듭니다. 요즘 많이 쓰는 H.265 코덱은 예전 H.264와 같은 화질을 절반 크기로 냅니다.',
 k:'매일 반 사진을 새로 그리지 않고 "오늘은 하준이 자리만 바뀜"이라고 적어 두는 것과 같습니다. 영상 중간으로 건너뛸 때 잠깐 멈칫하는 것은, 가까운 키프레임부터 다시 계산하기 때문입니다.',
 f:[['strip','codec','Frame 1'],{n:['codec','Keyframe: full']},['strip','codec','Frame 2'],{n:['codec','Ball moved 3 px']},['strip','codec','Frames 3–30'],{n:['codec','Changes only']},['codec','file','Small file','push']]},
{t:'비트레이트가 파일 크기를 정한다',te:'Bitrate sets the file size',se:'Bitrate is data per second: 100 Mbps is about 750 MB a minute, and sound is stored alongside with timestamps.',s:'1초에 쓰는 데이터 양이 파일 크기를 정하고, 소리는 시각표와 함께 담긴다.',show:SHOW,e:act(['strip','codec'],['mic','codec'],['codec','file']),m:['코덱 + 마이크 → 파일','100 Mbps','1분에 750 MB','수도꼭지'],
 ps:{mic:'Sound · 48 kHz',codec:'Video + sound in sync',file:'4K30 · 750 MB / min'},
 x:'비트레이트는 영상 1초에 쓰는 데이터 양으로, 단위는 Mbps(1초에 몇 메가비트)입니다. 100 Mbps는 1초에 약 12.5 MB이고, 1분이면 약 750 MB가 됩니다. 비트레이트를 낮추면 파일은 작아지지만, 공이 빨리 움직이는 장면이 뭉개질 수 있습니다. 소리는 마이크가 1초에 48,000번 재서 따로 압축합니다. MP4 파일은 영상과 소리 조각마다 재생 시각을 붙여, 공을 차는 순간과 "뻥" 소리가 딱 맞게 합니다.',
 k:'비트레이트는 수도꼭지를 얼마나 여는지와 같습니다. 많이 열면 물(화질)이 넉넉하지만, 통(저장 공간)이 빨리 찹니다.',
 f:[{n:['mic','48,000 samples/s']},{p:[['strip','codec','Video'],['mic','codec','Sound']]},{n:['codec','Time stamps']},['codec','file','MP4 = video + sound','push'],{n:['file','100 Mbps × 60 s']},{n:['file','≈ 750 MB / min']}]},
{t:'흔들림을 지우는 손떨림 보정',te:'Stabilization',se:'A gyro measures the shake, and the camera moves the lens or shifts its crop to cancel it.',s:'자이로 센서가 흔들림을 재고, 렌즈를 움직이거나 화면을 조금 잘라 옮겨 흔들림을 지운다.',show:SHOW,e:act(['cam','strip'],['strip','codec']),m:['카메라 (자이로)','EIS · 10% 크롭','흔들림 없는 영상','물컵 든 손'],
 ps:{cam:'Gyro + OIS + EIS on',strip:'Steady · 10% crop',file:'Steady walking shot'},
 x:'하준이를 따라 걸으며 찍으면 화면이 출렁입니다. 카메라 속 자이로 센서(기울기를 재는 부품)가 흔들림을 1초에 수천 번 잽니다. 광학식 보정(OIS)은 렌즈를 흔들림의 반대 방향으로 살짝 움직입니다. 전자식 보정(EIS)은 화면 가장자리를 조금 남겨 두고, 프레임마다 잘라 내는 위치를 옮겨 화면을 고정합니다. 그래서 보정을 강하게 켜면 화면이 약 10% 좁아집니다.',
 k:'물이 가득 든 컵을 들고 걸을 때, 손목으로 흔들림을 받아 내는 것과 같습니다.',
 f:[{n:['cam','Walking: shaky']},{n:['cam','Gyro: tilt 0.8°']},{n:['cam','OIS: move lens']},['cam','strip','Shaky frames'],{n:['strip','EIS: shift crop']},['strip','codec','Steady video','push']]},
{t:'스트리밍은 속도에 맞춰 화질을 바꾼다',te:'Streaming adapts the quality',se:'The server cuts the video into short chunks at several qualities, and the player picks what its connection can handle.',s:'서버는 영상을 짧은 조각으로 나눠 여러 화질로 준비하고, 재생기는 인터넷 속도에 맞는 화질을 고른다.',show:SHOW,e:act(['codec','file'],['file','cloud'],['cloud','viewer']),m:['스트리밍 서버 → 화면','4K → 720p','멈추지 않음','트럭 대신 오토바이'],
 ps:{file:'Uploaded once',cloud:'4 s chunks · 4 qualities',viewer:'Slow Wi-Fi → 720p'},
 x:'하준이 영상을 동영상 사이트에 올려 할머니께 보냅니다. 서버는 영상을 4K부터 480p까지 여러 화질로 다시 만들고, 각각을 몇 초짜리 조각으로 자릅니다. 할머니 폰의 재생기는 조각 하나를 받을 때마다 인터넷 속도를 잽니다. 와이파이가 빠르면 4K 조각을 받다가, 속도가 떨어지면 다음 조각부터 720p로 낮춥니다. 그래서 영상은 멈추지 않고 화질만 잠깐 바뀝니다.',
 k:'길이 막히면 큰 트럭 대신 작은 오토바이로 바꿔 배달하는 것과 같습니다. 재생기는 앞으로 볼 몇십 초 분량을 미리 받아 두어 끊김을 막습니다.',
 f:[['file','cloud','Upload'],{n:['cloud','4K · 1080p · 720p · 480p']},['cloud','viewer','4K chunk','push'],{n:['viewer','Fast Wi-Fi: 4K']},{n:['viewer','Speed drops']},['cloud','viewer','720p chunk','push'],{n:['viewer','No pause']}]}];
const MLAB=['지금 일하는 곳','설정 값','영상 결과','비유'];
"""

out.update({
    "color": lesson(TPL, title="색과 화이트밸런스", h1="흰 셔츠는 왜 주황색으로 찍힐까",
                    lead="거실 전구 아래 흰 셔츠를 입은 지수를 찍으며, 빛의 색(색온도)과 흰색을 되찾는 화이트밸런스를 7단계로 따라가 보세요.",
                    aria="색온도와 화이트밸런스 구성도", note="색온도와 색 값은 이해를 돕기 위한 대표적인 예시입니다.",
                    rtitle="Color & White Balance", data=COLOR),
    "phonecam": lesson(TPL, title="스마트폰 카메라", h1="작은 폰은 어떻게 좋은 사진을 찍을까",
                       lead="저녁 공원에서 친구 민호를 찍으며, 렌즈 세 개와 작은 센서, 그리고 1초 안에 끝나는 계산을 7단계로 따라가 보세요.",
                       aria="스마트폰 카메라 구성도", note="배율, 화소 수, 파일 크기는 최신 스마트폰 기준 대표적인 예시입니다.",
                       rtitle="Smartphone Cameras", data=PHONECAM),
    "video": lesson(TPL, title="동영상의 원리", h1="동영상은 어떻게 찍고 저장하고 보낼까",
                    lead="공을 차는 하준이를 1분 동안 찍어 할머니께 보내기까지. 프레임, 셔터, 해상도, 코덱, 비트레이트, 손떨림 보정, 스트리밍을 7단계로 따라가 보세요.",
                    aria="동영상 촬영과 전송 구성도", note="비트레이트와 파일 크기는 일반적인 4K 촬영 기준 대략값입니다.",
                    rtitle="How Video Works", data=VIDEO),
})
