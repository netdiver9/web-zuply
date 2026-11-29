# Executed by build_one.py / build_lessons.py: unique IDs, CAP, transactions and consensus lessons.

# ---- custom isometric icons, shared by the lessons below ----
ICONS = r"""
const DEV_EXTRA=(n,s)=>{let g='',top;const f1=v=>(+v).toFixed(1),PAL=p=>[`url(#t-${p})`,`var(--${p}3)`,`var(--${p}4)`],PAPER=['var(--w1)','var(--w2)','var(--w3)'],
 TX=(x,y,sz,c,t)=>`<text x="${f1(x)}" y="${f1(y)}" style="font:700 ${f1(sz)}px 'Space Grotesk',sans-serif;fill:${c};text-anchor:middle;dominant-baseline:central">${t}</text>`;
 if(n.t==='tkt'){const U=s*.25,V=s*.21,Z=s*.62,W=2*U,zz=Z*.035;
  let tk=`M${f1(W*.27)} ${f1(Z*.545)}H${f1(W*.73)}V${f1(Z*.84)}`;for(let i=0;i<8;i++)tk+=`L${f1(W*.73-(i+.5)*W*.0575)} ${f1(Z*.84+(i%2?0:zz))}`;tk+=`L${f1(W*.27)} ${f1(Z*.84)}Z`;
  const lf=`<rect x="${f1(W*.1)}" y="${f1(Z*.09)}" width="${f1(W*.8)}" height="${f1(Z*.28)}" rx="2" fill="#15191c"/>`+TX(W*.5,Z*.23,s*.12,'#ff7a6b',n.chip||'042')+
   `<rect x="${f1(W*.18)}" y="${f1(Z*.5)}" width="${f1(W*.64)}" height="${f1(Z*.06)}" rx="1.5" fill="#15191c"/>`+
   `<path class="olt" d="${tk}" fill="#fffdf6"/><path d="M${f1(W*.34)} ${f1(Z*.64)}h${f1(W*.32)}M${f1(W*.34)} ${f1(Z*.72)}h${f1(W*.2)}" stroke="#9ea9b2" stroke-width="1.4" stroke-linecap="round"/>`;
  let rf='';for(let i=0;i<4;i++)rf+=`<path d="M${f1(2*V*.22)} ${f1(Z*(.5+i*.07))}h${f1(2*V*.5)}" stroke="var(--v4)" stroke-width="1.6" stroke-linecap="round"/>`;rf+=LED(2*V*.78,Z*.18,s*.022,'#2ee58a');
  const tp=`<circle r="${f1(U*.42)}" fill="#c93a3f" stroke="var(--ol)" stroke-width="1.2"/><circle cx="${f1(-U*.05)}" cy="${f1(-U*.05)}" r="${f1(U*.26)}" fill="#ef5b5f"/>`;
  g=csh(U,V)+box(U,V,Z,0,PAL('v'),{lf,rf,top:tp});top=-(U+V)*ISO-Z}
 else if(n.t==='clk'){const U=s*.3,V=s*.1,Z=s*.62,z0=s*.05,W=2*U,cx=U,cy=Z*.5,r=Math.min(U,Z*.5)*.82;
  let tk='';for(let i=0;i<12;i++){const a=i*Math.PI/6,r1=r*(i%3?.82:.68);tk+=`M${f1(cx+Math.cos(a)*r1)} ${f1(cy+Math.sin(a)*r1)}L${f1(cx+Math.cos(a)*r*.9)} ${f1(cy+Math.sin(a)*r*.9)}`}
  const lf=`<circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(r)}" fill="#fffdf6" stroke="var(--ol)" stroke-width="1.6"/><path d="${tk}" stroke="#3f5148" stroke-width="1.3"/>`+
   `<path d="M${f1(cx)} ${f1(cy)}L${f1(cx)} ${f1(cy-r*.62)}M${f1(cx)} ${f1(cy)}L${f1(cx+r*.42)} ${f1(cy+r*.16)}" stroke="#1b2a22" stroke-width="2.4" stroke-linecap="round"/>`+
   `<path d="M${f1(cx)} ${f1(cy)}L${f1(cx-r*.34)} ${f1(cy+r*.64)}" stroke="#e5484d" stroke-width="1.3" stroke-linecap="round"/><circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(s*.022)}" fill="#1b2a22"/>`;
  const z1=Z+z0,bell=k=>{const x=k*U*.62,y=k*U*.62*ISO-z1-s*.01,rb=s*.07;return `<path d="M${f1(x)} ${f1(y)}v${f1(s*.03)}" stroke="var(--ol)" stroke-width="1.6"/><path class="ol" d="M${f1(x-rb)} ${f1(y)}A${f1(rb)} ${f1(rb)} 0 0 1 ${f1(x+rb)} ${f1(y)}Z" fill="${GOLD}"/>`};
  g=csh(U,V*1.6)+box(U*1.08,V*1.8,z0,0,DARK)+box(U,V,Z,z0,PAL('v'),{lf})+bell(-1)+bell(1)+`<circle cx="0" cy="${f1(-z1-s*.075)}" r="${f1(s*.025)}" fill="var(--ol)"/>`;top=-z1-(U+V)*ISO-s*.1}
 else if(n.t==='rdb'){const r=s*.33,ry=r*ISO,h=s*.5,p=n.p||'b';
  g=`<ellipse class="sh" cx="0" cy="${f1(ry*.4)}" rx="${f1(r*1.15)}" ry="${f1(ry*.9)}"/><path class="ol" d="M${-r} ${-h}V0A${r} ${ry} 0 0 0 ${r} 0V${-h}Z" fill="url(#s-${p})"/>`+
   [.34,.67].map(k=>`<path class="ol" d="M${-r} ${f1(-h*k)}A${r} ${ry} 0 0 0 ${r} ${f1(-h*k)}" fill="none"/>`).join('')+
   [.17,.5,.83].map(k=>LED(r*.62,-h*k+ry*.62,s*.02,k===.5&&n.led?n.led:'#2ee58a')).join('')+
   `<ellipse class="ol" cx="0" cy="${-h}" rx="${r}" ry="${ry}" fill="url(#t-${p})"/>`+
   (n.chip?`<g transform="matrix(.8 ${f1(ISO*.8)} -.8 ${f1(ISO*.8)} 0 ${f1(-h)})"><text class="chip" x="0" y="0" style="fill:var(--ink)">${n.chip}</text></g>`:'');top=-h-ry}
 else if(n.t==='vault'){const U=s*.29,V=s*.27,Z=s*.52,W=2*U,dx=W*.44,dy=Z*.52,dr=Z*.2;
  let sp='';for(let i=0;i<3;i++){const a=i*2*Math.PI/3-Math.PI/2;sp+=`M${f1(W*.76)} ${f1(dy)}l${f1(Math.cos(a)*Z*.11)} ${f1(Math.sin(a)*Z*.11)}`}
  let tk='';for(let i=0;i<8;i++){const a=i*Math.PI/4;tk+=`M${f1(dx+Math.cos(a)*dr*.72)} ${f1(dy+Math.sin(a)*dr*.72)}L${f1(dx+Math.cos(a)*dr*.92)} ${f1(dy+Math.sin(a)*dr*.92)}`}
  const lf=`<rect x="${f1(W*.09)}" y="${f1(Z*.1)}" width="${f1(W*.82)}" height="${f1(Z*.8)}" rx="3" fill="#3d454c" stroke="#15191c" stroke-width="1.2"/>`+
   `<circle cx="${f1(dx)}" cy="${f1(dy)}" r="${f1(dr)}" fill="${GOLD}" stroke="#15191c" stroke-width="1.2"/><path d="${tk}" stroke="#7a5a12" stroke-width="1.1"/><circle cx="${f1(dx)}" cy="${f1(dy)}" r="${f1(dr*.3)}" fill="#7a5a12"/>`+
   `<path d="${sp}" stroke="#d9dfe4" stroke-width="2.2" stroke-linecap="round"/><circle cx="${f1(W*.76)}" cy="${f1(dy)}" r="${f1(Z*.035)}" fill="#d9dfe4"/>`;
  const rf=[.25,.75].map(y=>`<rect x="${f1(2*V*.06)}" y="${f1(Z*y-Z*.06)}" width="${f1(2*V*.1)}" height="${f1(Z*.12)}" rx="1" fill="#15191c"/>`).join('')+LED(2*V*.7,Z*.2,s*.02,n.led||'#2ee58a');
  g=csh(U,V)+box(U,V,Z,0,DARK,{lf,rf,top:n.chip?`<text class="chip" x="0" y="0" style="fill:#f4f7f9">${n.chip}</text>`:''});top=-(U+V)*ISO-Z}
 else if(n.t==='wal'){const U=s*.3,V=s*.36,zc=s*.035,zp=s*.1,u=U*.92,v=V*.9;
  let rows='';const cs=['#2ee58a','#2ee58a','#2ee58a','#f5a300'];for(let i=0;i<4;i++){const y=-v*.42+i*v*.36;rows+=`<rect x="${f1(-u*.72)}" y="${f1(y-v*.08)}" width="${f1(u*.2)}" height="${f1(v*.16)}" rx="1.5" fill="${cs[i]}" stroke="var(--ol)" stroke-width=".8"/><rect x="${f1(-u*.42)}" y="${f1(y-v*.05)}" width="${f1(u*(i%2?.9:1.1))}" height="${f1(v*.1)}" rx="1.5" fill="var(--v3)"/>`}
  const tp=`<rect x="${f1(-u*.86)}" y="${f1(-v*.9)}" width="${f1(u*1.72)}" height="${f1(v*.24)}" rx="2" fill="var(--v4)"/>`+rows;
  let lf='';for(let i=1;i<4;i++)lf+=`<path d="M0 ${f1(zp*i/4)}H${f1(2*u)}" stroke="var(--w4)" stroke-width=".8"/>`;
  g=csh(U,V)+box(U,V,zc,0,PAL('v'))+`<g transform="translate(${f1(-U*.9)} ${f1(-U*.9*ISO)})">`+box(U*.1,V,zp+zc*1.6,0,PAL('v'))+`</g>`+box(u,v,zp,zc,PAPER,{top:tp,lf});top=-(U+V)*ISO-zp-zc*2}
 else if(n.t==='rnode'){const U=s*.22,V=s*.25,Z=s*.6,W=2*U;
  let lf='';const L=n.log||4;for(let i=0;i<5;i++)lf+=`<rect x="${f1(W*(.1+i*.165))}" y="${f1(Z*.12)}" width="${f1(W*.13)}" height="${f1(Z*.13)}" rx="1" fill="${i<L?'#2ee58a':'var(--w1)'}" stroke="#15191c" stroke-width=".9"/>`;
  for(let i=0;i<3;i++)lf+=`<rect x="${f1(W*.1)}" y="${f1(Z*(.42+i*.15))}" width="${f1(W*.8)}" height="${f1(Z*.08)}" rx="1" fill="#2a3138"/>`;
  const rf=LED(2*V*.3,Z*.2,s*.02,'#2ee58a')+LED(2*V*.5,Z*.2,s*.02,'#2ee58a')+`<path d="M${f1(2*V*.2)} ${f1(Z*.6)}h${f1(2*V*.6)}M${f1(2*V*.2)} ${f1(Z*.7)}h${f1(2*V*.6)}" stroke="var(--m4)" stroke-width="1.4" stroke-linecap="round"/>`;
  g=csh(U,V)+box(U,V,Z,0,PAL('m'),{lf,rf,top:n.chip?`<text class="chip" x="0" y="0" style="fill:#2a3138">${n.chip}</text>`:''});top=-(U+V)*ISO-Z}
 else return null;
 return {g,top}};
"""

