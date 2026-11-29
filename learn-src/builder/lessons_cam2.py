# Camera lessons, part 2: lenses, focus & depth of field, sensor size.
# ICONS is shared by the three lessons (scene, lenses, camera body, photo frame, sensors, pixels ...).

ICONS = r"""
const PHO=o=>{const z=o.z||1,k=o.k||1,bg=o.bg||1,nt=!!o.nt,lo=o.dr==='lo',sx=o.x||45;let d='';
 const blur=(v,c,dir)=>{if(!v)return c;const fid='pf'+(dir?'s':'')+Math.round(v*10);d+=`<filter id="${fid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="${dir?v+' '+(v*.15).toFixed(2):v}"/></filter>`;return `<g filter="url(#${fid})">${c}</g>`};
 const sk=nt?['#18213c','#34416c']:lo?['#ffffff','#f6f9fb']:['#79bbf0','#d6eeff'],gid='psk'+(nt?'n':lo?'w':'d');
 d+=`<linearGradient id="${gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${sk[0]}"/><stop offset="1" stop-color="${sk[1]}"/></linearGradient>`;
 let back='',bgG='',sub='';
 if(o.wall){const D=(x,y)=>{const nx=(x-45)/45,ny=(y-30)/45,f=1-o.gd*(nx*nx+ny*ny);return [45+(x-45)*f,30+(y-30)*f]},pl=pts=>'M'+pts.map(p=>p[0].toFixed(1)+' '+p[1].toFixed(1)).join('L');
  back=`<rect x="-20" y="-20" width="130" height="100" fill="#ead9bf"/>`;let ln='',win='';
  for(let x=-5;x<=95;x+=10){const p=[];for(let y=-6;y<=66;y+=6)p.push(D(x,y));ln+=pl(p)}
  for(let y=-4;y<=64;y+=8){const p=[];for(let x=-6;x<=96;x+=6)p.push(D(x,y));ln+=pl(p)}
  for(let x=0;x<90;x+=10)for(let y=0;y<60;y+=8){const c=D(x+5,y+4),f=1-o.gd*(((x+5-45)/45)**2+((y+4-30)/45)**2);win+=`<rect x="${(c[0]-2.6*f).toFixed(1)}" y="${(c[1]-2*f).toFixed(1)}" width="${(5.2*f).toFixed(1)}" height="${(4*f).toFixed(1)}" fill="#86bfe6"/>`}
  back+=win+`<path d="${ln}" fill="none" stroke="#7a5b3e" stroke-width="1"/>`}
 else{back=`<rect x="-300" y="-300" width="690" height="341" fill="url(#${gid})"/>`;
  const sun=nt?`<circle cx="70" cy="12" r="3.5" fill="#f1eec8"/>`:lo?'':`<circle cx="70" cy="12" r="5" fill="#ffd34d"/>`;
  let mt='M-160 40',sn='';for(let i=0,x=-160;x<260;i++,x+=18){const h=[12,20,14,23,10,17][i%6];mt+=`L${x+9} ${40-h}L${x+18} ${40-h*.35}`;if(h>18&&!nt&&!lo)sn+=`<path d="M${x+5.5} ${40-h*.7}L${x+9} ${40-h}L${x+12.5} ${40-h*.7}L${x+10} ${40-h*.76}L${x+8} ${40-h*.68}Z" fill="#fff"/>`}
  mt+='L260 40Z';let tr='';for(let x=-150;x<250;x+=11)tr+=`<path d="M${x} 41L${x+2.4} ${34.5-(x*7%3)}L${x+4.8} 41Z" fill="${nt?'#16301f':lo?'#cfd9cf':'#3d7a4b'}"/>`;
  bgG=`<g transform="translate(45 40) scale(${bg}) translate(-45 -40)">${sun}<path d="${mt}" fill="${nt?'#2a3858':lo?'#e6edf3':'#7c9bc4'}"/>${sn}${tr}</g>`;
  bgG=blur(o.bb,bgG)+`<rect x="-300" y="40" width="690" height="300" fill="${nt?'#1d3727':lo?'#14261b':'#88c67b'}"/><rect x="-300" y="40" width="690" height="2.5" fill="${nt?'#152a1d':'#5f9e58'}" opacity=".7"/>`;
  if(o.bk){const b=o.bk;[[10,22,4],[23,31,3],[64,27,5],[80,15,3.5],[55,9,3],[35,15,2.6],[88,32,4]].forEach(([x,y,r])=>bgG+=`<circle cx="${x}" cy="${y}" r="${(r*b).toFixed(1)}" fill="#fff6c9" opacity=".5" stroke="#fff" stroke-opacity=".6" stroke-width=".4"/>`)}}
 if(o.sub==='f'){sub=`<g transform="translate(${sx} 46) scale(${k})"><path d="M0 1C1.2 8 -1 14 0 26" stroke="#2f8f5b" stroke-width="1.2" fill="none"/><path d="M0 11q4 -1 5.5 -4.5q-4.4 0 -5.5 4.5z" fill="#5ec393"/>`+
   [0,1,2,3,4,5].map(i=>{const a=i*60,x=(Math.cos(a*Math.PI/180)*2.7).toFixed(2),y=(Math.sin(a*Math.PI/180)*2.7).toFixed(2);return `<ellipse cx="${x}" cy="${y}" rx="2.2" ry="1.5" transform="rotate(${a} ${x} ${y})" fill="#ff8fa3" stroke="#c4506a" stroke-width=".3"/>`}).join('')+
   `<circle r="1.5" fill="#ffc233"/>${o.pk?'<circle r="5" fill="none" stroke="#ff3b30" stroke-width=".7"/>':''}</g>`}
 else if(o.sub==='p'){const body='M-8 31V12Q-8 6 0 6Q8 6 8 12V31Z';
  sub=`<g transform="translate(${sx} 30) scale(${k*1.4})"><path d="${body}" fill="#3c82e0"/><path d="M0 6Q8 6 8 12V31H0Z" fill="#2a62b0" opacity=".5"/><rect x="-1.6" y="3" width="3.2" height="4" fill="#e7b088"/><circle r="4.3" fill="#f2c39b"/><path d="M-4.4 -.4Q-4.6 -5.2 0 -5.2Q4.6 -5.2 4.4 -.4Q2 -2.8 -4.4 -.4Z" fill="#3a2a20"/><circle cx="-1.6" cy=".6" r=".5" fill="#1b2a22"/><circle cx="1.6" cy=".6" r=".5" fill="#1b2a22"/>`+
   (o.pk?`<path d="${body}" fill="none" stroke="#ff3b30" stroke-width=".8"/><circle r="4.4" fill="none" stroke="#ff3b30" stroke-width=".8"/>`:'')+
   (o.eye?`<rect x="-5.6" y="-6" width="11.2" height="11" fill="none" stroke="#2ee58a" stroke-width=".7"/><rect x="-2.8" y="-.6" width="2.4" height="2.4" fill="none" stroke="#2ee58a" stroke-width=".7"/>`:'')+`</g>`}
 let all=`<g transform="translate(45 46) scale(${z}) translate(-45 -46)">${back}${bgG}${blur(o.sb,sub)}</g>`;
 if(o.sh)all=blur(o.sh,all,1);
 if(lo)all+=`<rect x="0" y="40" width="90" height="20" fill="#000" opacity=".45"/>`;
 if(nt)all+=`<rect width="90" height="60" fill="#0a1030" opacity=".3"/>`;
 if(o.nz){let r=7;const R=()=>(r=(r*16807)%2147483647)/2147483647,C=['#ff6b6b','#6be08a','#6b9bff','#ffffff','#000000'];for(let i=0;i<o.nz;i++)all+=`<rect x="${(R()*90).toFixed(1)}" y="${(R()*60).toFixed(1)}" width="1.1" height="1.1" fill="${C[Math.floor(R()*5)]}" opacity=".8"/>`}
 if(o.crop)all+=`<rect x="15" y="10" width="60" height="40" fill="none" stroke="#ffc233" stroke-width="1" stroke-dasharray="2.5 1.5"/>`;
 return `<defs>${d}</defs>${all}`};
const DEV_EXTRA=(n,s)=>{let g='',top;const f1=v=>(+v).toFixed(1),T=(u,v)=>`translate(${f1(u-v)} ${f1((u+v)*ISO)})`;
 if(n.t==='scn'){const pz=s*.16;
  g=csh(s*.18,s*.18)+box(s*.16,s*.16,pz,0,['#e9845a','#c8643c','#a24d2c'],{top:`<ellipse cx="0" cy="0" rx="${s*.12}" ry="${s*.12}" fill="#6b4a2f"/>`})+
   `<path d="M0 ${-pz-s*.05}C${s*.02} ${-pz-s*.25} ${-s*.03} ${-pz-s*.35} 0 ${-pz-s*.5}" stroke="#2f8f5b" stroke-width="2.4" fill="none" stroke-linecap="round"/>`+
   `<path d="M0 ${-pz-s*.25}q${s*.14} ${-s*.04} ${s*.16} ${-s*.14}q${-s*.12} ${-s*.02} ${-s*.16} ${s*.14}z" fill="#5ec393" stroke="#1b2a22" stroke-width="1"/>`;
  const fy=-pz-s*.58;for(let i=0;i<6;i++){const a=i*Math.PI/3;g+=`<ellipse cx="${(Math.cos(a)*s*.09).toFixed(1)}" cy="${(fy+Math.sin(a)*s*.09).toFixed(1)}" rx="${s*.07}" ry="${s*.05}" transform="rotate(${i*60} ${(Math.cos(a)*s*.09).toFixed(1)} ${(fy+Math.sin(a)*s*.09).toFixed(1)})" fill="#ff8fa3" stroke="#1b2a22" stroke-width="1"/>`}
  g+=`<circle cx="0" cy="${fy}" r="${s*.055}" fill="#ffc233" stroke="#1b2a22" stroke-width="1"/>`;
  const hx=s*.3,hy=-s*.02;g=`<path class="ol" d="M${hx-s*.2} ${hy}L${hx} ${hy-s*.26}L${hx+s*.2} ${hy}Z" fill="#7c9bc4"/><path d="M${hx-s*.06} ${hy-s*.18}L${hx} ${hy-s*.26}L${hx+s*.06} ${hy-s*.18}Z" fill="#fff"/>`+g;
  const sx=-s*.42,sy=-s*.72;g+=`<circle cx="${sx}" cy="${sy}" r="${s*.1}" fill="#ffc233" stroke="#1b2a22" stroke-width="1.2"/>`+[...Array(8)].map((_,i)=>{const a=i*Math.PI/4;return `<path d="M${(sx+Math.cos(a)*s*.14).toFixed(1)} ${(sy+Math.sin(a)*s*.14).toFixed(1)}L${(sx+Math.cos(a)*s*.2).toFixed(1)} ${(sy+Math.sin(a)*s*.2).toFixed(1)}" stroke="#f5a300" stroke-width="2" stroke-linecap="round"/>`}).join('');
  return {g,top:fy-s*.18}}
 if(n.t==='lens'){const r=s*(n.r||.32),ry=r*ISO,h=s*(n.L||.5),W=!!n.wht,body=W?'#eef1f3':'#2a3138',rib=W?'#9aa6af':'#59646e',fe=n.fe||.8;
  const band=(y0,y1,f)=>`<path d="M${f1(-r)} ${f1(y1)}V${f1(y0)}A${f1(r)} ${f1(ry)} 0 0 0 ${f1(r)} ${f1(y0)}V${f1(y1)}A${f1(r)} ${f1(ry)} 0 0 1 ${f1(-r)} ${f1(y1)}Z" fill="${f}"/>`;
  const ribs=(y0,y1)=>{let p='';for(let i=-7;i<=7;i++){const x=r*i/8,c=ry*Math.sqrt(1-(i/8)**2);p+=`M${f1(x)} ${f1(y0+c)}V${f1(y1+c)}`}return `<path d="${p}" stroke="#3a434b" stroke-width="1.1"/>`};
  g=`<ellipse class="sh" cx="0" cy="${f1(ry*.35)}" rx="${f1(r*1.12)}" ry="${f1(ry*.85)}"/><path class="ol" d="M${f1(-r)} ${f1(-h)}V0A${f1(r)} ${f1(ry)} 0 0 0 ${f1(r)} 0V${f1(-h)}Z" fill="${body}"/>`+
   band(0,-s*.045,'#b9c2c9');
  const rings=n.zm?[[.2,.42],[.55,.8]]:[[.42,.7]];
  for(const[a,b]of rings)g+=band(-h*a,-h*b,'#15191c')+ribs(-h*a,-h*b);
  g+=`<path d="M${f1(-r)} ${f1(-h*.9)}A${f1(r)} ${f1(ry)} 0 0 0 ${f1(r)} ${f1(-h*.9)}" fill="none" stroke="${n.rc||'#e5484d'}" stroke-width="1.8"/>`+
   `<path d="M${f1(r*.35)} ${f1(-h)}V0A${f1(r)} ${f1(ry)} 0 0 0 ${f1(r)} 0V${f1(-h)}Z" fill="#000" opacity=".16"/>`;
  if(n.txt){const ty=(n.zm?-h*.48:-h*.22)+ry*.92;g+=`<text x="${f1(-r*.08)}" y="${f1(ty)}" text-anchor="middle" dominant-baseline="central" style="font:700 ${f1(s*.1)}px 'Space Grotesk',sans-serif;fill:${W?'#30363c':'#e8edf1'}">${n.txt}</text>`}
  const ap=n.ap||.36,hx=[...Array(6)].map((_,i)=>{const a=i*Math.PI/3+Math.PI/6;return `${f1(Math.cos(a)*r*ap)},${f1(-h+Math.sin(a)*r*ap*ISO)}`}).join(' ');
  g+=`<ellipse class="ol" cx="0" cy="${f1(-h)}" rx="${f1(r)}" ry="${f1(ry)}" fill="#1b2128"/><ellipse cx="0" cy="${f1(-h)}" rx="${f1(r*fe)}" ry="${f1(ry*fe)}" fill="#3c82e0"/><ellipse cx="0" cy="${f1(-h)}" rx="${f1(r*fe*.7)}" ry="${f1(ry*fe*.7)}" fill="#2f6fd6"/>`+
   `<polygon points="${hx}" fill="#0b1117" stroke="#9fc4f5" stroke-width="1"/><ellipse cx="${f1(-r*.35)}" cy="${f1(-h-ry*.35)}" rx="${f1(r*.22)}" ry="${f1(ry*.14)}" fill="#fff" opacity=".55" transform="rotate(-12 ${f1(-r*.35)} ${f1(-h-ry*.35)})"/>`;
  return {g,top:-h-ry}}
 if(n.t==='cam'){const U=s*.38,V=s*.15,Z=s*.32,W2=2*U,cx=W2*.4,cy=Z*.56,R=Z*.36;
  const lf=`<rect x="${f1(W2*.74)}" y="${f1(Z*.06)}" width="${f1(W2*.22)}" height="${f1(Z*.88)}" rx="${f1(s*.03)}" fill="#15191c"/>`+
   [0,1,2,3].map(i=>`<path d="M${f1(W2*.77)} ${f1(Z*(.22+i*.17))}H${f1(W2*.93)}" stroke="#30373e" stroke-width="1.2"/>`).join('')+
   `<circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(R*1.18)}" fill="#1b1f23"/><circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(R)}" fill="#c9d1d8" stroke="#8a959e" stroke-width="1"/><circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(R*.8)}" fill="#0b0f13"/>`+
   `<rect x="${f1(cx-R*.5)}" y="${f1(cy-R*.34)}" width="${f1(R)}" height="${f1(R*.68)}" fill="#5d4fb3"/><path d="M${f1(cx-R*.5)} ${f1(cy+R*.1)}L${f1(cx-R*.1)} ${f1(cy-R*.34)}H${f1(cx+R*.1)}L${f1(cx-R*.5)} ${f1(cy+R*.3)}Z" fill="#9fc4f5" opacity=".55"/>`+
   `<circle cx="${f1(W2*.1)}" cy="${f1(Z*.18)}" r="${f1(s*.02)}" fill="#e5484d"/>`;
  g=csh(U,V)+box(U,V,Z,0,DARK,{lf,top:`<ellipse cx="${f1(-U*.6)}" cy="0" rx="${f1(s*.07)}" ry="${f1(s*.07)}" fill="#1b1f23" stroke="#6b757e" stroke-width="1"/>`})+
   `<g transform="${T(-U*.12,0)}">${box(U*.3,V*.85,Z*.3,Z,DARK,{lf:`<rect x="${f1(U*.15)}" y="${f1(Z*.06)}" width="${f1(U*.3)}" height="${f1(Z*.14)}" rx="1" fill="#15191c"/>`})}</g>`+
   `<g transform="${T(U*.6,V*.1)}">${box(s*.04,s*.04,s*.03,Z,['#e5484d','#b8383c','#8f2a2e'])}</g>`;
  return {g,top:-(U+V)*ISO-Z*1.3}}
 if(n.t==='pic'){const w=s*1.12,h=w*.68,z0=s*.1,y0=-z0-h,x0=-w/2,dx=s*.05,dy=-s*.035,m=s*.045;
  const img=`<image x="${f1(x0+m)}" y="${f1(y0+m)}" width="${f1(w-2*m)}" height="${f1(h-2*m)}" preserveAspectRatio="none" href="data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 90 60" width="360" height="240" preserveAspectRatio="xMidYMid slice">${PHO(n)}</svg>`)}"/>`;
  g=csh(s*.3,s*.14)+box(s*.26,s*.05,s*.03,0,DARK)+box(s*.05,s*.03,z0+s*.02,s*.03,DARK)+
   `<path class="ol" d="M${f1(x0)} ${f1(y0)}l${f1(dx)} ${f1(dy)}h${f1(w)}v${f1(h)}l${f1(-dx)} ${f1(-dy)}Z" fill="#2b3036"/>`+
   `<rect class="ol" x="${f1(x0)}" y="${f1(y0)}" width="${f1(w)}" height="${f1(h)}" rx="2" fill="#f7f4ee"/>`+img+
   `<rect x="${f1(x0+m)}" y="${f1(y0+m)}" width="${f1(w-2*m)}" height="${f1(h-2*m)}" fill="none" stroke="#2b3036" stroke-width="1"/>`;
  return {g,top:y0+dy}}
 if(n.t==='per'){const bw=s*.15,bh=s*.4,hr=s*.13,hy=-bh-hr*.85;
  g=csh(s*.15,s*.15)+`<path class="ol" d="M${f1(-bw)} 0V${f1(-bh+bw*.7)}Q${f1(-bw)} ${f1(-bh)} 0 ${f1(-bh)}Q${f1(bw)} ${f1(-bh)} ${f1(bw)} ${f1(-bh+bw*.7)}V0A${f1(bw)} ${f1(bw*ISO)} 0 0 1 ${f1(-bw)} 0Z" fill="#3c82e0"/>`+
   `<path d="M0 ${f1(-bh)}Q${f1(bw)} ${f1(-bh)} ${f1(bw)} ${f1(-bh+bw*.7)}V0A${f1(bw)} ${f1(bw*ISO)} 0 0 1 0 ${f1(bw*ISO)}Z" fill="#000" opacity=".18"/>`+
   `<circle class="ol" cx="0" cy="${f1(hy)}" r="${f1(hr)}" fill="#f2c39b"/><path d="M${f1(-hr*1.02)} ${f1(hy-hr*.1)}Q${f1(-hr*1.05)} ${f1(hy-hr*1.15)} 0 ${f1(hy-hr*1.1)}Q${f1(hr*1.05)} ${f1(hy-hr*1.15)} ${f1(hr*1.02)} ${f1(hy-hr*.1)}Q${f1(hr*.4)} ${f1(hy-hr*.7)} ${f1(-hr*1.02)} ${f1(hy-hr*.1)}Z" fill="#3a2a20"/>`+
   `<circle cx="${f1(-hr*.38)}" cy="${f1(hy+hr*.15)}" r="${f1(hr*.11)}" fill="#1b2a22"/><circle cx="${f1(hr*.38)}" cy="${f1(hy+hr*.15)}" r="${f1(hr*.11)}" fill="#1b2a22"/>`+
   `<path d="M${f1(-hr*.3)} ${f1(hy+hr*.5)}Q0 ${f1(hy+hr*.7)} ${f1(hr*.3)} ${f1(hy+hr*.5)}" fill="none" stroke="#a65a3a" stroke-width="1.2" stroke-linecap="round"/>`;
  return {g,top:hy-hr*1.2}}
 if(n.t==='tree'){const pine=(x,y,h,w)=>{let p=`<rect class="olt" x="${f1(x-w*.12)}" y="${f1(y-h*.22)}" width="${f1(w*.24)}" height="${f1(h*.24)}" fill="#8a5a36"/>`;
   for(const[a,b,c]of[[.18,.62,1],[.45,.95,.75]]){const yb=y-h*a,yt=y-h*b,ww=w*c;p+=`<path class="ol" d="M${f1(x)} ${f1(yt)}L${f1(x+ww)} ${f1(yb)}Q${f1(x)} ${f1(yb+ww*.5)} ${f1(x-ww)} ${f1(yb)}Z" fill="#4fae6a"/><path d="M${f1(x)} ${f1(yt)}L${f1(x+ww)} ${f1(yb)}Q${f1(x+ww*.5)} ${f1(yb+ww*.4)} ${f1(x)} ${f1(yb+ww*.5)}Z" fill="#1f5a33" opacity=".4"/>`}return p};
  g=csh(s*.3,s*.2)+pine(-s*.22,-s*.04,s*.62,s*.17)+pine(s*.2,-s*.1,s*.52,s*.15)+pine(0,s*.08,s*.8,s*.21);return {g,top:s*.08-s*.8}}
 if(n.t==='afs'){const A=s*.36,L=s*.27;const C=['#e5484d','#2ebd6b','#2ebd6b','#3c82e0'];let px='';const k=6,c=2*L*.9/k;
  for(let j=0;j<k;j++)for(let i=0;i<k;i++)px+=`<rect x="${f1(-L*.9+i*c+.5)}" y="${f1(-L*.9+j*c+.5)}" width="${f1(c-1)}" height="${f1(c-1)}" fill="${C[(j%2)*2+(i%2)]}" opacity=".55"/>`;
  for(let j=0;j<3;j++)for(let i=0;i<3;i++){const on=i===1&&j===1,w=L*.34;px+=`<rect x="${f1(-L*.62+i*L*.62-w/2+L*.0)}" y="${f1(-L*.62+j*L*.62-w/2)}" width="${f1(w)}" height="${f1(w)}" fill="${on?'#2ee58a':'none'}" fill-opacity=".35" stroke="${on?'#2ee58a':'#d9ffe9'}" stroke-width="${on?2:1}"/>`}
  g=csh(A,A)+box(A,A,s*.05,0,PCB)+box(L,L,s*.06,s*.05,['#e0b450','#c39433','#a27a25'],{top:`<rect x="${f1(-L*.94)}" y="${f1(-L*.94)}" width="${f1(L*1.88)}" height="${f1(L*1.88)}" fill="#11161b"/>`+px});return {g,top:-(A+A)*ISO-s*.11}}
 if(n.t==='plate'){const A=s*.42,B=s*.3,U=n.w*s*.01,V=n.h*s*.01,p=s*.025;
  const sg=`<defs><linearGradient id="sensg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b2350"/><stop offset=".42" stop-color="#3e6fb4"/><stop offset=".5" stop-color="#8b5cc8"/><stop offset=".6" stop-color="#2f8f8a"/><stop offset="1" stop-color="#1b2a44"/></linearGradient></defs>`;
  const ref=n.w<36?`<rect x="${f1(-s*.36)}" y="${f1(-s*.24)}" width="${f1(s*.72)}" height="${f1(s*.48)}" fill="none" stroke="#d4ffe6" stroke-width="1.2" stroke-dasharray="4 3"/>`:'';
  g=csh(A,B)+box(A,B,s*.05,0,PCB,{top:ref})+box(U+p,V+p,s*.035,s*.05,['#e0b450','#c39433','#a27a25'],{top:sg+`<rect x="${f1(-U)}" y="${f1(-V)}" width="${f1(2*U)}" height="${f1(2*V)}" fill="url(#sensg)"/><path d="M${f1(-U*.6)} ${f1(V)}L${f1(U*.2)} ${f1(-V)}" stroke="#fff" stroke-opacity=".28" stroke-width="${f1(Math.max(1,U*.25))}"/>`});
  return {g,top:-(A+B)*ISO-s*.09}}
 if(n.t==='pxv'){const A=s*.34,k=n.k||4,c=2*A*.92/k,C=['#e5484d','#2ebd6b','#2ebd6b','#3c82e0'];let t='';
  for(let j=0;j<k;j++)for(let i=0;i<k;i++){const q=n.bin?(Math.floor(j/2)%2)*2+(Math.floor(i/2)%2):(j%2)*2+(i%2),x=-A*.92+i*c,y=-A*.92+j*c;
   t+=`<rect x="${f1(x+c*.06)}" y="${f1(y+c*.06)}" width="${f1(c*.88)}" height="${f1(c*.88)}" rx="${f1(c*.1)}" fill="${C[q]}"/><circle cx="${f1(x+c/2)}" cy="${f1(y+c/2)}" r="${f1(c*.34)}" fill="#fff" opacity=".22"/><circle cx="${f1(x+c*.4)}" cy="${f1(y+c*.38)}" r="${f1(c*.1)}" fill="#fff" opacity=".7"/>`}
  if(n.bin){let p='';for(let i=2;i<k;i+=2){const v=-A*.92+i*c;p+=`M${f1(v)} ${f1(-A*.92)}V${f1(A*.92)}M${f1(-A*.92)} ${f1(v)}H${f1(A*.92)}`}t+=`<path d="${p}" stroke="#fff" stroke-width="2"/>`}
  g=csh(A,A)+box(A,A,s*.08,0,DARK,{top:`<rect x="${f1(-A*.96)}" y="${f1(-A*.96)}" width="${f1(A*1.92)}" height="${f1(A*1.92)}" fill="#11161b"/>`+t});return {g,top:-2*A*ISO-s*.08}}
 return null};
"""