UNIQUEIDS = r"""
const NODES={s1:{t:'srv',chip:'A',l:'앱 서버 A',e:'App server A',tile:'g'},s2:{t:'srv',chip:'B',l:'앱 서버 B',e:'App server B',tile:'g'},db1:{t:'db',l:'DB 1',e:'Database 1',tile:'b'},db2:{t:'db',l:'DB 2',e:'Database 2',tile:'b'},tkt:{t:'tkt',chip:'2001',l:'티켓 서버',e:'Ticket server',tile:'a'},clk:{t:'clk',l:'시계',e:'Clock (NTP)',tile:'v'}};
const LAND={s1:[0,.08],s2:[0,.95],db1:[1,.08],db2:[1,.95],tkt:[.5,.5],clk:[.5,.5]};
const PORT={s1:[0,0],s2:[0,1],db1:[1,0],db2:[1,1],tkt:[.5,.5],clk:[.5,.5]};
const ZONES=[];
const ALL=[['s1','db1'],['s2','db1'],['s2','db2'],['s1','tkt'],['s2','tkt'],['s1','clk'],['s2','clk']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const NOX=(...p)=>act(...p).filter(([a,b])=>!(a==='s2'&&b==='db1'));
const D4=['s1','s2','db1','db2'];
const STEPS=[
{t:'DB 한 대가 번호를 센다',te:'One database counts up',se:'With one database, AUTO_INCREMENT hands out 1042, 1043… and never repeats a number.',s:'데이터베이스가 한 대면 AUTO_INCREMENT가 1042, 1043… 순서대로 번호를 매긴다.',show:['s1','s2','db1'],e:act(['s1','db1'],['s2','db1']),m:['DB 1','8바이트','만든 순서대로','번호표 기계 한 대'],
 x:'주문, 회원, 게시글처럼 저장하는 모든 것에는 서로 겹치지 않는 번호, 즉 고유 ID가 필요합니다. 데이터베이스가 한 대라면 가장 쉬운 방법은 AUTO_INCREMENT(자동 증가)입니다. 앱 서버 A가 주문을 넣으면 DB가 1042번을 주고, 이어서 앱 서버 B가 넣으면 1043번을 줍니다. 번호를 세는 곳이 DB 한 곳뿐이니 같은 번호가 두 번 나올 수 없고, 번호 순서가 곧 만들어진 순서입니다. 8바이트 정수(BIGINT)면 약 922경 개까지 셀 수 있어 개수 걱정도 없습니다.',
 k:'숫자가 작고 순서대로라서 사람이 읽기 쉽고, 인덱스 끝에 차곡차곡 붙어 저장도 효율적입니다. 문제는 "세는 곳이 한 곳뿐"이라는 바로 그 전제에 있습니다.',
 ps:{db1:'Next id: 1044',s1:'Got 1042',s2:'Got 1043'},
 f:[['s1','db1','INSERT order'],{n:['db1','id = 1042']},['db1','s1','1042','ack'],['s2','db1','INSERT order'],{n:['db1','id = 1043']},['db1','s2','1043','ack']]},
{t:'DB를 나누면 번호가 겹친다',te:'Two databases, duplicate IDs',se:'After splitting into two databases, each counts on its own and both issue 1044.',s:'DB를 두 대로 나누면 각자 따로 세기 때문에 둘 다 1044번을 준다.',show:D4,e:act(['s1','db1'],['s2','db2']),m:['DB 1 · DB 2','8바이트','DB마다 따로','번호표 기계 두 대'],
 x:'주문이 초당 수만 건으로 늘어 DB를 두 대로 나눴다고 해 봅시다. 이제 DB 1과 DB 2는 서로의 번호를 모른 채 각자 1044, 1045…로 셉니다. 앱 서버 A의 주문은 DB 1에서 1044번을, 앱 서버 B의 주문은 DB 2에서 똑같이 1044번을 받습니다. 나중에 두 DB의 주문을 모아 통계를 내거나 고객센터에서 "주문 1044번"을 찾으면 어느 주문인지 알 수 없습니다. 그렇다고 번호를 줄 때마다 두 DB가 서로 확인하면 모든 쓰기가 느려지고, 한 대만 멈춰도 전체가 멈춥니다.',
 k:'DB 1은 홀수, DB 2는 짝수만 쓰도록 시작값과 간격을 다르게 주는 방법도 있습니다. 하지만 DB를 세 대로 늘리는 순간 규칙을 다시 짜야 해서 오래 버티기 어렵습니다.',
 ps:{db1:'Issued 1044',db2:'Also 1044',s2:'Uniqueness fail'},
 f:[{p:[['s1','db1','INSERT'],['s2','db2','INSERT']]},{n:['db1','id = 1044']},{n:['db2','id = 1044']},{p:[['db1','s1','1044','ack'],['db2','s2','1044','ack']]},{n:['s2','Same ID twice!']}]},
{t:'UUID: 아무와도 상의하지 않는다',te:'UUID: no coordination at all',se:'Each server rolls a random 128-bit UUID by itself. A collision is practically impossible.',s:'각 서버가 128비트 무작위 값 UUID를 혼자 만든다. 겹칠 확률은 사실상 0이다.',show:D4,e:act(['s1','db1'],['s2','db2']),m:['각 앱 서버','16바이트 (36글자)','없음 (무작위)','복권 번호 뽑기'],
 x:'UUID(버전 4)는 128비트 중 122비트를 무작위로 채운 값으로, 3f2a9c1e-…처럼 36글자로 적습니다. 앱 서버가 DB에 묻지 않고 그 자리에서 만들기 때문에 서버가 몇 대든 기다림이 없습니다. 경우의 수가 약 5.3×10³⁶개라서, 1초에 10억 개씩 약 85년을 만들어야 겹치는 쌍이 하나라도 생길 확률이 50%쯤 됩니다. 대신 정수 ID의 두 배인 16바이트를 차지하고, 순서가 뒤죽박죽이라 B-트리 인덱스의 아무 페이지에나 끼어듭니다. 그래서 쓰기가 잦은 큰 테이블에서는 페이지 분할이 늘고 메모리 캐시 효율도 떨어집니다.',
 k:'무작위 ID는 만든 순서를 알려 주지 않습니다. "최근 주문 20개"를 보려면 만든 시각 열을 따로 두고, 그 열에도 인덱스를 만들어야 합니다.',
 ps:{s1:'uuid 3f2a…9c1e',s2:'uuid b07e…41d2',db1:'Inserts scattered'},
 f:[{n:['s1','Roll 122 random bits']},{n:['s1','3f2a9c1e-…']},{n:['s2','b07e41d2-…']},{p:[['s1','db1','INSERT 3f2a…','push'],['s2','db2','INSERT b07e…','push']]},{n:['db1','Random spot in index']},{n:['db2','Random spot in index']}]},
{t:'티켓 서버와 번호 묶음',te:'A ticket server hands out ranges',se:'A central ticket server gives each app server a block of 1,000 numbers at a time.',s:'번호만 세는 티켓 서버가 앱 서버마다 1,000개씩 번호 묶음을 나눠 준다.',show:['s1','s2','tkt','db1','db2'],e:NOX(['s1','tkt'],['s2','tkt'],['s1','db1'],['s2','db2']),m:['티켓 서버','8바이트','대략 순서대로','번호표 뭉치 나눠 주기'],
 x:'번호를 세는 일만 따로 떼어 티켓 서버에 맡기는 방법도 있습니다. 번호 하나마다 묻으면 요청마다 왕복이 생기므로, 앱 서버 A는 1~1,000번을, 앱 서버 B는 1,001~2,000번을 한 번에 묶음으로 받아 둡니다. 그러면 1,000개를 다 쓸 때까지는 티켓 서버에 묻지 않고 메모리에서 하나씩 꺼내 씁니다. 티켓 서버는 "다음 묶음은 2,001번부터"라는 숫자 하나만 디스크에 안전하게 적어 두면 됩니다. 앱 서버가 재시작되면 쓰다 남은 번호는 버려져 빈틈이 생기지만, 같은 번호가 두 번 나오지는 않습니다.',
 k:'티켓 서버가 멈추면 새 묶음을 받을 수 없으니, 보통 두 대를 두고 한 대는 홀수, 한 대는 짝수 묶음만 나눠 주게 합니다. 서버마다 묶음이 달라 번호가 정확한 시간 순서는 아닙니다.',
 ps:{tkt:'Next: 2,001',s1:'Using 1–1,000',s2:'Using 1,001–2,000'},
 f:[['s1','tkt','Need IDs'],['tkt','s1','1 – 1,000','ack'],['s2','tkt','Need IDs'],['tkt','s2','1,001 – 2,000','ack'],{n:['tkt','Saved: next = 2,001']},{p:[['s1','db1','INSERT id 1','push'],['s2','db2','INSERT id 1,001','push']]},{n:['s1','Next: 2, 3, 4 … locally']}]},
{t:'스노플레이크: 64비트를 세 칸으로',te:'Snowflake: one 64-bit number, three parts',se:'Pack the time in milliseconds, a machine number and a counter into one 64-bit integer.',s:'밀리초 시각, 기계 번호, 순번을 64비트 정수 하나에 나눠 담는다.',show:['s1','s2','clk'],e:act(['s1','clk'],['s2','clk']),m:['각 앱 서버','8바이트 (64비트)','시간 순서대로','날짜·지점·순번 영수증'],
 x:'트위터가 공개한 스노플레이크(Snowflake) 방식은 64비트 정수를 칸으로 나눕니다. 맨 앞 1비트는 비워 두고, 41비트에는 기준일부터 지난 밀리초를, 10비트에는 기계 번호(0~1,023)를, 마지막 12비트에는 같은 밀리초 안의 순번(0~4,095)을 넣습니다. 41비트로 밀리초를 세면 약 69년을 담을 수 있습니다. 기계 번호는 배포할 때 서버마다 한 번만 겹치지 않게 정해 주면 되므로, 그 뒤로는 아무와도 상의하지 않고 ID를 만듭니다. 한 기계가 1 ms에 최대 4,096개, 1초에 약 400만 개를 만들 수 있습니다.',
 k:'중앙 서버 없이도 겹치지 않는 비결은 칸의 역할 분담에 있습니다. 기계가 다르면 기계 번호 칸이 다르고, 같은 기계 안에서는 시각과 순번이 겹침을 막습니다.',
 ps:{clk:'41-bit ms clock',s1:'Machine 7',s2:'Machine 12'},
 f:[{n:['clk','41 bits: time (ms)']},{n:['s1','10 bits: machine 7']},{n:['s2','10 bits: machine 12']},{n:['s1','12 bits: sequence']},{n:['s1','1 + 41 + 10 + 12 = 64']}]},
{t:'시간순으로 정렬되는 ID',te:'IDs that sort by time',se:'Server A reads the clock, appends its machine number and a sequence, and gets an ID that sorts by time.',s:'시각이 맨 앞 칸에 있어서, 숫자 크기 순서가 곧 만든 시간 순서가 된다.',show:['s1','s2','clk','db1'],e:NOX(['s1','clk'],['s1','db1']),m:['앱 서버 A','8바이트','시간 순서대로','날짜순 영수증 철'],
 x:'앱 서버 A가 시계를 보니 기준일로부터 1,700,000,000,000 ms가 지났습니다. 이 값을 22비트 왼쪽으로 밀고, 기계 번호 7과 순번 0을 붙이면 7130316800000028672라는 ID가 됩니다. 같은 밀리초에 주문이 또 오면 순번만 1로 올려 …028673이 되고, 다음 밀리초가 되면 순번은 0으로 돌아갑니다. 시각이 맨 앞 칸에 있으니 나중에 만든 ID일수록 숫자가 크고, DB 인덱스에서도 늘 맨 끝에 붙어 UUID처럼 흩어지지 않습니다. "ID가 X보다 큰 주문"이 곧 "X 이후의 주문"이라 목록을 이어서 불러오기도 쉽습니다.',
 k:'서버끼리 시계가 몇 ms 어긋나면 다른 서버의 ID와는 순서가 살짝 뒤바뀔 수 있습니다. 그래서 이런 ID를 "대략 시간순(k-sortable)"이라고 부릅니다.',
 ps:{clk:'1,700,000,000,000 ms',s1:'Seq 0 → 1',db1:'Appended at the end'},
 f:[['s1','clk','Time?'],['clk','s1','1,700,000,000,000','ack'],{n:['s1','time | 7 | seq 0']},['s1','db1','INSERT …028672','push'],{n:['s1','Same ms → seq 1']},['s1','db1','INSERT …028673','push'],{n:['db1','Always at the end']}]},
{t:'시계가 뒤로 가면',te:'When the clock jumps back',se:'If time sync moves the clock back, an old timestamp could repeat, so the generator waits.',s:'시각 맞춤(NTP)으로 시계가 뒤로 가면 같은 시각이 또 오므로, 생성기는 따라잡을 때까지 기다린다.',show:['s1','s2','clk','db1'],e:NOX(['s1','clk'],['s1','db1']),m:['앱 서버 A','8바이트','되감기면 기다림','시곗바늘 되돌리기 금지'],
 x:'서버 시계는 조금씩 빨라지거나 느려져서, NTP라는 시각 맞춤 서비스가 주기적으로 바로잡습니다. 이때 앱 서버 A의 시계가 5 ms 뒤로 돌아갔다고 해 봅시다. 그 5 ms 동안은 이미 써 버린 시각이 다시 찾아와, 앞서 만든 ID와 똑같은 값이 나올 수 있습니다. 그래서 생성기는 마지막으로 쓴 시각을 기억해 두고, 현재 시각이 그보다 작으면 ID를 만들지 않고 따라잡을 때까지 기다립니다. 몇 ms라면 잠깐 기다리면 되지만, 몇 초 이상 뒤로 가면 오류를 내고 경보를 울려 사람이 확인하게 합니다.',
 k:'UUID 버전 7과 ULID는 같은 생각을 128비트에 담았습니다. 앞쪽 48비트가 밀리초 시각이라 시간순으로 정렬되면서, 기계 번호 대신 무작위 비트로 겹침을 피합니다.',
 ps:{clk:'Moved back 5 ms',s1:'Waiting 5 ms',db1:'No duplicates'},
 f:[['clk','s1','Sync: −5 ms','beat'],{n:['s1','Now < last used time']},{n:['s1','Pause · wait 5 ms']},{w:500},{n:['s1','Clock caught up']},['s1','db1','INSERT (new ms)','push'],{n:['db1','No duplicates']}]}];
const MLAB=['ID를 만드는 곳','ID 크기','정렬 순서','비유'];
"""

CAP = r"""
const NODES={u1:{t:'ph',l:'서울 사용자',e:'Seoul user',tile:'a'},r1:{t:'rdb',p:'b',chip:'SEL',l:'서울 복제본',e:'Seoul DB',tile:'b'},wan:{t:'rt',p:'v',l:'지역 간 연결',e:'Inter-region link',tile:'v'},r2:{t:'rdb',p:'g',chip:'VA',l:'버지니아 복제본',e:'Virginia DB',tile:'g'},u2:{t:'ph',c:'#c9b8ff',l:'미국 사용자',e:'US user',tile:'a'},r3:{t:'rdb',p:'a',chip:'TYO',l:'도쿄 복제본',e:'Tokyo DB',tile:'w'}};
const LAND={u1:[0,0],r1:[.2,.52],wan:[.5,0],r2:[.8,.52],u2:[1,0],r3:[.5,1]};
const PORT={u1:[.04,0],u2:[.96,0],wan:[.5,.24],r1:[.04,.68],r2:[.96,.68],r3:[.5,1]};
const ZONES=[];
const ALL=[['u1','r1'],['r1','wan'],['wan','r2'],['r2','u2'],['r1','r3'],['r2','r3']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const SHOW=['u1','r1','wan','r2','u2'];
const STEPS=[
{t:'두 지역에 같은 데이터',te:'One dataset, two regions',se:'The same data is copied to Seoul and Virginia, so every user reads from a nearby replica.',s:'같은 데이터를 서울과 버지니아에 복제해, 사용자는 가까운 복제본에서 읽는다.',show:SHOW,e:act(['u1','r1'],['r1','wan'],['wan','r2'],['r2','u2']),m:['서울 · 버지니아','가까운 곳에서 약 5 ms','양쪽이 같음','두 지점의 같은 장부'],
 x:'세계 곳곳에 사용자가 있는 서비스는 데이터를 여러 지역에 복제해 둡니다. 서울 사용자는 서울 복제본을, 미국 사용자는 버지니아 복제본을 읽으면 바다 건너 왕복(약 180 ms)을 기다리지 않아도 됩니다. 한쪽에 쓰기가 생기면 지역 간 연결로 다른 쪽에도 같은 변경을 보내 둘을 맞춥니다. 예시로 김 씨의 은행 잔액 100,000원과 어느 게시글의 좋아요 1,203개가 양쪽에 똑같이 들어 있습니다. 평소에는 아무 문제가 없습니다.',
 k:'복제본이 여러 지역에 있으면 한 지역의 데이터센터가 통째로 멈춰도 서비스를 이어 갈 수 있습니다. 대신 "모든 복제본이 늘 같은가"라는 새 질문이 생깁니다.',
 ps:{r1:'₩100,000 · v1',r2:'₩100,000 · v1',wan:'RTT ~180 ms'},
 f:[{n:['r1','Balance ₩100,000']},{n:['r2','Balance ₩100,000']},{p:[['u1','r1','Read'],['u2','r2','Read']]},{p:[['r1','u1','₩100,000 · 5 ms','ack'],['r2','u2','₩100,000 · 5 ms','ack']]}]},
{t:'쓰기는 바다를 건너 복제된다',te:'Writes cross the ocean',se:'A withdrawal in Seoul is applied locally, then sent over the link to Virginia.',s:'서울에서 출금하면 서울 복제본이 먼저 바뀌고, 같은 변경이 연결을 타고 버지니아로 간다.',show:SHOW,e:act(['u1','r1'],['r1','wan'],['wan','r2']),m:['서울 → 버지니아','편도 약 90 ms','곧 같아짐','본점 장부를 지점에 팩스'],
 x:'김 씨가 서울에서 30,000원을 출금합니다. 서울 복제본은 잔액을 70,000원(버전 2)으로 바꾸고, 같은 변경을 지역 간 연결로 버지니아에 보냅니다. 편도 약 90 ms 뒤 버지니아도 70,000원이 됩니다. 이렇게 연결이 살아 있으면 두 복제본은 1초도 안 되어 같아집니다. 문제는 이 연결이 언제나 살아 있다고 믿을 수 없다는 것입니다.',
 k:'해저 케이블 손상, 라우터 설정 실수, 방화벽 문제로 두 지역이 서로를 못 보는 일은 실제로 드물지 않습니다. 분산 시스템은 이것을 예외가 아니라 언젠가 반드시 오는 일로 봅니다.',
 ps:{r1:'₩70,000 · v2',r2:'₩70,000 · v2',u1:'Withdrew ₩30,000'},
 f:[['u1','r1','Withdraw ₩30,000'],{n:['r1','₩70,000 · v2']},['r1','wan','v2','push'],['wan','r2','v2','push'],{n:['r2','₩70,000 · v2']},['r1','u1','Done','ack']]},
{t:'네트워크 분할',te:'A network partition',se:'The link breaks. Both regions are up, but they can no longer reach each other.',s:'연결이 끊겼다. 두 지역 모두 살아 있지만 서로에게 말을 전할 수 없다.',show:SHOW,st:{wan:'dead'},e:act(['u1','r1'],['r1','wan']),m:['서울 | 버지니아','상대의 답이 오지 않음','서로 달라짐','전화선이 끊긴 두 지점'],
 x:'오후 2시, 두 지역을 잇는 연결이 끊어졌습니다. 서울과 버지니아의 서버는 모두 멀쩡히 켜져 있고 각자 사용자의 요청도 받지만, 서로에게 보내는 메시지는 닿지 않습니다. 이것을 네트워크 분할(partition)이라고 합니다. 이 상태에서 김 씨가 서울에서 50,000원을 더 출금하면, 서울은 20,000원(버전 3)이 되지만 버지니아는 여전히 70,000원입니다. 이제 버지니아에 누군가 잔액을 물으면 어떻게 답해야 할까요?',
 k:'분할은 고장과 구별하기 어렵습니다. 서울 입장에서는 버지니아가 꺼졌는지, 연결만 끊겼는지, 그저 느린지 알 길이 없습니다.',
 ps:{wan:'Link down',r1:'₩20,000 · v3',r2:'₩70,000 · v2'},
 f:[{n:['wan','Link down']},['u1','r1','Withdraw ₩50,000'],{n:['r1','₩20,000 · v3']},['r1','wan','v3','lost'],{n:['r2','Still ₩70,000 · v2']}]},
{t:'일관성을 고르면: 거절한다',te:'Choose consistency: refuse',se:'A CP system refuses what it cannot confirm, so no one ever sees an old balance.',s:'일관성(C)을 고르면, 확인할 수 없는 요청은 거절한다. 옛 잔액을 보여 주는 일은 없다.',show:SHOW,st:{wan:'dead'},e:act(['u2','r2'],['r1','wan']),m:['버지니아 복제본','오류 (503)','틀린 답은 없음','확인될 때까지 창구 닫기'],
 x:'CAP 정리는 분할(P)이 생겼을 때 일관성(C)과 가용성(A) 중 하나만 지킬 수 있다고 말합니다. 은행 잔액처럼 틀리면 안 되는 데이터라면 일관성을 고릅니다. 버지니아 복제본은 서울과 연락이 안 되니 자기 값이 최신인지 확신할 수 없고, 그래서 미국에서 온 잔액 조회와 출금을 거절하고 "잠시 후 다시 시도"라고 답합니다. 만약 70,000원이라고 답하고 출금까지 허락했다면, 김 씨는 이미 쓴 돈을 한 번 더 꺼낼 수 있었을 것입니다. 사용자는 불편하지만 장부가 틀어지지는 않습니다.',
 k:'분할이 없을 때는 일관성과 가용성을 둘 다 누릴 수 있습니다. CAP은 평소가 아니라, 연결이 끊긴 순간에 무엇을 포기할지 정하는 규칙입니다.',
 ps:{r2:'Requests rejected',u2:'Error 503',wan:'Link down'},
 f:[['u2','r2','Balance?'],{n:['r2','Can\'t confirm with Seoul']},['r2','u2','503 · try later','ack'],{n:['u2','Error 503']}]},
{t:'가용성을 고르면: 옛 값이라도 답한다',te:'Choose availability: answer anyway',se:'An AP system keeps answering from its own copy, even if that copy may be out of date.',s:'가용성(A)을 고르면, 옛 값일지라도 자기 복제본으로 계속 답한다.',show:SHOW,st:{wan:'dead'},e:act(['u1','r1'],['u2','r2'],['r1','wan']),m:['양쪽 복제본','정상 (약 5 ms)','옛 값일 수 있음','지점마다 따로 장사'],
 x:'좋아요 수는 사정이 다릅니다. 1,250개를 잠깐 1,203개로 보여 줘도 큰일이 나지 않고, 오히려 버튼이 안 눌리는 편이 더 나쁩니다. 그래서 가용성을 고른 시스템은 분할 중에도 지역마다 자기 복제본으로 읽기와 쓰기를 계속 받습니다. 서울에서는 좋아요 47개가 늘어 1,250개가 되었지만, 버지니아 사용자는 옛 값 1,203개를 보고, 그 사이 누른 좋아요 12개는 버지니아에만 쌓입니다. 두 복제본은 잠시 서로 다른 이야기를 하게 됩니다.',
 k:'가용성을 고르면 나중에 합치는 방법을 미리 정해 두어야 합니다. 좋아요처럼 더하기만 하는 값은 합치기 쉽지만, 잔액처럼 빼기와 조건이 붙는 값은 어렵습니다.',
 ps:{r1:'likes 1,250',r2:'likes 1,215 (stale)',wan:'Link down'},
 f:[['u1','r1','Like ×47'],{n:['r1','likes 1,250']},['u2','r2','Get likes'],['r2','u2','1,203 (stale)','ack'],['u2','r2','Like ×12'],{n:['r2','likes 1,215']}]},
{t:'연결이 돌아오면 결국 같아진다',te:'Eventual consistency',se:'When the link returns, the replicas swap the changes they missed and converge.',s:'연결이 돌아오면 복제본들이 놓친 변경을 주고받아 결국 같은 값이 된다.',show:SHOW,e:act(['r1','wan'],['wan','r2']),m:['서울 ↔ 버지니아','복구 후 약 1초','결국 같아짐','밀린 장부 맞추기'],
 x:'30분 뒤 연결이 복구되면, 두 복제본은 분할 동안 서로 놓친 변경을 주고받습니다. 서울은 "+47"을, 버지니아는 "+12"를 보내므로, 둘 다 처음 값 1,203에 두 변경을 더해 1,262개로 맞춰집니다. 이렇게 잠시 달라도 새 쓰기가 멈추면 결국 모든 복제본이 같아지는 성질을 최종적 일관성(eventual consistency)이라고 합니다. 만약 "마지막에 쓴 값이 이긴다"로 합쳤다면 1,250과 1,215 중 하나만 남아, 한쪽의 좋아요가 통째로 사라졌을 것입니다.',
 k:'값 대신 증가분을 기록해 두었다가 더하는 방식은 CRDT라는 자료 구조의 기본 아이디어입니다. 어떤 순서로 합쳐도 같은 결과가 나오도록 설계합니다.',
 ps:{r1:'likes 1,262',r2:'likes 1,262',wan:'Link restored'},
 f:[{n:['wan','Link restored']},['r1','wan','+47','push'],['wan','r2','+47','push'],['r2','wan','+12','push'],['wan','r1','+12','push'],{n:['r1','1,203 + 47 + 12']},{n:['r2','likes 1,262']}]},
{t:'정족수: N=3, W=2, R=2',te:'Quorums: N=3, W=2, R=2',se:'With three replicas, writing to 2 and reading from 2 always overlaps on at least one fresh copy.',s:'복제본 3곳 중 2곳에 쓰고 2곳에서 읽으면, 두 묶음은 반드시 한 곳 이상 겹친다.',show:['u1','r1','wan','r2','u2','r3'],e:act(['u1','r1'],['r1','r3'],['r1','wan'],['r2','r3'],['r2','u2']),m:['복제본 3곳','2곳의 답을 기다림','W + R > N','과반수 확인'],
 x:'복제본을 셋(N=3)으로 늘리고, 쓰기는 2곳(W=2)이 저장했다고 답하면 성공, 읽기는 2곳(R=2)에 물어 더 새 버전을 고르기로 정해 봅시다. 서울에서 쓴 버전 8은 서울과 도쿄에 저장되어 성공했고, 버지니아는 아직 버전 7입니다. 미국 사용자가 읽을 때 버지니아와 도쿄 두 곳에 물으면, 도쿄가 버전 8을 갖고 있으므로 최신 값을 돌려줍니다. W + R = 4가 N = 3보다 크기 때문에, 쓴 2곳과 읽는 2곳은 반드시 한 곳 이상 겹칩니다. 한 곳이 멈춰도 나머지 2곳으로 읽기와 쓰기를 이어 갈 수 있습니다.',
 k:'W와 R로 성격을 조절할 수 있습니다. W=3, R=1이면 읽기는 빠르지만 한 곳만 멈춰도 쓰기가 막히고, W=1, R=1이면 빠르지만 옛 값을 읽을 수 있습니다. Cassandra와 DynamoDB가 이런 설정을 제공합니다.',
 ps:{r1:'v8 · W=2 OK',r3:'v8',r2:'v7 → returns v8'},
 f:[['u1','r1','Write v8'],{p:[['r1','r3','v8','push'],['r1','wan','v8 (slow)']]},['r3','r1','Stored','ack'],{n:['r1','2 of 3 saved → OK']},['u2','r2','Read'],['r2','r3','Version?'],['r3','r2','v8','ack'],{n:['r2','Mine v7 · pick v8']},['r2','u2','v8 (latest)','ack']]}];
const MLAB=['지금 일하는 곳','응답','데이터 상태','비유'];
"""