SPACE = r"""
STEPS.forEach(st=>{const o=[],last={};let t=0;for(const it of st.f){if(it&&it.n){const id=it.n[0];if(last[id]!=null&&t-last[id]<2100){const w=2100-(t-last[id]);o.push({w});t+=w}last[id]=t;t+=700}else if(it&&it.w)t+=it.w;else t+=900;o.push(it)}st.f=o});
"""

# ---------------------------------------------------------------- lenses
LENSES = ICONS + r"""
const SCALE=.8;
const NODES={scene:{t:'scn',l:'꽃과 언덕',e:'Flower + hills',tile:'g',d:'앞의 꽃과 뒤쪽 언덕. 렌즈를 바꿔 가며 같은 장면을 찍는다.',de:'A flower in front and hills behind. The same scene is shot with different lenses.'},gyro:{t:'cpu',chip:'OIS',l:'흔들림 센서',e:'Gyro sensor',tile:'b',d:'손떨림을 재는 자이로 센서. 보정 렌즈를 반대로 움직이게 한다.',de:'A gyro that measures hand shake and moves a correcting lens the opposite way.'},
 l24:{t:'lens',L:.3,r:.36,fe:.88,txt:'24',l:'24 mm',e:'24 mm lens',tile:'w',d:'화각 약 84°의 광각 렌즈. 넓게 담는 대신 꽃이 작아진다.',de:'A wide-angle lens with about an 84° view. It shows more, but the flower looks smaller.'},l50:{t:'lens',L:.42,r:.32,txt:'50',l:'50 mm',e:'50 mm lens',tile:'w',d:'화각 약 47°의 표준 렌즈. 사람이 편하게 보는 범위와 비슷하다.',de:'A standard lens with about a 47° view, close to what your eyes comfortably see.'},
 l85:{t:'lens',L:.52,r:.34,txt:'85',l:'85 mm',e:'85 mm lens',tile:'w',d:'화각 약 29°의 망원 렌즈. 인물 사진에 많이 쓴다.',de:'A telephoto lens with about a 29° view, popular for portraits.'},zoom:{t:'lens',L:.66,r:.33,zm:1,txt:'24-105',l:'줌',e:'24–105 mm zoom',tile:'w',d:'안쪽 유리를 움직여 24–105 mm 사이로 초점 거리를 바꾸는 렌즈.',de:'A lens that moves its inner glass to change focal length from 24 to 105 mm.'},
 l200:{t:'lens',L:.92,r:.28,wht:1,txt:'200',l:'200 mm',e:'200 mm lens',tile:'a',d:'화각 약 12°의 긴 망원 렌즈. 멀리 있는 것을 크게 담는다.',de:'A long telephoto lens with about a 12° view. It makes faraway things big.'},p50:{t:'lens',L:.36,r:.32,txt:'50',ap:.62,rc:'#ffc233',l:'단렌즈',e:'50 mm f/1.8 prime',tile:'a',d:'초점 거리가 하나뿐인 밝은 렌즈. f/1.8까지 열려 빛을 많이 받는다.',de:'A bright single-focal-length lens. It opens to f/1.8 and takes in lots of light.'},
 cam:{t:'cam',l:'카메라 몸체',e:'Camera body',tile:'v',d:'렌즈를 끼우는 카메라 본체. 안의 센서가 렌즈가 만든 상을 받는다.',de:'The camera body the lens mounts on. Its sensor receives the lens’s image.'},
 pic50:{t:'pic',sub:'f',l:'사진',e:'Photo · 50 mm',tile:'b',d:'50 mm로 찍은 사진. 눈으로 보는 것과 비슷한 넓이다.',de:'A photo at 50 mm. The view is about as wide as your eyes see.'},pic24:{t:'pic',sub:'f',z:.5,l:'사진',e:'Photo · 24 mm',tile:'b',d:'24 mm로 찍은 사진. 더 넓게 담기고 꽃은 작아진다.',de:'A photo at 24 mm. More fits in and the flower looks smaller.'},
 pic85:{t:'pic',sub:'f',z:1.7,l:'사진',e:'Photo · 85 mm',tile:'b',d:'85 mm로 찍은 사진. 꽃이 크게 담긴다.',de:'A photo at 85 mm. The flower appears larger.'},pic200:{t:'pic',sub:'f',z:4,l:'사진',e:'Photo · 200 mm',tile:'b',d:'200 mm로 찍은 사진. 꽃잎이 화면을 가득 채운다.',de:'A photo at 200 mm. The petals fill the frame.'},
 pClose:{t:'pic',sub:'f',k:1.8,bg:.45,l:'사진',e:'24 mm · 1 m',tile:'b',d:'24 mm로 1 m까지 다가가 찍은 사진. 언덕이 작고 멀어 보인다.',de:'Shot at 24 mm from 1 m. The hills look small and far away.'},pFar:{t:'pic',sub:'f',k:1.8,bg:2.6,l:'사진',e:'200 mm · 8 m',tile:'b',d:'200 mm로 8 m 뒤에서 찍은 사진. 언덕이 꽃 바로 뒤에 붙어 보인다.',de:'Shot at 200 mm from 8 m. The hills seem right behind the flower.'},
 pZoom:{t:'pic',sub:'f',k:2.6,bb:.5,l:'사진',e:'Zoom at f/4',tile:'b',d:'f/4 줌 렌즈로 찍은 사진. 빛이 적고 배경이 덜 흐리다.',de:'A photo with an f/4 zoom. Less light and a less blurry background.'},pPrime:{t:'pic',sub:'f',k:2.6,bb:2.2,bk:1,l:'사진',e:'Prime at f/1.8',tile:'b',d:'f/1.8 단렌즈로 찍은 사진. 밝고 배경이 부드럽게 흐려진다.',de:'A photo with an f/1.8 prime. Brighter, with a softly blurred background.'},
 pDist:{t:'pic',wall:1,gd:.18,l:'사진',e:'Straight out',tile:'b',d:'보정 전 사진. 광각 렌즈 때문에 벽의 선이 바깥으로 휜다.',de:'The uncorrected photo. The wide-angle lens bows the wall’s lines outward.'},pFix:{t:'pic',wall:1,gd:0,z:1.06,l:'사진',e:'Corrected',tile:'b',d:'렌즈 프로필로 보정한 사진. 선이 곧아지고 가장자리가 조금 잘린다.',de:'Corrected with a lens profile. Lines are straight and the edges are trimmed a bit.'},
 pShake:{t:'pic',sub:'f',k:2.6,sh:2.6,l:'사진',e:'OIS off',tile:'b',d:'손떨림 보정을 끄고 찍은 사진. 상이 미끄러져 번진다.',de:'Shot with stabilization off. The image slides and blurs.'},pSteady:{t:'pic',sub:'f',k:2.6,l:'사진',e:'OIS on',tile:'b',d:'손떨림 보정을 켜고 찍은 사진. 느린 셔터에서도 선명하다.',de:'Shot with stabilization on. Sharp even with a slow shutter.'}};
const LA=['l24','l50','l85','zoom'],LB=['l200','p50'],PA=['pic50','pic24','pic85','pClose','pZoom','pDist','pShake'],PB=['pic200','pFar','pPrime','pFix','pSteady'];
const put=(o,m)=>{const r={scene:o.scene,gyro:o.gyro,cam:o.cam};LA.forEach(i=>r[i]=o.A);LB.forEach(i=>r[i]=o.B);PA.forEach(i=>r[i]=o.PA);PB.forEach(i=>r[i]=o.PB);return r};
const LAND=put({scene:[0,.08],gyro:[0,.92],A:[.32,.08],B:[.32,.92],cam:[.64,.5],PA:[1,.08],PB:[1,.92]});
const PORT=put({scene:[.1,0],gyro:[.9,0],A:[.1,.36],B:[.9,.36],cam:[.5,.64],PA:[.1,1],PB:[.9,1]});
const ZONES=[];
const ALL=[...LA.map(l=>['scene',l]),...LB.map(l=>['scene',l]),...LA.map(l=>[l,'cam']),...LB.map(l=>[l,'cam']),...PA.map(p=>['cam',p]),...PB.map(p=>['cam',p]),['gyro','l200']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const STEPS=[
{t:'초점 거리: 얼마나 넓게, 얼마나 크게',te:'Focal length sets the view',se:'Focal length is a number in millimeters: a bigger number shows less of the scene, but bigger.',s:'초점 거리는 mm로 적는 숫자다. 숫자가 클수록 좁게, 대신 크게 보인다.',
 show:['scene','l50','cam','pic50'],e:act(['scene','l50'],['l50','cam'],['cam','pic50']),m:['50 mm 렌즈','50 mm','약 47°','사람의 눈'],
 ps:{l50:'50 mm · 47° view',cam:'Full frame body',pic50:'Natural · like the eye'},
 x:'이 레슨은 꽃 한 송이와 뒤쪽 언덕을 같은 자리에서 계속 찍어 봅니다. 렌즈에는 "50 mm" 같은 초점 거리가 적혀 있습니다. 초점 거리는 렌즈가 장면을 얼마나 넓게, 또는 얼마나 크게 보여 주는지를 나타내는 숫자입니다. 화각은 사진 한 장에 담기는 범위를 각도로 잰 값입니다. 50 mm 렌즈의 화각은 약 47°로, 사람이 편하게 보는 범위와 비슷해서 "표준 렌즈"라고 부릅니다.',
 k:'초점 거리는 창문 크기를 고르는 것과 비슷합니다. 숫자가 작으면 큰 창문으로 바깥을 넓게 보고, 숫자가 크면 작은 창문에 망원경을 대고 보는 셈입니다.',xe:'In this lesson we keep shooting one flower and the hills behind it from the same spot. Lenses are marked with a focal length like “50 mm.” Focal length is a number that tells how wide or how magnified the lens shows the scene. The angle of view is the range one photo captures, measured as an angle. A 50 mm lens sees about 47°, close to what people comfortably see, so it is called a “standard lens.”',ke:'Choosing a focal length is like choosing a window size. A small number is a big window with a wide view outside; a big number is like looking through a telescope held to a small window.',
 f:[['scene','l50','Light'],{n:['l50','50 mm']},['l50','cam','Image','push'],['cam','pic50','Photo','ack'],{n:['pic50','47° of the scene']}]},
{t:'광각 24 mm: 넓게 담는다',te:'Wide angle: 24 mm',se:'Swap to a 24 mm lens at the same spot: the photo now holds about 84° of the scene, so the flower gets small.',s:'같은 자리에서 24 mm로 바꾸면 약 84°가 담겨 꽃은 작아지고 언덕이 넓게 들어온다.',
 show:['scene','l24','cam','pic24'],e:act(['scene','l24'],['l24','cam'],['cam','pic24']),m:['24 mm 렌즈','24 mm','약 84°','넓은 창문'],
 ps:{l24:'24 mm · 84° view',cam:'Same spot',pic24:'Wide · flower small'},
 x:'이제 서 있는 자리는 그대로 두고 렌즈만 24 mm로 바꿉니다. 숫자가 작은 렌즈를 광각 렌즈라고 부릅니다. 24 mm의 화각은 약 84°입니다. 50 mm 때보다 가로세로로 두 배쯤 넓게 담깁니다. 그 대신 꽃은 화면에서 절반 크기로 작아집니다. 그래서 광각 렌즈는 풍경, 좁은 방, 단체 사진에 잘 맞습니다.',
 k:'광각은 한 발 물러서지 않고도 더 많이 담는 렌즈입니다. 좁은 방에서 벽에 등을 붙여도 다 안 들어올 때 꺼내는 렌즈라고 기억하면 됩니다.',xe:'Now stay in the same spot and swap only the lens to 24 mm. A lens with a small number is called a wide-angle lens. A 24 mm lens sees about 84°, roughly twice as wide and tall as 50 mm. In exchange, the flower shrinks to half its size in the frame. That is why wide-angle lenses suit landscapes, small rooms and group photos.',ke:'A wide-angle lens fits more in without stepping back. Remember it as the lens you grab when, even with your back to the wall of a small room, not everything fits.',
 f:[['scene','l24','Light'],{n:['l24','24 mm · wide']},['l24','cam','Image','push'],['cam','pic24','Photo','ack'],{n:['pic24','Whole hillside']}]},
{t:'망원 85 mm·200 mm: 멀리 있는 것을 크게',te:'Telephoto: 85 mm and 200 mm',se:'Longer lenses show only a narrow slice of the scene and make it big, like a telescope.',s:'숫자가 큰 망원 렌즈는 장면의 좁은 부분만 잘라 크게 보여 준다.',
 show:['scene','l85','l200','cam','pic85','pic200'],e:act(['scene','l85'],['scene','l200'],['l85','cam'],['l200','cam'],['cam','pic85'],['cam','pic200']),m:['망원 렌즈 2개','85 mm · 200 mm','약 29° · 12°','망원경'],
 ps:{l85:'85 mm · 29° view',l200:'200 mm · 12° view',pic85:'Flower bigger',pic200:'Petals fill the frame'},
 x:'숫자가 큰 렌즈를 망원 렌즈라고 부릅니다. 85 mm의 화각은 약 29°입니다. 그래서 꽃이 50 mm 때보다 꽤 크게 찍힙니다. 얼굴을 알맞은 거리에서 담기 좋아 인물 사진에 많이 씁니다. 200 mm는 약 12°만 담아서, 꽃잎이 화면을 가득 채웁니다. 다가갈 수 없는 운동 경기나 새를 찍을 때 씁니다.',
 k:'초점 거리가 두 배가 되면 화면 속 물체도 두 배로 커집니다. 참고로 같은 50 mm 렌즈도 센서가 작은 카메라에 끼우면 75 mm처럼 좁게 보이는데, 이것은 센서 크기 레슨에서 다룹니다.',xe:'A lens with a big number is called a telephoto lens. An 85 mm lens sees about 29°, so the flower comes out quite a bit larger than at 50 mm. It is often used for portraits because it frames faces well from a comfortable distance. A 200 mm lens sees only about 12°, so the petals fill the frame. It is used for sports or birds you cannot get close to.',ke:'Doubling the focal length makes things in the frame twice as big. By the way, the same 50 mm lens looks narrower, like 75 mm, on a camera with a smaller sensor. That is covered in the sensor size lesson.',
 f:[['scene','l85','Light'],['l85','cam','Image','push'],['cam','pic85','Photo','ack'],{n:['pic85','Flower 1.7×']},['scene','l200','Light'],['l200','cam','Image','push'],['cam','pic200','Photo','ack'],{n:['pic200','Petals only']}]},
{t:'원근감은 렌즈가 아니라 거리가 만든다',te:'Perspective comes from distance',se:'Fill the frame with the same flower from 1 m at 24 mm, or from 8 m at 200 mm: only the background changes.',s:'꽃을 같은 크기로 찍어도, 가까이서 광각으로 찍으면 언덕이 멀어 보이고 멀리서 망원으로 찍으면 언덕이 커 보인다.',
 show:['scene','l24','l200','cam','pClose','pFar'],e:act(['scene','l24'],['scene','l200'],['l24','cam'],['l200','cam'],['cam','pClose'],['cam','pFar']),m:['두 자리 비교','24 mm · 200 mm','1 m · 8 m','발로 하는 줌'],
 ps:{l24:'24 mm from 1 m',l200:'200 mm from 8 m',pClose:'Hills tiny, far away',pFar:'Hills huge, close'},
 x:'원근감은 가까운 것과 먼 것의 크기 차이가 주는 느낌입니다. 꽃을 화면에 같은 크기로 담는 방법은 두 가지가 있습니다. 하나는 24 mm로 1 m 앞까지 다가가는 것입니다. 다른 하나는 200 mm로 8 m 뒤에서 찍는 것입니다. 꽃은 두 사진에서 크기가 같지만, 언덕은 다릅니다. 가까이서 찍으면 언덕이 작고 멀게, 멀리서 찍으면 언덕이 꽃 바로 뒤에 붙은 듯 크게 보입니다.',
 k:'원근을 바꾸는 것은 렌즈가 아니라 내가 서 있는 자리입니다. 렌즈는 그 자리에서 본 장면을 얼마나 넓게 잘라 담을지만 정합니다. 얼굴을 광각으로 바짝 찍으면 코가 커 보이는 것도 너무 가까이 갔기 때문입니다.',xe:'Perspective is the feeling created by the size difference between near and far things. There are two ways to make the flower the same size in the frame. One is to get as close as 1 m with 24 mm. The other is to shoot from 8 m back with 200 mm. The flower is the same size in both photos, but the hills are not. Up close, the hills look small and far; from far away, they look big, as if right behind the flower.',ke:'What changes perspective is not the lens but where you stand. The lens only decides how wide a slice of that view to capture. A nose looks big in a close-up wide-angle shot of a face because you got too close.',
 f:[{n:['l24','Walk to 1 m']},['scene','l24','Light'],['l24','cam','Image'],['cam','pClose','Photo','ack'],{n:['l200','Step back to 8 m']},['scene','l200','Light'],['l200','cam','Image'],['cam','pFar','Photo','ack'],{n:['pFar','Same flower, big hills']}]},
{t:'줌 렌즈와 단렌즈',te:'Zoom vs prime',se:'A zoom covers many focal lengths in one lens; a prime has just one, but its opening can be much wider.',s:'줌은 여러 초점 거리를 한 렌즈로 쓰고, 단렌즈는 하나뿐이지만 빛 구멍을 훨씬 크게 연다.',
 show:['scene','zoom','p50','cam','pZoom','pPrime'],e:act(['scene','zoom'],['scene','p50'],['zoom','cam'],['p50','cam'],['cam','pZoom'],['cam','pPrime']),m:['줌 · 단렌즈','f/4 · f/1.8','빛 약 5배 차이','만능 칼과 회칼'],
 ps:{zoom:'24–105 mm · f/4',p50:'50 mm · f/1.8',pZoom:'Background a bit soft',pPrime:'Background creamy'},
 x:'줌 렌즈는 안쪽 유리를 앞뒤로 움직여 초점 거리를 바꾸는 렌즈입니다. 24–105 mm 줌 하나로 광각부터 망원까지 쓸 수 있어 편리합니다. 단렌즈는 초점 거리가 하나뿐이라 구도를 바꾸려면 직접 걸어야 합니다. 대신 조리개(빛이 들어오는 구멍)를 더 크게 열 수 있습니다. f 값은 이 구멍의 크기를 나타내는 숫자로, 작을수록 구멍이 큽니다. 그래서 f/1.8 단렌즈는 f/4 줌보다 빛을 훨씬 많이(약 5배) 받습니다. 배경도 더 부드럽게 흐려집니다.',
 k:'줌은 여러 도구가 달린 만능 칼, 단렌즈는 한 가지만 아주 잘하는 회칼과 같습니다. 렌즈 이름의 "f/1.8"처럼 작은 숫자가 적힌 렌즈를 "밝은 렌즈"라고 부릅니다.',xe:'A zoom lens changes its focal length by moving the glass inside it forward and back. One 24–105 mm zoom covers wide-angle to telephoto, which is convenient. A prime lens has only one focal length, so you have to walk to change the framing. In return, it can open its aperture (the hole light comes through) wider. The f-number shows this hole’s size, and smaller means bigger. So an f/1.8 prime takes in much more light (about 5×) than an f/4 zoom, and the background blurs more softly too.',ke:'A zoom is like a multi-tool knife, and a prime is like a sushi knife that does one thing very well. Lenses marked with a small number like “f/1.8” are called “fast” (bright) lenses.',
 f:[{n:['zoom','Glass slides: 24↔105']},['scene','zoom','Light'],['zoom','cam','f/4'],['cam','pZoom','Photo','ack'],['scene','p50','Light'],['p50','cam','f/1.8 · 5× light','push'],['cam','pPrime','Photo','ack'],{n:['pPrime','Softer background']}]},
{t:'왜곡: 곧은 선이 휘어 보인다',te:'Distortion bends straight lines',se:'Wide lenses often bow straight lines outward; the camera can bend them back with a lens profile.',s:'광각 렌즈는 곧은 선을 바깥으로 불룩하게 휘게 하기 쉽고, 카메라가 렌즈 정보로 다시 편다.',
 show:['scene','l24','cam','pDist','pFix'],e:act(['scene','l24'],['l24','cam'],['cam','pDist'],['cam','pFix']),m:['24 mm 렌즈','렌즈 프로필 켬','가장자리 조금 잘림','숟가락 뒷면에 비친 얼굴'],
 ps:{l24:'24 mm · barrel',pDist:'Lines bow outward',pFix:'Profile: lines straight'},
 x:'이번에는 꽃 대신 꽃밭 뒤의 건물 벽을 24 mm로 찍어 봅니다. 왜곡은 곧은 선이 사진에서 휘어 보이는 현상입니다. 광각 렌즈는 가장자리의 선이 바깥으로 불룩해지기 쉬운데, 술통 모양을 닮아 "술통형 왜곡"이라 부릅니다. 망원 렌즈는 반대로 안쪽으로 오목해지기 쉽습니다. 요즘 카메라는 렌즈마다 미리 재어 둔 "렌즈 프로필"로 휜 선을 다시 곧게 폅니다. 이때 사진 가장자리가 조금 잘려 나갑니다.',
 k:'볼록한 숟가락 뒷면에 얼굴을 비추면 가운데가 부풀어 보입니다. 술통형 왜곡도 그와 비슷하게 가운데가 부푼 모양입니다.',xe:'This time, instead of the flower, shoot the building wall behind the garden at 24 mm. Distortion is when straight lines look curved in a photo. With a wide-angle lens, lines near the edges tend to bulge outward, which looks like a barrel, so it is called “barrel distortion.” A telephoto lens tends to do the opposite and pinch lines inward. Modern cameras use a “lens profile” measured in advance for each lens to straighten the curved lines again. This trims the edges of the photo a little.',ke:'If you look at your face in the back of a spoon, the middle bulges out. Barrel distortion is a similar bulge in the middle.',
 f:[['scene','l24','Light'],['l24','cam','Image','push'],['cam','pDist','Raw photo','ack'],{n:['pDist','Edges bow out']},{n:['cam','Apply lens profile']},['cam','pFix','Fixed photo','ack'],{n:['pFix','Lines straight']}]},
{t:'손떨림 보정: 렌즈가 흔들림을 거꾸로 움직인다',te:'Optical image stabilization',se:'A gyro sensor feels your hand shake, and a small lens group moves the opposite way so the image stays still.',s:'흔들림 센서가 손떨림을 느끼면, 렌즈 속 보정 렌즈가 반대로 움직여 상을 붙잡는다.',
 show:['scene','gyro','l200','cam','pShake','pSteady'],e:act(['gyro','l200'],['scene','l200'],['l200','cam'],['cam','pShake'],['cam','pSteady']),m:['흔들림 센서 + 렌즈','200 mm · 1/13 s','셔터 16배 길게','물컵을 든 채 걷기'],
 ps:{gyro:'Shake detected',l200:'IS on · 1/13 s',pShake:'No IS · smeared',pSteady:'IS on · sharp'},
 x:'200 mm로 꽃을 손에 들고 찍으면, 아주 작은 손떨림도 크게 보입니다. 셔터가 열려 있는 동안 상이 센서 위에서 미끄러져 사진이 번집니다. 광학식 손떨림 보정(OIS)은 이 번짐을 막는 장치입니다. 자이로라는 흔들림 센서가 떨림을 재면, 렌즈 안의 작은 보정 렌즈가 반대 방향으로 움직여 상을 제자리에 붙잡습니다. 그래서 보통 1/200초가 필요한 장면을 1/13초처럼 느린 셔터로도 선명하게 찍을 수 있습니다.',
 k:'물이 가득 든 컵을 들고 걸을 때 팔이 저절로 흔들림을 받아 주는 것과 같습니다. 다만 막아 주는 것은 내 손의 흔들림뿐이라, 뛰어가는 아이는 여전히 번집니다.',xe:'Hand-hold the flower shot at 200 mm and even a tiny shake looks big. While the shutter is open, the image slides across the sensor and the photo blurs. Optical image stabilization (OIS) stops this blur. A shake sensor called a gyro measures the movement, and a small correcting lens inside the lens moves the opposite way to hold the image in place. So a scene that normally needs 1/200 s can be shot sharp at a slow shutter like 1/13 s.',ke:'It is like how your arm absorbs the wobble when you walk with a full cup of water. But it only cancels your own hand shake, so a running child still blurs.',
 f:[{n:['gyro','Hand shakes']},['gyro','l200','Shift left','beat'],{n:['l200','Lens group moves right']},['scene','l200','Light'],['l200','cam','Steady image','push'],{p:[['cam','pShake','OIS off','ack'],['cam','pSteady','OIS on','ack']]},{n:['pSteady','Sharp at 1/13 s']}]}];
""" + SPACE + r"""
const MLAB=['지금 보는 곳','렌즈 설정','핵심 숫자','비유'];
"""