TRANSACTIONS = r"""
const NODES={alice:{t:'mon',scr:'JISU',l:'지수의 앱',e:'Jisu · app',tile:'w'},bob:{t:'ph',l:'민호의 앱',e:'Minho · app',tile:'a'},engine:{t:'srv',chip:'DB',l:'DB 엔진',e:'DB engine',tile:'g'},acctA:{t:'vault',chip:'A',l:'계좌 A',e:'Account A',tile:'b'},acctB:{t:'vault',chip:'B',l:'계좌 B',e:'Account B',tile:'v'},log:{t:'wal',l:'로그',e:'Log (WAL)',tile:'m'}};
const LAND={alice:[0,.05],bob:[0,.95],engine:[.36,.5],log:[.68,.5],acctA:[1,.05],acctB:[1,.95]};
const PORT={alice:[0,0],bob:[1,0],engine:[.6,.46],log:[.02,.56],acctA:[.12,1],acctB:[.88,1]};
const ZONES=[];
const ALL=[['alice','engine'],['bob','engine'],['engine','acctA'],['engine','acctB'],['engine','log']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const ONE=['alice','engine','log','acctA','acctB'];
const SHOW=['alice','bob','engine','log','acctA','acctB'];
const STEPS=[
{t:'이체는 쓰기 두 번',te:'A transfer is two writes',se:'Moving ₩30,000 from A to B means subtracting from one row and adding to another.',s:'A에서 B로 30,000원을 보내려면 한 줄에서 빼고 다른 줄에 더해야 한다.',show:ONE,e:act(['alice','engine'],['engine','acctA'],['engine','acctB']),m:['DB 엔진','A 100,000 · B 50,000','—','송금 전표 한 장'],
 x:'지수가 자기 계좌 A에서 계좌 B로 30,000원을 보냅니다. 데이터베이스 입장에서는 A의 잔액에서 30,000원을 빼는 쓰기와 B의 잔액에 30,000원을 더하는 쓰기, 두 번의 작업입니다. 둘 중 하나만 반영되면 돈이 사라지거나 없던 돈이 생깁니다. 트랜잭션은 이런 작업들을 하나로 묶어 네 가지를 약속합니다. 모두 되거나 하나도 안 되고(원자성), 규칙을 깨지 않으며(일관성), 동시에 도는 다른 트랜잭션과 섞이지 않고(격리성), 확정된 결과는 전원이 나가도 남는다(지속성)는 것으로, 앞 글자를 따 ACID라고 부릅니다.',
 k:'두 계좌의 합은 이체 전에도 후에도 150,000원이어야 합니다. 이렇게 언제나 지켜져야 하는 규칙을 지키는 것이 트랜잭션의 목표입니다.',
 ps:{acctA:'₩100,000',acctB:'₩50,000',engine:'Sum must stay ₩150,000'},
 f:[{n:['acctA','₩100,000']},{n:['acctB','₩50,000']},['alice','engine','Send ₩30,000 A → B'],{n:['engine','A −30,000 and B +30,000']}]},
{t:'BEGIN부터 COMMIT까지',te:'From BEGIN to COMMIT',se:'Changes go to the log first. Once COMMIT is safely in the log, the transfer is final.',s:'바뀌는 내용을 로그에 먼저 적고, COMMIT이 로그에 안전하게 저장되면 이체가 확정된다.',show:ONE,e:act(['alice','engine'],['engine','log'],['engine','acctA'],['engine','acctB']),m:['DB 엔진 → 로그','A 70,000 · B 80,000','원자성 · 지속성','장부에 먼저 적고 금고 열기'],
 x:'앱은 BEGIN으로 트랜잭션을 시작하고, A에서 빼기와 B에 더하기를 차례로 보낸 뒤 COMMIT을 보냅니다. DB 엔진은 데이터를 고치기 전에 무엇을 바꿀지 먼저 로그(WAL, write-ahead log)에 적습니다. 트랜잭션 #7731의 COMMIT 기록이 로그에 담겨 디스크까지 저장된 순간, 이 이체는 확정됩니다. 실제 계좌 데이터 파일은 조금 뒤에 천천히 고쳐도 됩니다. 로그는 끝에 덧붙이기만 하므로 빠르고, 디스크에 한 번 저장하는 데 보통 1 ms 안팎이 걸립니다.',
 k:'"완료"라는 답은 데이터 파일이 아니라 로그에 COMMIT이 저장된 뒤에 나갑니다. 그래서 답을 받은 직후 전원이 나가도 이체는 사라지지 않습니다.',
 ps:{acctA:'₩70,000',acctB:'₩80,000',log:'#7731 committed'},
 f:[['alice','engine','BEGIN'],['engine','log','#7731: A −30,000','push'],['engine','acctA','A = 70,000'],['engine','log','#7731: B +30,000','push'],['engine','acctB','B = 80,000'],['alice','engine','COMMIT'],['engine','log','#7731 COMMIT','push'],{n:['log','Flushed to disk']},['engine','alice','Done','ack']]},
{t:'중간에 서버가 꺼지면',te:'A crash in the middle',se:'If the server dies after the debit but before COMMIT, recovery reads the log and undoes it.',s:'빼기만 하고 COMMIT 전에 서버가 꺼지면, 다시 켜질 때 로그를 보고 반쯤 한 이체를 되돌린다.',show:ONE,e:act(['alice','engine'],['engine','log'],['engine','acctA']),m:['로그 → 복구','A 70,000 · B 80,000','원자성','쓰다 만 전표 찢기'],
 x:'다음 이체 #7732가 진행 중입니다. A에서 30,000원을 빼 40,000원이 된 직후, B에 더하기 전에 서버 전원이 나갔습니다. 다시 켜진 DB 엔진은 먼저 로그를 훑어봅니다. #7731은 COMMIT이 있으니 그대로 두고, #7732는 COMMIT이 없으니 끝나지 않은 트랜잭션으로 보고 A의 빼기를 되돌립니다(ROLLBACK). A는 다시 70,000원이 되고, 지수의 앱은 이체 실패를 받아 다시 시도하면 됩니다.',
 k:'로그에는 바꾸기 전 값과 바꾼 뒤 값이 함께 적혀 있습니다. 그래서 확정된 것은 다시 적용하고(redo), 확정되지 않은 것은 되돌릴(undo) 수 있습니다.',
 ps:{engine:'Recovered',log:'#7732 rolled back',acctA:'₩70,000 (undone)'},
 f:[['alice','engine','BEGIN #7732'],['engine','log','#7732: A −30,000','push'],['engine','acctA','A = 40,000'],{n:['engine','Power cut · Crashed']},{w:600},{n:['engine','Restart · read log']},['log','engine','#7732: no COMMIT','ack'],['engine','acctA','Undo → 70,000','push'],['engine','alice','Transfer failed','ack']]},
{t:'동시에 고치면 하나가 사라진다',te:'Lost update',se:'Two sessions both read ₩70,000 and both write back. One withdrawal silently vanishes.',s:'두 사람이 동시에 70,000원을 읽고 각자 계산해 쓰면, 한 사람의 출금이 조용히 사라진다.',show:SHOW,e:act(['alice','engine'],['bob','engine'],['engine','acctA']),m:['DB 엔진','A 60,000 (틀림)','격리성이 깨짐','한 장부를 둘이 고치기'],
 x:'이번에는 공동 계좌 A에서 두 사람이 동시에 돈을 뺍니다. 지수는 20,000원, 민호는 10,000원을 출금합니다. 두 앱이 거의 같은 순간에 잔액을 읽어 둘 다 70,000원을 봤고, 지수는 50,000원을, 민호는 60,000원을 계산해 써 넣었습니다. 나중에 쓴 민호의 값이 지수의 값을 덮어써 잔액은 60,000원이 됩니다. 30,000원이 나갔으니 40,000원이어야 하는데, 지수의 20,000원 출금이 장부에서 사라졌습니다. 이것을 갱신 손실(lost update)이라고 합니다.',
 k:'원인은 "읽고, 앱에서 계산하고, 쓰는" 세 동작 사이의 틈입니다. UPDATE … SET balance = balance − 20000처럼 DB 안에서 한 번에 계산하면 이 틈이 사라집니다.',
 ps:{acctA:'₩60,000 · ₩20,000 lost',alice:'Wrote 50,000',bob:'Wrote 60,000'},
 f:[{p:[['alice','engine','Read A'],['bob','engine','Read A']]},['engine','acctA','Read'],{p:[['engine','alice','₩70,000','ack'],['engine','bob','₩70,000','ack']]},['alice','engine','Write 50,000'],['engine','acctA','A = 50,000'],['bob','engine','Write 60,000'],['engine','acctA','A = 60,000'],{n:['acctA','₩20,000 lost']}]},
{t:'격리 수준과 스냅숏',te:'Isolation levels and snapshots',se:'The isolation level decides how much of other transactions\' unfinished work you can see.',s:'격리 수준은 다른 트랜잭션이 아직 확정하지 않은 작업을 어디까지 보여 줄지 정한다.',show:SHOW,e:act(['alice','engine'],['bob','engine'],['engine','acctA']),m:['DB 엔진','A 70,000 그대로','격리성','찍어 둔 사진 보기'],
 x:'가장 느슨한 READ UNCOMMITTED에서는 확정 전 값까지 보여서, 지수가 출금하다가 취소한 50,000원을 민호가 읽는 더티 리드(dirty read)가 생길 수 있습니다. 대부분의 DB 기본값인 READ COMMITTED는 확정된 값만 보여 주고, REPEATABLE READ는 트랜잭션 내내 처음 본 그대로를, SERIALIZABLE은 한 줄로 차례차례 실행한 것과 같은 결과를 보장합니다. PostgreSQL과 MySQL은 이를 MVCC로 구현합니다. 값을 고칠 때 옛 버전(v1 70,000원)을 지우지 않고 새 버전(v2 50,000원)을 하나 더 만들어, 읽는 쪽은 확정된 버전을 기다림 없이 읽습니다. 지수가 ROLLBACK하면 v2만 버리면 됩니다.',
 k:'격리 수준이 높을수록 이상한 현상은 줄지만, 충돌로 재시도해야 하는 트랜잭션이 늘어 처리량이 떨어집니다. 그래서 기본값은 대개 중간 수준에 맞춰져 있습니다.',
 ps:{acctA:'₩70,000 (v2 discarded)',bob:'Saw committed ₩70,000',engine:'READ COMMITTED'},
 f:[['alice','engine','BEGIN · A −20,000'],['engine','acctA','New version v2'],{n:['acctA','v1 70,000 | v2 50,000']},['bob','engine','Read A'],{n:['engine','v2 not committed yet']},['engine','bob','₩70,000 (v1)','ack'],['alice','engine','ROLLBACK'],{n:['acctA','v2 discarded']}]},
{t:'잠금으로 차례를 정한다',te:'Row locks make them take turns',se:'SELECT … FOR UPDATE locks the row, so the second writer waits until the first commits.',s:'SELECT … FOR UPDATE로 줄을 잠그면, 두 번째 사람은 첫 번째가 COMMIT할 때까지 기다린다.',show:SHOW,e:act(['alice','engine'],['bob','engine'],['engine','acctA']),m:['계좌 A의 잠금','A 40,000 (맞음)','격리성','열쇠가 하나뿐인 방'],
 x:'갱신 손실을 막으려면 고치기 전에 줄을 잠급니다. 지수의 트랜잭션이 SELECT … FOR UPDATE로 계좌 A를 읽으면 그 줄에 쓰기 잠금이 걸립니다. 민호도 같은 줄을 잠그려 하지만, 지수가 COMMIT할 때까지 약 15 ms를 기다립니다. 지수가 70,000원에서 20,000원을 빼 50,000원으로 확정하고 잠금을 풀면, 민호는 그제야 50,000원을 읽고 10,000원을 빼 40,000원을 씁니다. 공연 좌석 7A를 두 사람이 동시에 예매하는 이중 예약(double booking)도 같은 잠금이나 "좌석마다 예약은 하나" 같은 고유 제약으로 막습니다.',
 k:'잠금은 같은 줄을 고치려는 쓰기끼리만 줄 세웁니다. MVCC 덕분에 잔액을 그냥 조회하는 읽기는 잠금을 기다리지 않고 확정된 버전을 읽습니다.',
 ps:{acctA:'₩40,000 (correct)',alice:'Committed first',bob:'Waited 15 ms'},
 f:[['alice','engine','SELECT … FOR UPDATE'],['engine','acctA','Lock row A','push'],{n:['acctA','Locked: Jisu']},['bob','engine','SELECT … FOR UPDATE'],{n:['bob','Waiting for lock…']},['alice','engine','A = 50,000 · COMMIT'],{n:['acctA','Unlocked']},['engine','bob','₩50,000','ack'],['bob','engine','A = 40,000 · COMMIT'],{n:['acctA','₩40,000 ✓']}]},
{t:'서로를 기다리는 교착 상태',te:'Deadlock',se:'Two transfers lock rows in opposite order and wait on each other, so the database aborts one.',s:'두 이체가 서로 반대 순서로 잠그면 영원히 기다리게 되고, DB가 한쪽을 취소한다.',show:SHOW,e:act(['alice','engine'],['bob','engine'],['engine','acctA'],['engine','acctB']),m:['DB 엔진','한쪽은 재시도','교착 감지','좁은 골목에서 마주친 두 차'],
 x:'지수는 A에서 B로 10,000원을, 민호는 B에서 A로 5,000원을 동시에 이체합니다. 지수는 A를 먼저 잠그고 B를 기다리고, 민호는 B를 먼저 잠그고 A를 기다립니다. 둘 다 상대가 잠금을 풀어야 움직일 수 있으니 영원히 멈춰 있게 되는데, 이것이 교착 상태(deadlock)입니다. DB 엔진은 누가 누구를 기다리는지 주기적으로(흔히 1초 안팎) 살펴 순환을 찾고, 한쪽 트랜잭션을 강제로 취소해 잠금을 풉니다. 취소된 민호의 앱은 오류를 받고 잠깐 기다렸다가 처음부터 다시 시도하면 됩니다.',
 k:'교착을 줄이는 가장 쉬운 방법은 잠그는 순서를 정해 두는 것입니다. "계좌 번호가 작은 쪽부터 잠근다"고 정하면 두 이체 모두 A부터 잠그려 하므로 순환이 생기지 않습니다.',
 ps:{engine:'Deadlock → abort Minho',acctA:'Locked: Jisu',acctB:'Locked: Jisu (next)',bob:'Aborted · retrying'},
 f:[{p:[['alice','engine','A → B ₩10,000'],['bob','engine','B → A ₩5,000']]},{p:[['engine','acctA','Lock A (Jisu)','push'],['engine','acctB','Lock B (Minho)','push']]},{n:['alice','Waiting for B…']},{n:['bob','Waiting for A…']},{n:['engine','Cycle found: deadlock']},['engine','bob','Aborted · retry','ack'],{n:['acctB','Unlocked']},['engine','acctB','Lock B (Jisu)','push'],['engine','alice','Done','ack']]}];
const MLAB=['지금 일하는 곳','계좌 A · B','지켜 주는 것','비유'];
"""

CONSENSUS = r"""
const NODES={client:{t:'mon',scr:'SET x',l:'클라이언트',e:'Client',tile:'w'},n1:{t:'rnode',chip:'N1',l:'노드 1',e:'Node 1',tile:'b'},n2:{t:'rnode',chip:'N2',l:'노드 2',e:'Node 2',tile:'b'},n3:{t:'rnode',chip:'N3',l:'노드 3',e:'Node 3',tile:'b'},n4:{t:'rnode',chip:'N4',log:3,l:'노드 4',e:'Node 4',tile:'b'},n5:{t:'rnode',chip:'N5',log:3,l:'노드 5',e:'Node 5',tile:'b'}};
const SCALE=.9;
const LAND={client:[0,.5],n1:[.3,.02],n2:[.3,.98],n3:[.7,.02],n4:[1,.5],n5:[.7,.98]};
const PORT={client:[.5,0],n1:[0,.3],n2:[1,.3],n3:[1,.72],n4:[.5,1],n5:[0,.72]};
const ZONES=[];
const ALL=[['client','n1'],['client','n2'],['n1','n2'],['n1','n3'],['n1','n4'],['n1','n5'],['n2','n3'],['n2','n4'],['n2','n5']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const SHOW=['client','n1','n2','n3','n4','n5'];
const FROM1=[['n1','n2'],['n1','n3'],['n1','n4'],['n1','n5']],FROM2=[['n2','n3'],['n2','n4'],['n2','n5']];
const STEPS=[
{t:'왜 리더가 하나여야 할까',te:'Why one leader',se:'Five servers keep the same log. One leader decides the order and the others follow it.',s:'서버 5대가 같은 로그를 나눠 갖는다. 리더 한 대가 순서를 정하고 나머지는 따른다.',show:SHOW,e:act(['client','n1'],...FROM1),m:['노드 1 (리더)','Term 1','—','회의의 의장 한 명'],
 x:'설정값 저장소나 분산 잠금처럼 절대 어긋나면 안 되는 데이터는 서버 5대에 똑같이 복제해 둡니다. 그런데 두 클라이언트가 동시에 x = 5와 x = 9를 서로 다른 서버에 쓰면, 서버마다 적용 순서가 달라져 결과가 갈라질 수 있습니다. 그래서 Raft 같은 합의 알고리즘은 리더 한 대만 쓰기를 받고, 리더가 정한 순서대로 모든 서버가 같은 로그를 쌓게 합니다. 나머지 서버는 팔로워로서 리더의 로그를 받아 적습니다. etcd, Consul, Kafka의 KRaft가 이 방식을 씁니다.',
 k:'합의(consensus)란 여러 서버가 "로그 몇 번 칸에 무엇이 적혔는지"에 대해 하나의 답에 동의하는 것입니다. 한 번 확정된 칸은 절대 바뀌지 않습니다.',
 ps:{n1:'Term 1 · Leader',n2:'Follower',n3:'Follower'},
 f:[{n:['n1','Leader']},['client','n1','SET x = 5'],{n:['n1','Log #1: x = 5']},{p:[['n1','n2','#1'],['n1','n3','#1'],['n1','n4','#1'],['n1','n5','#1']]}]},
{t:'과반수가 답이다',te:'Majority rules',se:'With 5 nodes, any 3 form a majority, and any two majorities share at least one node.',s:'5대 중 3대면 과반수다. 어떤 과반수 두 묶음도 반드시 한 대 이상 겹친다.',show:SHOW,e:act(['n1','n2'],['n1','n3'],['n2','n3']),m:['5개 노드','Term 1','5대 중 3대','과반수 찬성 의결'],
 x:'Raft는 무엇이든 과반수가 동의하면 확정합니다. 서버 5대라면 3대, 3대라면 2대가 과반수입니다. 핵심은 어떤 과반수 두 묶음을 골라도 반드시 한 대 이상 겹친다는 점입니다. 노드 {1, 2, 3}과 {3, 4, 5}는 노드 3을 함께 갖고 있어서, 서로 모르는 두 결정이 동시에 확정될 수 없습니다. 그래서 5대는 2대가 고장 나도, 3대는 1대가 고장 나도 계속 일할 수 있고, 4대는 1대까지만 견디므로 보통 3대나 5대처럼 홀수로 둡니다.',
 k:'서버를 늘린다고 빨라지지는 않습니다. 확인을 기다릴 곳이 늘어 쓰기는 오히려 조금 느려지므로, 대부분 5대를 넘기지 않습니다.',
 ps:{n1:'Group {1, 2, 3}',n3:'In both groups',n5:'Group {3, 4, 5}'},
 f:[{n:['n1','Majority = 3 of 5']},{n:['n3','Shared by any two majorities']},{n:['n4','Can fail']},{n:['n5','Can fail']},{n:['n1','Still 3 left → works']}]},
{t:'하트비트: 리더가 살아 있다는 신호',te:'Heartbeats',se:'The leader sends a heartbeat every 50 ms. Each follower restarts a random 150–300 ms timer.',s:'리더는 50 ms마다 하트비트를 보내고, 팔로워는 받을 때마다 150~300 ms짜리 타이머를 새로 센다.',show:SHOW,e:act(...FROM1),m:['노드 1 → 모두','50 ms마다','—','반장의 출석 확인'],
 x:'리더는 할 일이 없어도 약 50 ms마다 모든 팔로워에게 하트비트를 보내 "나 아직 여기 있다"고 알립니다. 팔로워마다 선거 타이머가 있어서, 하트비트를 받을 때마다 타이머를 처음부터 다시 셉니다. 타이머 길이는 150~300 ms 사이에서 노드마다 무작위로 정하는데, 예를 들어 노드 2는 170 ms, 노드 4는 260 ms입니다. 하트비트가 꾸준히 오는 한 타이머는 끝까지 가지 못하고, 아무도 선거를 시작하지 않습니다.',
 k:'타이머를 무작위로 정하는 이유는 리더가 사라졌을 때 모든 노드가 같은 순간에 동시에 출마하는 것을 막기 위해서입니다. 대개 한 노드가 먼저 깨어나 표를 모읍니다.',
 ps:{n1:'Term 1 · Leader',n2:'Timer 170 ms',n4:'Timer 260 ms'},
 f:[{p:[['n1','n2','♥','beat'],['n1','n3','♥','beat'],['n1','n4','♥','beat'],['n1','n5','♥','beat']]},{n:['n2','Timer reset']},{n:['n4','Timer reset']},{p:[['n1','n2','♥','beat'],['n1','n3','♥','beat'],['n1','n4','♥','beat'],['n1','n5','♥','beat']]}]},
{t:'과반수가 받으면 확정',te:'Committed on a majority',se:'The leader appends the write, sends it out, and commits once 3 of 5 have it in their logs.',s:'리더는 쓰기를 로그에 적어 보내고, 5대 중 3대가 받아 적으면 확정한다.',show:SHOW,e:act(['client','n1'],...FROM1),m:['노드 1 → 노드 2, 3','Term 1','3/5 → 확정','결재 도장 세 개'],
 x:'클라이언트가 x = 7을 보내면 리더는 자기 로그 7번 칸에 적고, 팔로워들에게 같은 칸을 보내 적게 합니다(AppendEntries). 노드 2와 3이 "적었다"고 답하면, 리더 자신까지 3대가 7번 칸을 가진 셈이니 과반수입니다. 리더는 이때 7번을 확정(commit)하고 실제 값에 반영한 뒤 클라이언트에게 성공을 알립니다. 노드 4와 5가 느려도 기다리지 않으며, 그 둘은 다음 하트비트 때 확정 소식과 함께 따라잡습니다. 같은 데이터센터라면 이 왕복에 보통 수 ms가 걸립니다.',
 k:'확정된 칸은 과반수의 디스크에 있으므로, 어떤 2대가 동시에 고장 나도 사라지지 않습니다. 이것이 "과반수에 적히면 확정"인 이유입니다.',
 ps:{n1:'#7 committed',n2:'#7 stored',n3:'#7 stored',n5:'#7 pending'},
 f:[['client','n1','SET x = 7'],{n:['n1','Log #7: x = 7']},{p:[['n1','n2','#7','push'],['n1','n3','#7','push'],['n1','n4','#7'],['n1','n5','#7']]},{p:[['n2','n1','OK','ack'],['n3','n1','OK','ack']]},{n:['n1','3 of 5 → commit #7']},['n1','client','x = 7 saved','ack']]},
{t:'리더가 쓰러지면',te:'The leader crashes',se:'Heartbeats stop. Node 2\'s timer runs out first, so it becomes a candidate for term 2.',s:'하트비트가 끊긴다. 타이머가 가장 먼저 끝난 노드 2가 임기 2의 후보로 나선다.',show:SHOW,st:{n1:'dead'},e:act(...FROM2),m:['노드 2 (후보)','Term 2','투표 시작','반장 대리 출마'],
 x:'리더인 노드 1의 전원이 갑자기 나갔습니다. 하트비트가 끊기자 팔로워들의 타이머가 끝을 향해 흘러가고, 가장 짧은 170 ms짜리 타이머를 가진 노드 2가 먼저 깨어납니다. 노드 2는 임기(term) 번호를 1에서 2로 올리고 후보(candidate)가 되어 자기 자신에게 한 표를 줍니다. 그리고 나머지 노드에게 "임기 2의 리더로 뽑아 달라"는 투표 요청(RequestVote)을 보냅니다. 요청에는 자기 로그의 마지막 칸 번호 7도 함께 적어 보냅니다.',
 k:'임기는 커지기만 하는 숫자로, 선거가 열릴 때마다 올라갑니다. 자기보다 큰 임기 번호를 본 노드는 자기가 뒤처졌다는 것을 알고 곧바로 따릅니다.',
 ps:{n1:'Crashed',n2:'Term 2 · Candidate',n3:'Term 1 · Follower'},
 f:[{n:['n1','Crashed']},{w:500},{n:['n2','170 ms: no heartbeat']},{n:['n2','Term 2 · vote for self']},{p:[['n2','n3','Vote? · T2','push'],['n2','n4','Vote? · T2','push'],['n2','n5','Vote? · T2','push']]}]},
{t:'과반수 표를 받으면 리더',te:'Winning the election',se:'Each node casts one vote per term. With 3 votes, node 2 becomes leader and starts heartbeats.',s:'노드마다 임기당 한 표씩만 준다. 3표를 모은 노드 2가 리더가 되어 하트비트를 보낸다.',show:SHOW,st:{n1:'dead'},e:act(['client','n2'],...FROM2),m:['노드 2 (리더)','Term 2','3/5 득표','과반수 득표로 당선'],
 x:'각 노드는 한 임기에 딱 한 표만 줄 수 있고, 로그가 자기보다 뒤처지지 않은 후보에게만 줍니다. 노드 3과 4는 노드 2의 로그가 7번까지 있어 자기와 같거나 앞서므로 찬성합니다. 노드 2는 자기 표까지 3표, 즉 5대 중 과반수를 얻어 임기 2의 리더가 됩니다. 곧바로 하트비트를 보내 모두에게 새 리더를 알리고, 클라이언트의 쓰기도 이제 노드 2로 갑니다. 리더가 쓰러진 뒤 새 리더가 서기까지 보통 1초도 걸리지 않습니다.',
 k:'확정된 칸을 갖지 못한 노드는 과반수 표를 얻을 수 없습니다. 확정된 칸을 가진 과반수가 로그가 뒤처진 후보를 거절하기 때문입니다. 그래서 새 리더는 언제나 확정된 데이터를 모두 갖고 있습니다.',
 ps:{n2:'Term 2 · Leader',n3:'Voted for N2',n4:'Voted for N2',n1:'Crashed'},
 f:[{p:[['n3','n2','Yes','ack'],['n4','n2','Yes','ack']]},{n:['n2','3 of 5 votes → Leader']},{p:[['n2','n3','♥','beat'],['n2','n4','♥','beat'],['n2','n5','♥','beat']]},['client','n2','SET y = 1'],['n2','client','OK','ack']]},
{t:'리더 둘을 막는 과반수',te:'Majority prevents split brain',se:'An old leader cut off with one node can never gather 3 acks, so its writes never commit.',s:'옛 리더가 노드 하나와 고립되면 3표를 모을 수 없어, 그쪽의 쓰기는 끝내 확정되지 않는다.',show:SHOW,e:act(['client','n1'],['n1','n5'],['n1','n2'],['n2','n3'],['n2','n4']),m:['노드 1 | 노드 2','Term 1 vs Term 2','2/5 → 확정 불가','소수파 결의는 무효'],
 x:'노드 1이 사실 죽은 게 아니라, 네트워크가 갈라져 노드 5와 함께 고립되었던 것이라면 어떨까요? 노드 1은 아직 자기가 임기 1의 리더라고 믿고 클라이언트의 쓰기 x = 9를 받습니다. 하지만 닿는 노드가 노드 5뿐이라 2대밖에 모으지 못해 절대 확정하지 못하고, 클라이언트에게 성공이라고 답하지도 않습니다. 반대쪽 노드 2, 3, 4는 과반수라 정상적으로 일합니다. 네트워크가 복구되면 노드 1은 더 큰 임기 2를 보고 즉시 팔로워로 물러나, 확정되지 않은 x = 9를 지우고 노드 2의 로그를 따릅니다.',
 k:'과반수는 한 번에 한 묶음만 만들 수 있습니다. 그래서 네트워크가 어떻게 갈라져도 쓰기를 확정할 수 있는 리더는 많아야 하나이고, 이것이 split brain을 막는 원리입니다.',
 ps:{n1:'Term 1 · write blocked',n5:'Cut off with N1',n2:'Term 2 · Leader'},
 f:[['client','n1','SET x = 9'],['n1','n5','#8: x = 9'],['n5','n1','OK','ack'],['n1','n2','#8','lost'],{n:['n1','2 of 5 → cannot commit']},{n:['n2','Term 2 · majority side']},{n:['n1','Sees Term 2 → steps down']}]}];
const MLAB=['지금 일하는 곳','임기 (Term)','과반수','비유'];
"""