# ---------------------------------------------------------------- focus
FOCUS = ICONS + r"""
const SCALE=.8;
const NODES={bg:{t:'tree',l:'배경 나무',e:'Trees · 10 m',tile:'g',d:'미나 뒤 10 m에 선 나무. 초점과 심도에 따라 흐려지는 정도가 달라진다.',de:'Trees 10 m behind Mina. How blurry they get depends on focus and depth of field.'},subj:{t:'per',l:'사람',e:'Mina · 2 m',tile:'a',d:'2 m 앞에 선 미나. 이 레슨에서 초점을 맞추는 대상이다.',de:'Mina, standing 2 m away. She is the one we focus on in this lesson.'},
 lens:{t:'lens',L:.46,r:.33,l:'렌즈',e:'Lens + AF motor',tile:'w',d:'안의 유리를 AF 모터로 앞뒤로 움직여 초점 거리를 바꾸는 렌즈.',de:'A lens whose AF motor moves the glass forward or back to change the focus distance.'},sensor:{t:'afs',l:'센서와 AF 점',e:'Sensor + AF',tile:'v',d:'상을 받는 센서. 위상차 화소와 AF 점으로 초점이 맞았는지 잰다.',de:'The image sensor. Its phase-detect pixels and AF points check whether focus is right.'},proc:{t:'cpu',chip:'AF',l:'AF 칩',e:'AF processor',tile:'g',d:'센서 신호로 초점 오차를 계산해 렌즈를 얼마나 움직일지 정하는 칩.',de:'A chip that calculates focus error from the sensor and decides how far to move the lens.'},
 pSharp:{t:'pic',sub:'p',bb:1,l:'사진',e:'Photo',tile:'b',d:'초점이 맞은 사진. 미나의 얼굴이 또렷하다.',de:'A photo in focus. Mina’s face is sharp.'},pRecomp:{t:'pic',sub:'p',x:64,bb:1,l:'사진',e:'Recomposed',tile:'b',d:'가운데서 초점을 고정한 뒤 구도를 바꾼 사진. 미나가 오른쪽에 있다.',de:'Focus locked in the center, then reframed. Mina is now on the right.'},
 pEye:{t:'pic',sub:'p',k:1.25,eye:1,bb:1.2,l:'사진',e:'Photo · AF-C',tile:'b',d:'AF-C와 눈 추적으로 찍은 사진. 걸어와도 눈이 선명하다.',de:'Shot with AF-C and eye tracking. Her eyes stay sharp as she walks closer.'},
 pF18:{t:'pic',sub:'p',bb:2.6,bk:1,l:'사진',e:'Photo · f/1.8',tile:'b',d:'f/1.8로 찍은 사진. 심도가 얕아 나무가 크게 흐려진다.',de:'Shot at f/1.8. Shallow depth of field, so the trees are very blurry.'},pF8:{t:'pic',sub:'p',bb:.35,l:'사진',e:'Photo · f/8',tile:'b',d:'f/8로 찍은 사진. 심도가 깊어 나무 모양도 보인다.',de:'Shot at f/8. Deeper depth of field, so the trees’ shapes show.'},
 pBok:{t:'pic',sub:'p',k:1.5,z:1.1,bb:3.4,bk:1.6,l:'사진',e:'85 mm · 2 m',tile:'b',d:'85 mm로 2 m에서 찍은 사진. 배경 불빛이 동그란 보케로 번진다.',de:'Shot at 85 mm from 2 m. Background lights melt into round bokeh.'},p4m:{t:'pic',sub:'p',k:.6,bb:.9,l:'사진',e:'50 mm · 4 m',tile:'b',d:'50 mm로 4 m에서 찍은 사진. 선명한 폭이 넓어 배경이 덜 흐리다.',de:'Shot at 50 mm from 4 m. A wider sharp zone, so the background is less blurry.'},
 pPeak:{t:'pic',sub:'p',bb:1.4,pk:1,l:'사진',e:'Peaking view',tile:'b',d:'수동 초점 화면. 또렷한 경계가 빨갛게 칠해진다.',de:'The manual-focus view. Sharp edges are painted red.'}};
const PA=['pSharp','pRecomp','pEye','pF18','pBok','pPeak'],PB=['pF8','p4m'];
const put=o=>{const r={bg:o.bg,subj:o.subj,lens:o.lens,sensor:o.sensor,proc:o.proc};PA.forEach(i=>r[i]=o.PA);PB.forEach(i=>r[i]=o.PB);return r};
const LAND=put({bg:[0,.08],subj:[0,.92],lens:[.32,.5],sensor:[.64,.08],proc:[.64,.92],PA:[1,.08],PB:[1,.92]});
const PORT=put({bg:[.1,0],subj:[.9,0],lens:[.5,.3],sensor:[.1,.62],proc:[.9,.62],PA:[.1,1],PB:[.9,1]});
const ZONES=[];
const ALL=[['bg','lens'],['subj','lens'],['lens','sensor'],['sensor','proc'],['proc','lens'],...PA.map(p=>['sensor',p]),...PB.map(p=>['sensor',p]),['proc','pPeak']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const BASE=['bg','subj','lens','sensor','proc'];
const LOOP=[['subj','lens'],['lens','sensor'],['sensor','proc'],['proc','lens']];
const STEPS=[
{t:'대비 AF: 가장 또렷한 곳을 더듬어 찾는다',te:'Contrast-detect AF',se:'The camera nudges the focus back and forth and keeps the spot where edges look the crispest.',s:'렌즈를 조금씩 움직여 보며 경계가 가장 또렷해지는 위치를 찾는다.',
 show:[...BASE,'pSharp'],e:act(...LOOP,['sensor','pSharp']),m:['렌즈 ↔ AF 칩','대비 AF','약 0.4초','눈 감고 난로 찾기'],
 ps:{lens:'Focus 2.0 m',proc:'Found the peak',pSharp:'Face sharp · 0.4 s'},
 x:'이 레슨은 2 m 앞에 선 미나와 10 m 뒤의 나무를 계속 찍습니다. 초점은 사진에서 가장 선명하게 맺히는 거리입니다. AF(자동 초점)는 카메라가 렌즈 속 유리를 움직여 초점을 스스로 맞추는 기능입니다. 초점이 맞으면 밝은 곳과 어두운 곳의 경계가 또렷해지는데, 이 차이를 대비라고 합니다. 대비 AF는 렌즈를 조금 움직이고 대비를 재 보기를 되풀이하다가, 가장 높은 곳을 지나치면 한 칸 되돌아갑니다. 정확하지만 앞뒤로 헤매느라 0.4초쯤 걸립니다.',
 k:'눈을 감고 난로를 찾는 것과 비슷합니다. "더 따뜻해졌나?"만 알 수 있어서, 지나쳐 봐야 어디가 가장 따뜻했는지 압니다.',xe:'In this lesson we keep shooting Mina, standing 2 m away, and the trees 10 m behind her. Focus is the distance that comes out sharpest in a photo. AF (autofocus) is when the camera moves the glass in the lens to focus by itself. When focus is right, the edges between bright and dark areas get crisp; this difference is called contrast. Contrast AF moves the lens a little and measures the contrast over and over, and once it passes the peak, it steps back one notch. It is accurate, but hunting back and forth takes about 0.4 s.',ke:'It is like looking for a heater with your eyes closed. You can only tell “Is it warmer now?”, so you have to pass the warmest spot to know where it was.',
 f:[['lens','sensor','Image'],['sensor','proc','Contrast 41%'],['proc','lens','Move +'],{n:['proc','52% ↑']},['proc','lens','Move +'],{n:['proc','64% ↑']},['proc','lens','Move +'],{n:['proc','58% ↓ went past']},['proc','lens','Back one step','ack'],{n:['proc','Peak 64%']},['sensor','pSharp','Photo','ack']]},
{t:'위상차 AF: 한 번에 얼마나 움직일지 안다',te:'Phase-detect AF',se:'Special pixels compare two views of the face; the gap between them tells which way and how far to move.',s:'특수 화소가 얼굴을 두 방향에서 보고, 두 모습이 벌어진 정도로 방향과 거리를 한 번에 계산한다.',
 show:[...BASE,'pSharp'],e:act(...LOOP,['sensor','pSharp']),m:['센서 속 위상차 화소','위상차 AF','약 0.05초','두 눈으로 거리 재기'],
 ps:{sensor:'Two views, 12 px apart',proc:'Move +0.4 mm',pSharp:'Face sharp · 0.05 s'},
 x:'요즘 카메라 센서에는 위상차 화소라는 특수 화소가 섞여 있습니다. 이 화소들은 렌즈의 왼쪽 절반과 오른쪽 절반으로 들어온 빛을 따로 봅니다. 초점이 맞으면 두 모습이 정확히 겹치고, 안 맞으면 옆으로 벌어집니다. 벌어진 방향은 초점을 앞으로 옮길지 뒤로 옮길지 알려 주고, 벌어진 크기는 얼마나 옮길지 알려 줍니다. 그래서 한 번에 바로 움직여 0.05초 만에 맞춥니다.',
 k:'한쪽 눈씩 번갈아 감고 손가락을 보면 손가락이 옆으로 뜁니다. 그 차이로 거리를 아는 것처럼, 카메라도 두 모습의 어긋남으로 거리를 압니다. 요즘은 위상차로 빨리 다가간 뒤 대비로 마무리하는 방식을 많이 씁니다.',xe:'Modern camera sensors include special pixels called phase-detect pixels. They look separately at light coming through the left half and the right half of the lens. When focus is right, the two images line up exactly; when it is off, they drift apart sideways. The direction of the gap tells whether to move focus forward or back, and its size tells how far. So the lens moves straight there in one go and focuses in 0.05 s.',ke:'Close one eye, then the other, while looking at your finger, and the finger jumps sideways. Just as that gap tells you distance, the camera reads distance from how far the two images are offset. Today, cameras often get close fast with phase detection, then finish with contrast.',
 f:[['lens','sensor','Image'],{n:['sensor','Left view · right view']},['sensor','proc','Gap 12 px'],{n:['proc','Gap → +0.4 mm']},['proc','lens','Move +0.4 mm','push'],{n:['lens','One move']},['sensor','pSharp','Photo','ack']]},
{t:'AF-S: 한 번 맞추고 고정한다',te:'AF-S: focus once and lock',se:'Single AF focuses once while the button is half-pressed and then holds, so you can move the frame without losing focus.',s:'AF-S는 반셔터를 누르면 한 번 맞추고 그대로 고정해, 구도를 옮겨도 초점이 유지된다.',
 show:[...BASE,'pRecomp'],e:act(['subj','lens'],['lens','sensor'],['sensor','proc'],['sensor','pRecomp']),m:['AF 칩 · 반셔터','AF-S · 가운데 점','2 m에서 고정','책갈피'],
 ps:{proc:'AF-S · locked',lens:'Held at 2.0 m',pRecomp:'Mina right · still sharp'},
 x:'반셔터는 셔터 버튼을 끝까지 누르지 않고 절반만 누른 상태입니다. AF-S(싱글 AF)는 반셔터를 누르면 초점을 한 번 맞추고, 손을 뗄 때까지 그 거리를 그대로 붙잡습니다. 가만히 서 있는 미나를 찍기에 알맞습니다. 이 고정을 이용하면 미나를 화면 가운데에서 맞춘 뒤, 반셔터를 유지한 채 카메라를 돌려 미나를 오른쪽에 둘 수 있습니다. 이 방법을 "초점 고정 후 구도 바꾸기"라고 합니다.',
 k:'읽던 쪽에 책갈피를 꽂아 두고 다른 곳을 보는 것과 같습니다. 다만 배경이 아주 흐린 설정에서 카메라를 크게 돌리면 초점이 살짝 어긋날 수 있어, 이때는 AF 점을 직접 옮기는 편이 낫습니다.',xe:'Half-press means pressing the shutter button only halfway, not all the way down. AF-S (single AF) focuses once when you half-press and holds that distance until you let go. It is perfect for Mina standing still. With this lock, you can focus on Mina in the center, keep half-pressing, then turn the camera so Mina sits on the right. This is called “focus and recompose.”',ke:'It is like putting a bookmark in your page before looking elsewhere. But with a very blurry-background setting, turning the camera a lot can shift focus slightly, so it is better to move the AF point yourself.',
 f:[{n:['proc','Half-press']},['subj','lens','Light'],['lens','sensor','Image'],['sensor','proc','Center point'],{n:['proc','Locked · beep']},{n:['subj','Turn camera →']},['sensor','pRecomp','Photo','ack']]},
{t:'AF-C와 눈 추적: 움직여도 따라간다',te:'AF-C and eye tracking',se:'Continuous AF keeps refocusing as the subject moves, and eye detection keeps the focus point on the eye.',s:'AF-C는 피사체가 움직이는 동안 계속 초점을 다시 맞추고, 눈 인식이 초점을 눈에 붙여 둔다.',
 show:[...BASE,'pEye'],e:act(...LOOP,['sensor','pEye']),m:['센서 + AF 칩','AF-C · 눈 인식','1초에 수십 번','공을 쫓는 강아지'],
 ps:{subj:'Walking 3 → 1.5 m',sensor:'Eye found · tracking',pEye:'Eye sharp every shot'},
 x:'이번에는 미나가 3 m에서 1.5 m까지 걸어옵니다. 거리가 계속 바뀌므로, AF-S로 고정해 두면 금방 흐려집니다. AF-C(연속 AF)는 반셔터를 누르는 동안 1초에 수십 번 초점을 다시 맞춥니다. 미나가 다음 순간 어디쯤 올지 예측해 렌즈를 미리 움직이기도 합니다. 여기에 눈 인식 기능이 화면에서 얼굴과 눈을 찾아, 미나가 화면 어디로 가든 초점을 눈에 붙여 둡니다.',
 k:'공을 쫓는 강아지처럼 목표에서 눈을 떼지 않는 방식입니다. 인물 사진은 눈만 선명하면 잘 찍힌 사진으로 보여서, 카메라가 얼굴보다 눈을 먼저 찾습니다.',xe:'This time Mina walks toward you from 3 m to 1.5 m. The distance keeps changing, so if you lock focus with AF-S, she soon goes blurry. AF-C (continuous AF) refocuses dozens of times a second while you half-press. It can even predict where Mina will be next and move the lens ahead of time. On top of that, eye detection finds her face and eyes on screen and keeps focus on her eyes wherever she goes in the frame.',ke:'Like a dog chasing a ball, it never takes its eyes off the target. A portrait looks well shot as long as the eyes are sharp, so the camera looks for the eyes before the face.',
 f:[{n:['subj','Walks closer']},['lens','sensor','Image'],{n:['sensor','Eye found']},['sensor','proc','Eye at 2.4 m'],['proc','lens','Refocus','push'],['sensor','proc','Eye at 1.9 m'],['proc','lens','Refocus','push'],['sensor','pEye','Photo','ack']]},
{t:'심도 ①: 조리개가 선명한 폭을 정한다',te:'Depth of field: aperture',se:'At 2 m with a 50 mm lens, f/1.8 keeps about 17 cm sharp, while f/8 keeps about 80 cm sharp.',s:'50 mm로 2 m 앞을 찍을 때 f/1.8이면 약 17 cm만, f/8이면 약 80 cm가 선명하다.',
 show:[...BASE,'pF18','pF8'],e:act(['subj','lens'],['bg','lens'],['lens','sensor'],['sensor','pF18'],['sensor','pF8']),m:['렌즈 조리개','f/1.8 · f/8','약 17 cm · 80 cm','바늘구멍'],
 ps:{lens:'50 mm · focus 2 m',pF18:'Face sharp · bg blurred',pF8:'Face + trees clearer'},
 x:'초점은 딱 한 거리에만 맞고, 그 앞뒤는 조금씩 흐려집니다. 그중 눈으로 보기에 선명한 앞뒤 폭을 심도라고 합니다. 조리개를 크게 열면(f/1.8) 심도가 얕아지고, 작게 조이면(f/8) 깊어집니다. 미나를 f/1.8로 찍으면 선명한 폭이 약 17 cm뿐입니다. 얼굴은 또렷하고 뒤의 나무는 크게 흐려집니다. f/8로 조이면 폭이 약 80 cm로 넓어져, 나무 모양도 알아볼 수 있습니다.',
 k:'눈을 가늘게 뜨면 흐린 글씨가 조금 또렷해지는 것과 같은 원리입니다. 구멍이 작을수록 빛이 좁게 들어와 앞뒤가 함께 선명해집니다.',xe:'Focus lands at exactly one distance, and things in front and behind blur little by little. The range in front and behind that still looks sharp is called depth of field. Open the aperture wide (f/1.8) and depth of field gets shallow; close it down (f/8) and it gets deep. Shoot Mina at f/1.8 and the sharp zone is only about 17 cm. Her face is crisp and the trees behind blur heavily. Close down to f/8 and the zone widens to about 80 cm, so you can make out the trees’ shapes.',ke:'It is the same reason blurry text gets a bit clearer when you squint. The smaller the hole, the narrower the beam of light, so near and far both get sharper.',
 f:[['subj','lens','Light'],['bg','lens','Light'],{n:['lens','f/1.8: wide open']},['lens','sensor','Image'],['sensor','pF18','Photo','ack'],{n:['lens','f/8: small hole']},['lens','sensor','Image'],['sensor','pF8','Photo','ack']]},
{t:'심도 ②: 거리와 렌즈, 그리고 보케',te:'Distance, focal length and bokeh',se:'At the same f/1.8, getting closer or using a longer lens makes the sharp zone thinner and the background blur bigger.',s:'같은 f/1.8이라도 가까이 가거나 긴 렌즈를 쓰면 선명한 폭이 얇아지고 배경이 더 흐려진다.',
 show:[...BASE,'pBok','p4m'],e:act(['subj','lens'],['bg','lens'],['lens','sensor'],['sensor','pBok'],['sensor','p4m']),m:['렌즈 + 거리','f/1.8 그대로','약 6 cm · 70 cm','물감 번짐'],
 ps:{lens:'f/1.8 stays the same',pBok:'Bg melts · round bokeh',p4m:'Bg more readable'},
 x:'조리개는 f/1.8로 그대로 두고, 다른 것을 바꿔 봅니다. 미나에게서 4 m로 물러나면 선명한 폭이 약 70 cm로 넓어져 배경이 덜 흐립니다. 반대로 2 m에서 85 mm 렌즈로 바꾸면 폭이 얇아집니다. 겨우 6 cm 정도입니다. 이때 뒤쪽의 작은 불빛은 동그란 빛망울로 퍼집니다. 초점 밖이 흐려지는 모양과 느낌을 보케라고 부릅니다.',
 k:'배경을 크게 흐리는 조합은 "밝은 조리개, 긴 렌즈, 사람에게 가까이, 배경은 멀리"입니다. 젖은 종이에 떨어진 물감이 번지듯, 초점에서 멀수록 더 넓게 번집니다.',xe:'Keep the aperture at f/1.8 and change something else. Step back to 4 m from Mina and the sharp zone widens to about 70 cm, so the background is less blurry. On the other hand, switch to an 85 mm lens at 2 m and the zone gets thinner, only about 6 cm. Now small lights in the background spread into round blobs of light. The look and feel of the out-of-focus blur is called bokeh.',ke:'The recipe for a very blurry background is “bright aperture, long lens, close to the person, background far away.” Like paint spreading on wet paper, the farther from focus, the wider it spreads.',
 f:[{n:['lens','85 mm · 2 m']},['subj','lens','Light'],['bg','lens','Far light'],['lens','sensor','Image'],['sensor','pBok','Photo','ack'],{n:['subj','Step back to 4 m']},['lens','sensor','Image'],['sensor','p4m','Photo','ack']]},
{t:'수동 초점과 포커스 피킹',te:'Manual focus and focus peaking',se:'Turn the focus ring yourself; peaking paints the sharpest edges red on the screen so you can see what is in focus.',s:'초점 링을 직접 돌리고, 피킹이 가장 또렷한 경계를 빨갛게 칠해 초점이 맞은 곳을 보여 준다.',
 show:[...BASE,'pPeak'],e:act(['subj','lens'],['lens','sensor'],['sensor','proc'],['proc','pPeak']),m:['초점 링 + 화면','MF · 피킹','10배 확대','형광펜'],
 ps:{lens:'MF ring · 2.0 m',proc:'Peaking on',pPeak:'Red edges = in focus'},
 x:'AF가 헷갈리는 장면도 있습니다. 유리창 너머의 미나, 철망 뒤의 동물, 밤하늘의 별이 그렇습니다. 이때는 MF(수동 초점)로 바꾸고 렌즈의 초점 링을 손으로 돌립니다. 포커스 피킹은 화면에서 가장 또렷한 경계를 빨간색으로 칠해 주는 기능입니다. 미나의 얼굴 윤곽이 빨갛게 빛나면 초점이 맞은 것입니다. 화면 일부를 10배로 키워 보는 기능을 함께 쓰면 더 정확합니다.',
 k:'피킹은 선명한 곳에 형광펜을 그어 주는 것과 같습니다. 대비 AF와 같은 계산을 눈에 보이게 칠한 것이고, 어디에 맞출지는 사람이 정합니다.',xe:'Some scenes confuse AF: Mina behind a window, an animal behind a wire fence, stars in the night sky. Then switch to MF (manual focus) and turn the lens’s focus ring by hand. Focus peaking paints the sharpest edges on the screen in red. When the outline of Mina’s face glows red, she is in focus. Using it together with a 10× magnified view of part of the screen makes it even more precise.',ke:'Peaking is like a highlighter drawn over the sharp parts. It is the same math as contrast AF made visible, and the person decides where to focus.',
 f:[{n:['lens','Turn ring by hand']},['subj','lens','Light'],['lens','sensor','Image'],['sensor','proc','Find crisp edges'],['proc','pPeak','Red outline','ack'],{n:['pPeak','Face outline red']}]}];
""" + SPACE + r"""
const MLAB=['지금 일하는 곳','설정 값','핵심 숫자','비유'];
"""