out.update({
    "uniqueids": lesson(TPL, title="고유 ID 만들기", h1="서버가 많아도 겹치지 않는 번호",
                        lead="주문 번호 하나도 서버가 많아지면 만들기 어려워집니다. 자동 증가, UUID, 티켓 서버, 스노플레이크, 시계 문제까지 7단계로 따라가 보세요.",
                        aria="고유 ID 생성 구성도", note="ID 값과 시각은 설명을 위한 예시입니다.",
                        rtitle="Unique IDs at Scale", data=ICONS + UNIQUEIDS),
    "cap": lesson(TPL, title="CAP과 일관성", h1="연결이 끊기면 무엇을 지킬까",
                  lead="서울과 버지니아의 복제본 사이 연결이 끊기면, 틀린 답을 줄지 답을 거절할지 골라야 합니다. 분할, 일관성과 가용성, 최종적 일관성, 정족수를 7단계로 따라가 보세요.",
                  aria="CAP과 일관성 구성도", note="지연 시간은 대략값이고, 잔액과 좋아요 수는 예시입니다.",
                  rtitle="CAP & Consistency", data=ICONS + CAP),
    "transactions": lesson(TPL, title="트랜잭션과 격리 수준", h1="돈이 사라지지 않는 이체",
                           lead="계좌 이체는 빼기와 더하기, 두 번의 쓰기입니다. COMMIT과 ROLLBACK, 장애 복구, 갱신 손실, 격리 수준, 잠금, 교착 상태를 7단계로 따라가 보세요.",
                           aria="트랜잭션 구성도", note="금액과 트랜잭션 번호는 예시이고, 시간은 일반적인 대략값입니다.",
                           rtitle="Transactions & Isolation", data=ICONS + TRANSACTIONS),
    "consensus": lesson(TPL, title="합의와 리더 선출", h1="서버 다섯 대가 한 목소리를 내는 법",
                        lead="여러 서버가 같은 순서로 같은 기록을 남기려면 리더와 과반수가 필요합니다. Raft의 임기, 하트비트, 로그 복제, 재선출, split brain 방지를 7단계로 따라가 보세요.",
                        aria="합의 알고리즘 구성도", note="타이머와 시간은 Raft의 일반적인 설정 예시입니다.",
                        rtitle="Consensus & Leader Election", data=ICONS + CONSENSUS),
})