# ---------------------------------------------------------------- sensor size
SENSOR = ICONS + r"""
const SCALE=.8;
const NODES={ff:{t:'plate',w:36,h:24,l:'풀프레임',e:'Full frame',tile:'v',d:'36×24 mm의 큰 센서. 옛 필름 한 칸과 같은 크기다.',de:'A large 36×24 mm sensor, the same size as one frame of old film.'},apsc:{t:'plate',w:23.5,h:15.6,l:'APS-C',e:'APS-C',tile:'v',d:'23.5×15.6 mm 센서. 풀프레임보다 대각선이 1.5배 짧다.',de:'A 23.5×15.6 mm sensor. Its diagonal is 1.5× shorter than full frame.'},
 one:{t:'plate',w:13.2,h:8.8,l:'1인치',e:'1-inch',tile:'v',d:'1인치 센서. 풀프레임보다 대각선이 약 2.7배 짧다.',de:'A 1-inch sensor. Its diagonal is about 2.7× shorter than full frame.'},phone:{t:'plate',w:9.8,h:7.4,l:'스마트폰',e:'Phone sensor',tile:'a',d:'스마트폰 메인 센서. 넓이가 풀프레임의 약 12분의 1이다.',de:'A phone’s main sensor, about 1/12 the area of full frame.'},
 pxBig:{t:'pxv',k:3,l:'큰 화소',e:'FF pixels',tile:'w',d:'24 MP 풀프레임의 화소. 한 칸이 약 6.0 µm로 빛을 많이 받는다.',de:'Full-frame 24 MP pixels. Each is about 6.0 µm wide and catches lots of light.'},pxSmall:{t:'pxv',k:8,l:'작은 화소',e:'Phone pixels',tile:'w',d:'50 MP 스마트폰의 화소. 한 칸이 약 1.2 µm로 빛을 적게 받는다.',de:'50 MP phone pixels. Each is about 1.2 µm wide and catches little light.'},pxBin:{t:'pxv',k:8,bin:1,l:'화소 묶기',e:'2×2 binning',tile:'w',d:'이웃한 화소 4개를 한 칸처럼 묶어 읽어 잡음을 줄이는 방식.',de:'Reads 4 neighboring pixels as one to reduce noise.'},
 nClean:{t:'pic',sub:'f',k:2.2,nt:1,l:'사진',e:'FF at night',tile:'b',d:'풀프레임으로 찍은 밤 사진. 큰 화소 덕에 잡음이 적다.',de:'A night photo on full frame. Big pixels keep the noise low.'},nNoisy:{t:'pic',sub:'f',k:2.2,nt:1,nz:340,l:'사진',e:'Phone at night',tile:'b',d:'스마트폰으로 찍은 밤 사진. 작은 화소라 거칠게 나온다.',de:'A night photo on a phone. Small pixels make it grainy.'},
 lens50:{t:'lens',L:.42,r:.32,txt:'50',l:'50 mm',e:'50 mm lens',tile:'w',d:'둥근 상을 만드는 50 mm 렌즈. 센서는 그중 자기 크기만큼만 담는다.',de:'A 50 mm lens making a round image. Each sensor captures only its own size of it.'},
 vFF:{t:'pic',sub:'f',crop:1,l:'사진',e:'FF view',tile:'b',d:'풀프레임에 담긴 장면. 50 mm 그대로의 넓이다.',de:'The scene on full frame: the true 50 mm view.'},vAPSC:{t:'pic',sub:'f',z:1.5,l:'사진',e:'APS-C view',tile:'b',d:'APS-C에 담긴 장면. 가운데만 담겨 75 mm처럼 좁다.',de:'The scene on APS-C. Only the center fits, so it looks like 75 mm.'},
 bkFF:{t:'pic',sub:'f',k:2.6,bb:2.2,bk:1,l:'사진',e:'FF · f/1.8',tile:'b',d:'풀프레임 f/1.8로 찍은 사진. 구멍이 커 배경이 크게 흐려진다.',de:'Full frame at f/1.8. The large opening blurs the background a lot.'},bkPh:{t:'pic',sub:'f',k:2.6,bb:.3,l:'사진',e:'Phone · f/1.8',tile:'b',d:'스마트폰 f/1.8로 찍은 사진. 밝기는 같아도 배경이 덜 흐리다.',de:'A phone at f/1.8. Same brightness, but the background is less blurry.'},
 drFF:{t:'pic',sub:'f',l:'사진',e:'FF · sunny',tile:'b',d:'맑은 날 풀프레임 사진. 하늘과 그늘이 모두 남는다.',de:'Full frame on a sunny day. Both the sky and the shadows are kept.'},drPh:{t:'pic',sub:'f',dr:'lo',l:'사진',e:'Phone · sunny',tile:'b',d:'맑은 날 스마트폰 사진. 하늘이 하얗게 날아가기 쉽다.',de:'A phone on a sunny day. The sky easily blows out to white.'},
 print:{t:'pic',sub:'f',z:1.15,l:'인쇄',e:'Print',tile:'b',d:'24 MP 사진을 인쇄한 것. 약 50×34 cm까지 선명하다.',de:'A print of a 24 MP photo. It stays sharp up to about 50×34 cm.'},mon4k:{t:'mon',scr:'4K',l:'4K 화면',e:'4K screen',tile:'w',d:'약 830만 화소의 4K 화면. 24 MP 사진도 다 보여 주지 못한다.',de:'A 4K screen with about 8.3 million pixels. It can’t even show all of a 24 MP photo.'}};
const S0=['pxBig','vFF','bkFF','drFF'],S1=['nClean','lens50','print'],S2=['nNoisy','vAPSC','mon4k'],S3=['pxSmall','pxBin','bkPh','drPh'];
const put=o=>{const r={ff:o.ff,apsc:o.apsc,one:o.one,phone:o.phone};S0.forEach(i=>r[i]=o.b0);S1.forEach(i=>r[i]=o.b1);S2.forEach(i=>r[i]=o.b2);S3.forEach(i=>r[i]=o.b3);return r};
const LAND=put({ff:[0,.08],apsc:[.33,.08],one:[.66,.08],phone:[1,.08],b0:[0,.92],b1:[.33,.92],b2:[.66,.92],b3:[1,.92]});
const PORT=put({ff:[.1,0],apsc:[.1,.33],one:[.1,.66],phone:[.1,1],b0:[.9,0],b1:[.9,.33],b2:[.9,.66],b3:[.9,1]});
const ZONES=[];
const ALL=[['ff','apsc'],['apsc','one'],['one','phone'],['ff','pxBig'],['phone','pxSmall'],['pxBig','nClean'],['pxSmall','nNoisy'],
 ['lens50','ff'],['lens50','apsc'],['ff','vFF'],['apsc','vAPSC'],['ff','bkFF'],['phone','bkPh'],['ff','drFF'],['phone','drPh'],['ff','print'],['ff','mon4k'],['phone','pxBin']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const STEPS=[
{t:'센서 크기: 풀프레임부터 스마트폰까지',te:'Sensor sizes side by side',se:'Full frame is 36×24 mm, like one frame of film; APS-C, 1-inch and phone sensors get smaller step by step.',s:'풀프레임은 필름 한 칸과 같은 36×24 mm이고, APS-C, 1인치, 스마트폰 센서 순으로 작아진다.',
 show:['ff','apsc','one','phone'],e:act(['ff','apsc'],['apsc','one'],['one','phone']),m:['센서 4종','36×24 mm부터','면적 약 12배 차','큰 양동이와 컵'],
 ps:{ff:'36×24 mm · 1.0×',apsc:'23.5×15.6 mm · 1.5×',one:'13.2×8.8 mm · 2.7×',phone:'9.8×7.4 mm · 3.5×'},
 x:'이미지 센서는 렌즈가 모은 빛을 받아 사진으로 바꾸는 판입니다. 이 레슨은 같은 꽃밭을 크기가 다른 센서로 찍어 비교합니다. 풀프레임 센서는 옛 필름 한 칸과 같은 36×24 mm입니다. 보급형 카메라의 APS-C 센서는 대각선이 1.5배 짧고, 이 배수를 크롭 팩터라고 부릅니다. 1인치 센서는 2.7배 작습니다. 스마트폰 메인 센서는 약 3.5배 작습니다. 넓이로 따지면 풀프레임이 스마트폰 센서보다 약 12배 넓습니다.',
 k:'센서는 빗물을 받는 그릇과 같습니다. 같은 비가 와도 큰 양동이가 작은 컵보다 훨씬 많이 받습니다. 센서가 넓으면 같은 순간에 빛을 그만큼 많이 모읍니다.',xe:'An image sensor is the plate that receives the light gathered by the lens and turns it into a photo. In this lesson we shoot the same flower garden with sensors of different sizes and compare. A full-frame sensor is 36×24 mm, the same as one frame of old film. The APS-C sensor in entry-level cameras has a diagonal 1.5× shorter, and this ratio is called the crop factor. A 1-inch sensor is 2.7× smaller, and a phone’s main sensor is about 3.5× smaller. By area, full frame is about 12× bigger than a phone sensor.',ke:'A sensor is like a container catching rain. In the same rain, a big bucket catches far more than a small cup. A bigger sensor gathers that much more light in the same moment.',
 f:[{n:['ff','864 mm²']},['ff','apsc','÷1.5'],{n:['apsc','367 mm²']},['apsc','one','÷1.8'],{n:['one','116 mm²']},['one','phone','÷1.3'],{n:['phone','73 mm²']}]},
{t:'화소 수와 화소 크기는 다르다',te:'Pixel count vs pixel size',se:'Megapixels only count the pixels; how big each pixel is depends on how the sensor area is shared out.',s:'화소 수는 개수일 뿐이고, 센서 넓이를 몇 개로 나누느냐가 화소 하나의 크기를 정한다.',
 show:['ff','apsc','one','phone','pxBig','pxSmall'],st:{apsc:'off',one:'off'},e:act(['ff','pxBig'],['phone','pxSmall']),m:['풀프레임 · 스마트폰','6.0 µm · 1.2 µm','넓이 25배 차','넓은 창 · 좁은 창'],
 ps:{ff:'24 MP',pxBig:'6.0 µm · big pixels',phone:'50 MP',pxSmall:'1.2 µm · tiny pixels'},
 x:'화소는 빛을 받는 아주 작은 칸이고, MP(메가픽셀)는 화소 수를 100만 개 단위로 센 것입니다. 24 MP는 화소가 2,400만 개라는 뜻입니다. 24 MP 풀프레임은 한 칸의 한 변이 약 6.0 µm입니다. µm(마이크로미터)는 1 mm를 천 개로 나눈 길이입니다. 50 MP 스마트폰은 작은 센서를 더 잘게 나눕니다. 그래서 한 칸이 약 1.2 µm에 불과합니다. 넓이로 보면 풀프레임 화소 하나가 스마트폰 화소 25개만큼 넓습니다.',
 k:'화소 수가 많다고 화소가 큰 것은 아닙니다. 같은 피자를 24조각으로 나누느냐, 작은 피자를 50조각으로 나누느냐의 차이입니다.',xe:'A pixel is a tiny cell that receives light, and MP (megapixels) counts pixels in millions. 24 MP means 24 million pixels. On a 24 MP full-frame sensor, each pixel is about 6.0 µm across. A µm (micrometer) is one-thousandth of a millimeter. A 50 MP phone divides a small sensor even more finely, so each pixel is only about 1.2 µm. By area, one full-frame pixel is as large as 25 phone pixels.',ke:'More pixels does not mean bigger pixels. It is the difference between cutting the same pizza into 24 slices or a small pizza into 50.',
 f:[['ff','pxBig','Zoom in'],{n:['pxBig','6 µm each']},['phone','pxSmall','Zoom in'],{n:['pxSmall','1.2 µm each']}]},
{t:'어두우면 작은 화소가 거칠어진다',te:'Light per pixel and noise',se:'In dim light a big pixel catches about 2,500 bits of light while a tiny one catches about 100, so its noise shows much more.',s:'어두운 곳에서 큰 화소는 빛 알갱이를 약 2,500개, 작은 화소는 약 100개 받아 잡음 차이가 크다.',
 show:['ff','apsc','one','phone','pxBig','pxSmall','nClean','nNoisy'],st:{apsc:'off',one:'off'},e:act(['ff','pxBig'],['phone','pxSmall'],['pxBig','nClean'],['pxSmall','nNoisy']),m:['밤 사진 비교','같은 설정','흔들림 2% · 10%','큰 통과 작은 컵의 빗물'],
 ps:{pxBig:'~2,500 photons',pxSmall:'~100 photons',nClean:'Night · clean',nNoisy:'Night · grainy noise'},
 x:'빛은 광자라는 작은 알갱이로 들어오고, 들어오는 개수는 매번 조금씩 들쭉날쭉합니다. 이 들쭉날쭉함이 사진에 얼룩덜룩한 점으로 보이는 것이 잡음(노이즈)입니다. 밤의 꽃밭을 같은 설정으로 찍으면 큰 화소는 약 2,500개, 작은 화소는 약 100개의 광자를 받습니다. 많이 받을수록 들쭉날쭉함의 비율이 작아집니다. 그래서 큰 화소는 약 2%, 작은 화소는 약 10%가 흔들려 스마트폰 사진이 더 거칠어집니다.',
 k:'빗방울 몇 개를 컵으로 받으면 컵마다 양이 크게 다르지만, 큰 통으로 받으면 거의 비슷합니다. ISO(센서 신호를 키우는 정도)를 올려 밝게 만들어도 이미 받은 빛을 키울 뿐이라 잡음도 함께 커집니다.',xe:'Light arrives as tiny particles called photons, and the number that arrives varies a little each time. This unevenness shows up in photos as speckles, which is noise. Shoot the garden at night with the same settings and a big pixel catches about 2,500 photons while a small pixel catches about 100. The more you catch, the smaller the unevenness is in proportion. So big pixels vary by about 2% and small pixels by about 10%, making the phone photo grainier.',ke:'Catch a few raindrops in cups and each cup holds a very different amount, but big tubs end up almost equal. Raising ISO (how much the sensor signal is boosted) to brighten the photo only amplifies the light already caught, so noise grows too.',
 f:[{n:['ff','Dark: few photons']},['ff','pxBig','Light'],{n:['pxBig','2,500 in']},['pxBig','nClean','Photo','ack'],['phone','pxSmall','Light'],{n:['pxSmall','100 in']},['pxSmall','nNoisy','Photo','ack'],{n:['nNoisy','Grainy dots']}]},
{t:'크롭 팩터와 환산 초점 거리',te:'Crop factor and equivalent focal length',se:'A smaller sensor keeps only the middle of the lens image, so 50 mm on APS-C looks like 75 mm on full frame.',s:'작은 센서는 렌즈가 만든 상의 가운데만 담아서, APS-C의 50 mm는 풀프레임 75 mm처럼 보인다.',
 show:['ff','apsc','one','phone','lens50','vFF','vAPSC'],st:{one:'off'},e:act(['lens50','ff'],['lens50','apsc'],['ff','vFF'],['apsc','vAPSC']),m:['렌즈 하나, 센서 둘','50 mm × 1.5','75 mm처럼 보임','사진 가운데 오리기'],
 ps:{lens50:'Same 50 mm lens',vFF:'Full view · 47°',vAPSC:'Looks like 75 mm',phone:'6.9 mm ≈ 24 mm view'},
 x:'렌즈는 둥근 상을 만들고, 센서는 그중 자기 크기만큼만 잘라 담습니다. 같은 50 mm 렌즈를 APS-C 카메라에 끼우면 가운데 부분만 담깁니다. 그래서 풀프레임의 75 mm 렌즈로 찍은 것처럼 좁게 보입니다. 이렇게 풀프레임 기준으로 바꿔 말한 값을 환산 초점 거리라고 합니다. 스마트폰 렌즈의 진짜 초점 거리는 약 6.9 mm지만, 센서가 작아 환산하면 24 mm 광각이 됩니다.',
 k:'인쇄한 사진의 가운데만 가위로 오려 내는 것과 같습니다. 렌즈 자체는 바뀌지 않았고, 담기는 범위만 좁아졌습니다. 스마트폰 사양의 "24 mm" 같은 숫자는 대부분 이 환산값입니다.',xe:'A lens makes a round image, and the sensor captures only a piece of it the size of the sensor. Put the same 50 mm lens on an APS-C camera and only the middle part is captured. So it looks as narrow as a 75 mm lens on full frame. Stating it this way, in full-frame terms, is called the equivalent focal length. A phone lens’s real focal length is about 6.9 mm, but because the sensor is small, it works out to a 24 mm wide-angle equivalent.',ke:'It is like cutting out just the middle of a printed photo with scissors. The lens itself did not change; only the captured area got narrower. Numbers like “24 mm” in phone specs are mostly these equivalent values.',
 f:[['lens50','ff','Image circle'],['ff','vFF','Whole frame','ack'],{n:['vFF','Dashed = APS-C part']},['lens50','apsc','Same image'],['apsc','vAPSC','Middle only','ack'],{n:['vAPSC','Like 75 mm']}]},
{t:'환산 조리개: 밝기는 같아도 흐림은 다르다',te:'Equivalent aperture',se:'At the same f/1.8 both photos are equally bright, but the phone blurs the background only like f/6.3 on full frame.',s:'둘 다 f/1.8이면 밝기는 같지만, 스마트폰의 배경 흐림은 풀프레임 f/6.3 정도에 그친다.',
 show:['ff','apsc','one','phone','bkFF','bkPh'],st:{apsc:'off',one:'off'},e:act(['ff','bkFF'],['phone','bkPh']),m:['풀프레임 · 스마트폰','둘 다 f/1.8','흐림은 f/6.3급','큰 창과 작은 창'],
 ps:{ff:'24 mm · f/1.8',phone:'f/1.8 ≈ f/6.3 blur',bkFF:'Bg melts away',bkPh:'Bg mostly sharp'},
 x:'두 카메라로 같은 꽃을 같은 넓이(환산 24 mm)로 찍어 봅니다. f 값이 같으면 같은 셔터 속도에서 사진 밝기도 같습니다. 하지만 배경 흐림은 빛 구멍의 실제 크기에 달려 있습니다. 풀프레임 렌즈의 구멍은 약 13 mm인데, 스마트폰 렌즈의 구멍은 약 3.8 mm입니다. 그래서 스마트폰 f/1.8의 배경 흐림은 풀프레임 f/6.3 정도에 그칩니다. 이렇게 센서 크기에 맞춰 바꾼 f 값을 환산 조리개라고 합니다.',
 k:'방 안 밝기는 창 크기와 방 크기의 비율로 정해지지만, 들어오는 햇빛의 총량은 큰 방의 큰 창이 훨씬 많습니다. 스마트폰 인물 모드의 배경 흐림은 렌즈가 아니라 계산으로 만든 것입니다.',xe:'Shoot the same flower with both cameras at the same width (24 mm equivalent). With the same f-number and shutter speed, the photos are equally bright. But background blur depends on the real size of the light opening. The full-frame lens’s opening is about 13 mm, while the phone lens’s is about 3.8 mm. So the background blur of a phone at f/1.8 only matches full frame at about f/6.3. An f-number converted for sensor size like this is called the equivalent aperture.',ke:'A room’s brightness depends on the ratio of window size to room size, but a big room with a big window lets in far more total sunlight. The background blur in a phone’s portrait mode is made by computation, not by the lens.',
 f:[{n:['ff','Hole 13 mm']},['ff','bkFF','Photo','ack'],{n:['phone','Hole 3.8 mm']},['phone','bkPh','Photo','ack'],{n:['bkPh','Little blur']}]},
{t:'다이내믹 레인지: 밝은 곳과 어두운 곳을 함께',te:'Dynamic range',se:'Dynamic range is how wide a span of light, from bright sky to dark shadow, one photo can keep.',s:'다이내믹 레인지는 밝은 하늘부터 어두운 그늘까지, 사진 한 장이 함께 담는 밝기의 폭이다.',
 show:['ff','apsc','one','phone','drFF','drPh'],st:{apsc:'off',one:'off'},e:act(['ff','drFF'],['phone','drPh']),m:['맑은 날 꽃밭','14단 · 10단 안팎','넘치면 흰색','큰 그릇과 작은 그릇'],
 ps:{ff:'~14 stops',phone:'~10 stops · 1 shot',drFF:'Sky + shadows kept',drPh:'Sky white, shade dark'},
 x:'맑은 날에는 하늘과 꽃 그늘의 밝기 차이가 아주 큽니다. 화소는 정해진 양의 빛만 담을 수 있어서, 넘치면 하얗게 날아가고 너무 적으면 까맣게 뭉개집니다. 그 사이 폭을 다이내믹 레인지라 하고, 밝기가 두 배 차이 날 때마다 한 "단(stop)"으로 셉니다. 큰 화소의 풀프레임은 약 14단을 담습니다. 스마트폰 센서는 한 장에 약 10단이라, 하늘이 하얗게 날아가기 쉽습니다.',
 k:'큰 그릇은 물을 많이 담아 넘치지 않고, 작은 그릇은 금방 넘칩니다. 스마트폰은 밝기를 달리한 여러 장을 합치는 HDR로 이 부족함을 메웁니다.',xe:'On a sunny day the brightness gap between the sky and the shade under the flowers is huge. A pixel can hold only a fixed amount of light, so too much blows out to white and too little crushes to black. The range in between is called dynamic range, counted in “stops,” where each stop is a doubling of brightness. A full-frame sensor with big pixels holds about 14 stops. A phone sensor holds about 10 stops in one shot, so the sky blows out easily.',ke:'A big bowl holds a lot of water without overflowing; a small one overflows quickly. Phones make up for this with HDR, which merges several shots at different brightness.',
 f:[{n:['ff','Bright sky + dark shade']},['ff','drFF','Photo','ack'],{n:['drFF','All detail kept']},['phone','drPh','Photo','ack'],{n:['drPh','Sky overflows']}]},
{t:'화소가 많다고 늘 좋은 것은 아니다',te:'More megapixels is not always better',se:'24 MP already makes a large print and is about three 4K screens; phones often merge 4 pixels into 1 for cleaner photos.',s:'24 MP면 큰 인쇄도 충분하고 4K 화면의 약 세 배다. 스마트폰은 화소 4개를 하나로 합쳐 더 깨끗하게 찍는다.',
 show:['ff','apsc','one','phone','print','mon4k','pxBin'],st:{apsc:'off',one:'off'},e:act(['ff','print'],['ff','mon4k'],['phone','pxBin']),m:['화소 수의 쓰임','24 MP · 12.5 MP','4K 화면 = 8.3 MP','신문 사진의 점'],
 ps:{print:'Print 50×34 cm · sharp',mon4k:'4K screen = 8.3 MP',pxBin:'4 pixels → 1 · cleaner',ff:'24 MP is plenty'},
 x:'24 MP 사진은 선명하게 인쇄해도 약 50×34 cm까지 나옵니다. 4K 화면은 약 830만 화소라서, 사진의 화소를 다 보여 주지도 못합니다. 화소를 6,000만 개로 늘리면 크게 잘라 쓰기는 좋지만, 파일이 커지고 작은 손떨림도 더 잘 보입니다. 50 MP 스마트폰은 평소 이웃한 화소 4개를 하나로 묶어 씁니다. 이를 비닝이라 하며, 1,250만 화소가 되는 대신 큰 화소처럼 빛을 더 받아 잡음이 줄어듭니다.',
 k:'신문 사진도 가까이 보면 점이지만 떨어져 보면 충분히 선명합니다. 사진의 질은 화소 수 하나가 아니라 센서 크기, 렌즈, 처리가 함께 정합니다.',xe:'A 24 MP photo prints sharply up to about 50×34 cm. A 4K screen has about 8.3 million pixels, so it can’t even show all of the photo’s pixels. Going up to 60 million pixels is good for heavy cropping, but files get bigger and even small hand shake shows more. A 50 MP phone usually combines 4 neighboring pixels into one. This is called binning: you get 12.5 MP, but each combined pixel catches more light like a big pixel, so noise drops.',ke:'Newspaper photos are dots up close but look sharp enough from a distance. Photo quality is decided not by pixel count alone but by sensor size, lens and processing together.',
 f:[['ff','print','6000×4000'],{n:['print','Big print OK']},['ff','mon4k','Shrink to 8.3 MP'],['phone','pxBin','50 MP'],{n:['pxBin','Merge 2×2']},{n:['phone','12.5 MP · less noise']}]}];
""" + SPACE + r"""
const MLAB=['비교 대상','설정 · 크기','핵심 숫자','비유'];
"""

out.update({
    "lenses": lesson(TPL, title="렌즈와 초점 거리", h1="렌즈를 바꾸면 사진이 어떻게 달라질까",
                     lead="같은 자리에서 꽃과 언덕을 찍으며 렌즈만 바꿔 봅니다. 초점 거리와 화각, 광각과 망원, 원근, 줌과 단렌즈, 왜곡, 손떨림 보정을 7단계로 따라가 보세요.",
                     aria="렌즈와 초점 거리 구성도", note="화각은 풀프레임 카메라의 대각선 기준 대략값입니다.",
                     rtitle="Lenses &amp; Focal Length", data=LENSES),
    "focus": lesson(TPL, title="초점과 심도", h1="카메라는 어떻게 초점을 맞출까",
                    lead="2 m 앞의 미나와 뒤쪽 나무를 계속 찍으며 초점을 따라갑니다. 대비 AF와 위상차 AF, AF-S와 AF-C, 눈 추적, 심도와 보케, 수동 초점을 7단계로 살펴보세요.",
                    aria="자동 초점과 심도 구성도", note="심도는 풀프레임, 50 mm 기준의 대략값입니다.",
                    rtitle="Focus &amp; Depth of Field", data=FOCUS),
    "sensorsize": lesson(TPL, title="센서 크기와 화소", h1="센서가 크면 무엇이 좋아질까",
                         lead="같은 꽃밭을 풀프레임과 스마트폰 센서로 찍어 비교합니다. 센서 크기, 화소 크기와 잡음, 크롭 팩터, 환산 조리개, 다이내믹 레인지, 화소 수를 7단계로 따라가 보세요.",
                         aria="센서 크기 비교 구성도", note="크기와 수치는 대표적인 카메라와 스마트폰 기준 대략값입니다.",
                         rtitle="Sensor Size &amp; Pixels", data=SENSOR),
})
