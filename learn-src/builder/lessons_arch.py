# Architecture lessons: APIs (REST/RPC/GraphQL), Pub/Sub, microservices, observability.
# ICONS defines custom isometric drawings (DEV_EXTRA) shared by the four lessons.

ICONS = r"""
const DEV_EXTRA=(n,s)=>{let g='',top;const f1=v=>v.toFixed(1),T=(u,v)=>`translate(${f1(u-v)} ${f1((u+v)*ISO)})`,
 PAL=p=>[`url(#t-${p})`,`var(--${p}3)`,`var(--${p}4)`],PAPER=['var(--w1)','var(--w2)','var(--w3)'],LIGHT=['#f4f6f8','#d6dce1','#b9c2c9'];
 if(n.t==='gql'){const U=s*.33,Z=s*.16,R=U*.72,pk='#e535ab';
  const V6=[0,1,2,3,4,5].map(i=>{const a=(i*60-90)*Math.PI/180;return [R*Math.cos(a),R*Math.sin(a)]}),pt=i=>f1(V6[i][0])+' '+f1(V6[i][1]);
  const tp=`<path d="M${[0,1,2,3,4,5].map(pt).join('L')}Z" fill="none" stroke="${pk}" stroke-width="2.2" stroke-linejoin="round"/>`+
   `<path d="M${[0,2,4].map(pt).join('L')}Z" fill="none" stroke="${pk}" stroke-width="2.2" stroke-linejoin="round"/>`+
   V6.map(p=>`<circle cx="${f1(p[0])}" cy="${f1(p[1])}" r="${f1(s*.042)}" fill="${pk}"/>`).join('');
  g=csh(U,U)+box(U,U,Z,0,['var(--w1)','#f7cde6','#e9a6cf'],{top:tp,rf:LED(U*.45,Z*.5,s*.022,'#2ee58a')+LED(U*.85,Z*.5,s*.022,'#2ee58a'),
   lf:`<rect x="${f1(U*.25)}" y="${f1(Z*.38)}" width="${f1(U*.9)}" height="${f1(Z*.24)}" rx="1.5" fill="#2a3138" opacity=".75"/>`});top=-2*U*ISO-Z}
 else if(n.t==='topic'){const U=s*.44,V=s*.15,Z=s*.1,gap=s*.03,cols=['#c0b1f3','#86afe8','#8fdbb5'],N=6,cw=2*U/N;
  g=csh(U,V);for(let j=0;j<3;j++){const z0=j*(Z+gap),full=[3,5,4][j];let lf='',tp='';
   for(let i=0;i<N;i++)lf+=`<rect class="olt" x="${f1(i*cw+cw*.12)}" y="${f1(Z*.18)}" width="${f1(cw*.76)}" height="${f1(Z*.64)}" rx="1" fill="${i<full?cols[j]:'var(--w1)'}"/>`;
   if(j===2){let d='';for(let i=1;i<N;i++)d+=`M${f1(-U+i*cw)} ${f1(-V)}V${f1(V)}`;tp=`<path class="olt" d="${d}" fill="none"/>`}
   g+=box(U,V,Z,z0,PAPER,{lf,top:tp})}
  const zt=3*Z+2*gap,mz=s*.26,by=-zt-mz-s*.03;
  g+=box(s*.035,s*.035,mz,zt,LIGHT)+`<circle class="ol" cx="0" cy="${f1(by)}" r="${f1(s*.058)}" fill="#ffc233"/>`+wv(0,by,s,3);top=by-s*.3}
 else if(n.t==='mono'){const U=s*.36,V=s*.28,Z=s*.62,W=2*U,bands=['#c0b1f3','#86afe8','#8fdbb5'];let lf='',rf='';
  bands.forEach((c,i)=>{const y=Z*(.07+i*.3);lf+=`<rect class="olt" x="${f1(W*.07)}" y="${f1(y)}" width="${f1(W*.86)}" height="${f1(Z*.25)}" rx="2" fill="${c}"/>`+
   [.14,.3,.46,.62].map(x=>`<rect x="${f1(W*x)}" y="${f1(y+Z*.085)}" width="${f1(W*.11)}" height="${f1(Z*.08)}" rx="1" fill="#fff" opacity=".75"/>`).join('')});
  for(let i=0;i<6;i++)rf+=`<rect x="${f1(V*.2)}" y="${f1(Z*(.08+i*.13))}" width="${f1(V*1.1)}" height="${f1(Z*.065)}" rx="1" fill="#2a3138"/>`;
  rf+=LED(V*1.66,Z*.11,s*.02,'#2ee58a')+LED(V*1.66,Z*.24,s*.02,'#f5a300');
  g=csh(U,V)+box(U,V,Z,0,METAL,{lf,rf,top:`<text class="chip" x="0" y="0" style="fill:#2a3138">${n.chip||'APP'}</text>`});top=-(U+V)*ISO-Z}
 else if(n.t==='gw'){const B=s*.05,a=s*.27,pu=s*.07,pv=s*.13,H=s*.42,LZ=s*.12,LU=a+pu+s*.02,LV=pv+s*.01;
  const chev=y=>`<path d="M${f1(-s*.1)} ${f1(y)}L0 ${f1(y+s*.07)}L${f1(s*.1)} ${f1(y)}" fill="none" stroke="#2ee58a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>`;
  const pil=k=>`<g transform="${T(k*a,0)}">${box(pu,pv,H,B,LIGHT,{lf:`<rect x="${f1(pu*.5)}" y="${f1(H*.1)}" width="${f1(pu)}" height="${f1(H*.8)}" rx="1" fill="#c3ccd3"/>`})}</g>`;
  let lf='';for(let i=0;i<5;i++)lf+=LED(2*LU*(.14+i*.18),LZ*.5,s*.02,i===2?'#f5a300':'#2ee58a');
  g=csh(s*.42,s*.2)+box(s*.42,s*.19,B,0,DARK,{top:chev(-s*.12)+chev(s*.0)})+pil(-1)+pil(1)+box(LU,LV,LZ,B+H,['url(#t-g)','var(--g3)','var(--g4)'],{lf});
  top=-(LU+LV)*ISO-B-H-LZ}
 else if(n.t==='reg'){const U=s*.3,V=s*.2,Z=s*.42,W=2*U;
  let lf=`<rect x="${f1(W*.08)}" y="${f1(Z*.07)}" width="${f1(W*.84)}" height="${f1(Z*.16)}" rx="2" fill="#2a3138"/>`+
   `<rect x="${f1(W*.16)}" y="${f1(Z*.13)}" width="${f1(W*.4)}" height="${f1(Z*.05)}" rx="1" fill="#ffc233"/>`;
  ['#2ee58a','#2ee58a','#e5484d'].forEach((c,i)=>{const y=Z*(.31+i*.22);lf+=`<rect class="olt" x="${f1(W*.08)}" y="${f1(y)}" width="${f1(W*.84)}" height="${f1(Z*.16)}" rx="2" fill="var(--w1)"/>`+
   LED(W*.19,y+Z*.08,s*.024,c)+`<rect x="${f1(W*.31)}" y="${f1(y+Z*.055)}" width="${f1(W*(.5-i*.08))}" height="${f1(Z*.05)}" rx="1" fill="#8b97a0"/>`});
  const tabs=[-.55,-.05,.45].map((k,i)=>{const c=['#c0b1f3','#86afe8','#ffc976'][i];return `<g transform="${T(U*k,-V*.35)}">${box(s*.07,s*.012,s*.1,Z,[c,c,'var(--w4)'])}</g>`}).join('');
  g=csh(U,V)+box(U,V,Z,0,PAL('a'),{lf})+tabs;top=-(U+V)*ISO-Z-s*.1}
 else if(n.t==='dash'){const U=s*.6,V=s*.04,Z=s*.56,z0=s*.26,W=2*U;
  const pts=[[.08,.44],[.15,.38],[.22,.41],[.29,.33],[.36,.36],[.43,.3],[.5,.22]].map(([x,y])=>f1(W*x)+' '+f1(Z*y));
  let sc=`<rect x="${f1(W*.035)}" y="${f1(Z*.05)}" width="${f1(W*.93)}" height="${f1(Z*.86)}" rx="2" fill="url(#mscr)"/>`+
   `<rect x="${f1(W*.065)}" y="${f1(Z*.11)}" width="${f1(W*.5)}" height="${f1(Z*.4)}" rx="1.5" fill="#1f2d38"/>`+
   `<path d="M${pts.slice(0,6).join('L')}" fill="none" stroke="#2ee58a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>`+
   `<path d="M${pts.slice(5).join('L')}" fill="none" stroke="#ff6b6f" stroke-width="2.2" stroke-linecap="round"/>`+
   `<path d="M${f1(W*.08)} ${f1(Z*.27)}H${f1(W*.54)}" stroke="#ffc233" stroke-width="1" stroke-dasharray="3 3"/>`+
   `<rect x="${f1(W*.6)}" y="${f1(Z*.11)}" width="${f1(W*.34)}" height="${f1(Z*.4)}" rx="1.5" fill="#1f2d38"/>`;
  [.3,.2,.34,.16].forEach((h,i)=>{sc+=`<rect x="${f1(W*(.64+i*.075))}" y="${f1(Z*(.47-h))}" width="${f1(W*.05)}" height="${f1(Z*h)}" rx="1" fill="#9fc4f5"/>`});
  ['#2ee58a','#ffc233','#ff6b6f'].forEach((c,i)=>{const x=W*(.065+i*.297);sc+=`<rect x="${f1(x)}" y="${f1(Z*.58)}" width="${f1(W*.27)}" height="${f1(Z*.26)}" rx="1.5" fill="#1f2d38"/><rect x="${f1(x+W*.03)}" y="${f1(Z*.64)}" width="${f1(W*(.12+i*.03))}" height="${f1(Z*.07)}" rx="1" fill="${c}"/><rect x="${f1(x+W*.03)}" y="${f1(Z*.75)}" width="${f1(W*.18)}" height="${f1(Z*.04)}" rx="1" fill="#55636e"/>`});
  sc+=`<path d="M${f1(W*.62)} ${f1(Z*.05)}L${f1(W*.8)} ${f1(Z*.05)}L${f1(W*.48)} ${f1(Z*.91)}L${f1(W*.3)} ${f1(Z*.91)}Z" class="glare"/>`;
  g=csh(s*.3,s*.2)+box(s*.24,s*.17,s*.035,0,DARK)+box(s*.045,s*.035,z0-s*.035,s*.035,DARK)+box(U,V,Z,z0,['#2b3137','#1e2328','#15181b'],{lf:sc});top=-(U+V)*ISO-Z-z0}
 else if(n.t==='trace'){const U=s*.46,V=s*.035,Z=s*.44,z0=s*.2,W=2*U;
  let sc=`<rect x="${f1(W*.035)}" y="${f1(Z*.05)}" width="${f1(W*.93)}" height="${f1(Z*.88)}" rx="2" fill="#f6f8fa"/>`+
   `<path d="M${[.3,.5,.7].map(x=>f1(W*x)+' '+f1(Z*.1)+'V'+f1(Z*.9)).join('M')}" stroke="#dde3e8" stroke-width="1"/>`;
  [[.07,.86,'#8fdbb5'],[.12,.1,'#86afe8'],[.24,.68,'#ffc976'],[.29,.6,'#ff6b6f']].forEach(([x,w,c],i)=>{sc+=`<rect class="olt" x="${f1(W*x)}" y="${f1(Z*(.13+i*.2))}" width="${f1(W*w)}" height="${f1(Z*.13)}" rx="2" fill="${c}"/>`});
  const mx=U*.42-V,my=(U*.42+V)*ISO-z0-Z*.42,r=s*.14,hx=mx+r*.75,hy=my+r*.75;
  const mag=`<path d="M${f1(hx)} ${f1(hy)}l${f1(s*.15)} ${f1(s*.15)}" stroke="var(--ol)" stroke-width="${f1(s*.09)}" stroke-linecap="round"/><path d="M${f1(hx)} ${f1(hy)}l${f1(s*.15)} ${f1(s*.15)}" stroke="#55616b" stroke-width="${f1(s*.055)}" stroke-linecap="round"/>`+
   `<circle cx="${f1(mx)}" cy="${f1(my)}" r="${f1(r)}" fill="#cfe3fb" fill-opacity=".55" stroke="var(--ol)" stroke-width="${f1(s*.075)}"/><circle cx="${f1(mx)}" cy="${f1(my)}" r="${f1(r)}" fill="none" stroke="#c9d1d8" stroke-width="${f1(s*.04)}"/>`+
   `<path d="M${f1(mx-r*.55)} ${f1(my-r*.2)}A${f1(r*.6)} ${f1(r*.6)} 0 0 1 ${f1(mx-r*.1)} ${f1(my-r*.6)}" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/>`;
  g=csh(s*.28,s*.18)+box(s*.2,s*.15,s*.035,0,DARK)+box(s*.04,s*.03,z0-s*.035,s*.035,DARK)+box(U,V,Z,z0,['#d9dfe4','#aab4bc','#8a959e'],{lf:sc})+mag;top=-(U+V)*ISO-Z-z0}
 else if(n.t==='logs'){const U=s*.28,V=s*.36,Z=s*.03,dz=s*.075,tags=['#2ee58a','#2ee58a','#e5484d','#f5a300','#2ee58a'];
  g=csh(U,V);for(let i=0;i<3;i++){const o=(i-1)*s*.035;
   const tp=i<2?'':tags.map((c,j)=>{const y=-V*.8+j*V*.33;return `<rect x="${f1(-U*.8)}" y="${f1(y)}" width="${f1(U*.3)}" height="${f1(V*.17)}" rx="1.5" fill="${c}"/><rect x="${f1(-U*.4)}" y="${f1(y+V*.04)}" width="${f1(U*(1.15-(j%3)*.25))}" height="${f1(V*.09)}" rx="1.5" fill="#b9c2c9"/>`}).join('');
   g+=`<g transform="${T(-o,o)}">`+box(U,V,Z,i*dz,PAPER,{top:tp})+`</g>`}
  top=-(U+V)*ISO-2*dz-Z-s*.04}
 else return null;
 return {g,top}};
"""

SPACE = r"""
STEPS.forEach(st=>{const o=[],last={};let t=0;for(const it of st.f){if(it&&it.n){const id=it.n[0];if(last[id]!=null&&t-last[id]<2100){const w=2100-(t-last[id]);o.push({w});t+=w}last[id]=t;t+=700}else if(it&&it.w)t+=it.w;else t+=900;o.push(it)}st.f=o});
"""

APIS = ICONS + r"""
const SCALE=.85;
const NODES={web:{t:'mon',scr:'API',l:'웹 앱',e:'Web app',tile:'w'},mob:{t:'ph',l:'모바일 앱',e:'Mobile app',tile:'a'},rest:{t:'srv',chip:'REST',l:'쇼핑 API',e:'Shop API · REST',tile:'g'},gql:{t:'gql',l:'GraphQL 서버',e:'GraphQL server',tile:'v'},users:{t:'srv',chip:'USR',l:'회원 서비스',e:'User service',tile:'w'},prd:{t:'srv',chip:'PRD',l:'상품 서비스',e:'Product service',tile:'w'},db:{t:'db',l:'주문 DB',e:'Orders DB',tile:'b'}};
const LAND={web:[0,.1],mob:[0,.92],rest:[.36,.1],gql:[.36,.92],users:[.7,.52],db:[1,.1],prd:[1,.92]};
const PORT={web:[.12,0],db:[.88,0],rest:[.5,.25],mob:[.12,.55],users:[.88,.5],gql:[.36,.92],prd:[.88,.92]};
const ZONES=[];
const ALL=[['web','rest'],['mob','rest'],['mob','gql'],['rest','db'],['rest','users'],['gql','rest'],['gql','users'],['gql','prd']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const SHOW=['web','mob','rest','users','db'],SHOW2=['web','mob','rest','gql','users','prd','db'];
const STEPS=[
{t:'자원에 주소를 붙인다: REST',te:'REST: every resource gets an address',se:'Each thing gets a URL, and the HTTP verb says what to do: GET /orders/42 reads order 42.',s:'다루는 대상마다 주소(URL)를 붙이고, HTTP 동사로 할 일을 말한다. GET /orders/42는 42번 주문 읽기다.',show:SHOW,e:act(['web','rest'],['rest','db']),m:['웹 앱 → 쇼핑 API','약 20 ms','JSON 약 1 KB','도서관 청구기호'],
 x:'API(Application Programming Interface)는 프로그램끼리 "이렇게 물으면 이렇게 답한다"고 정해 둔 약속입니다. 가장 널리 쓰이는 REST 방식은 주문, 회원, 상품처럼 다루는 대상을 자원(resource)이라 부르고 /orders/42 같은 주소를 붙입니다. 무엇을 할지는 HTTP 동사로 말해서, GET /orders/42는 42번 주문 읽기, POST /orders는 새 주문 만들기, PATCH /orders/42는 일부 고치기, DELETE /orders/42는 지우기입니다. 웹 앱이 GET /orders/42를 보내면 쇼핑 API는 주문 DB에서 한 줄을 읽어 {"id": 42, "status": "shipped"} 같은 JSON으로 약 20 ms 만에 돌려줍니다. 서버는 요청마다 필요한 정보를 모두 받기 때문에, 앞선 요청을 기억하지 않아도 됩니다.',
 k:'주소에는 명사를, 동작은 HTTP 메서드에 맡기는 것이 REST의 습관입니다. /getOrder?id=42보다 GET /orders/42가 읽기 쉽고, GET 응답은 브라우저와 CDN이 그대로 캐시할 수도 있습니다.',
 ps:{web:'GET /orders/42',rest:'200 OK · 20 ms',db:'1 row read'},
 f:[['web','rest','GET /orders/42'],{n:['rest','Resource: order 42']},['rest','db','SELECT id=42'],['db','rest','1 row','ack'],['rest','web','200 OK · JSON','ack'],{n:['web','status: shipped']}]},
{t:'답에는 번호가 붙는다',te:'Status codes say what happened',se:'2xx means success, 4xx means the request was wrong, and 5xx means the server failed.',s:'2xx는 성공, 4xx는 요청한 쪽의 잘못, 5xx는 서버 쪽 고장이다.',show:SHOW,e:act(['web','rest'],['mob','rest'],['rest','db']),m:['쇼핑 API','수 ms','세 자리 숫자','택배 배송 상태'],
 x:'HTTP 응답에는 세 자리 상태 코드가 붙어, 본문을 읽기 전에도 결과를 알 수 있습니다. 200 OK는 성공, 201 Created는 새로 만들어졌다는 뜻으로, 새 주문을 POST하면 201과 함께 새 주소 /orders/43이 돌아옵니다. 4xx는 요청한 쪽의 잘못이라, 없는 주문 GET /orders/999에는 404, 수량이 빠진 주문에는 400, 로그인하지 않은 요청에는 401이 옵니다. 5xx는 서버 쪽 고장이라, 주문 DB가 응답하지 않으면 503 Service Unavailable이 돌아옵니다. 앱은 이 숫자만 보고 "다시 시도할지, 사용자에게 고쳐 달라고 할지"를 정합니다.',
 k:'4xx는 똑같이 다시 보내도 결과가 같으니 재시도하지 않고, 5xx와 429(요청이 너무 많음)는 잠시 뒤 재시도할 가치가 있습니다. 코드를 정확하게 돌려주는 것만으로도 클라이언트가 훨씬 똑똑해집니다.',
 ps:{web:'201 Created → 503',mob:'404 Not Found',rest:'2xx · 4xx · 5xx'},
 f:[['web','rest','POST /orders','push'],['rest','db','INSERT'],['rest','web','201 · /orders/43','ack'],['mob','rest','GET /orders/999'],['rest','mob','404 Not Found','ack'],{n:['db','Not responding']},['web','rest','GET /orders/43'],['rest','web','503 Unavailable','ack']]},
{t:'함수를 부르듯: RPC와 gRPC',te:'RPC & gRPC: call a remote function',se:'Between services, gRPC calls a remote function like GetUser(7) and sends compact binary Protobuf.',s:'서비스끼리는 gRPC로 GetUser(7) 같은 원격 함수를 부르고, 작은 바이너리(Protobuf)로 주고받는다.',show:SHOW,e:act(['web','rest'],['rest','users']),m:['쇼핑 API → 회원 서비스','약 1 ms','약 25바이트','회사 내선 전화'],
 x:'주문 화면에 주문자 이름을 넣으려면 쇼핑 API가 회원 서비스에 물어봐야 합니다. RPC(Remote Procedure Call)는 이런 호출을 "주소와 동사" 대신 "다른 컴퓨터에 있는 함수를 부르는 것"처럼 다룹니다. gRPC에서는 .proto 파일에 GetUser(UserRequest) → User처럼 함수와 데이터 모양을 적어 두면 양쪽 코드가 자동으로 만들어져, users.GetUser(7)을 평범한 함수처럼 부를 수 있습니다. 데이터는 글자로 된 JSON 대신 Protobuf라는 바이너리로 보내므로, 약 90바이트짜리 JSON이 25바이트 남짓으로 줄고 해석도 빨라집니다. HTTP/2 연결 하나로 여러 호출을 동시에 보내, 같은 데이터센터 안이라면 왕복 1 ms 안팎이면 끝납니다.',
 k:'gRPC는 빠르고 약속이 엄격하지만, 사람이 눈으로 읽기 어렵고 브라우저에서 바로 쓰기 불편합니다. 그래서 주로 회사 안의 서비스와 서비스 사이에 씁니다.',
 ps:{rest:'calls GetUser(7)',users:'gRPC · 1 ms',web:'200 OK · 24 ms'},
 f:[['web','rest','GET /orders/42'],{n:['rest','Need buyer name']},['rest','users','GetUser(id: 7)','push'],{n:['users','Protobuf · 25 bytes']},['users','rest','User{name: Mina}','ack'],['rest','web','Order + Mina','ack']]},
{t:'너무 많이, 또는 너무 적게',te:'Over-fetching and under-fetching',se:'The phone needs three small values, but makes three calls and downloads 14 KB.',s:'휴대폰 화면에는 작은 값 셋만 필요한데, 요청을 세 번 보내고 14 KB를 받는다.',show:SHOW,e:act(['mob','rest']),m:['모바일 앱 ↔ 쇼핑 API','약 0.45초','14 KB 중 1 KB 사용','마트 세 번 다녀오기'],
 x:'모바일 앱의 주문 카드에는 배송 상태, 주문자 이름, 상품 사진 세 가지만 보입니다. 그런데 REST에서는 GET /orders/42, GET /users/7, GET /products/301을 차례로 불러야 합니다. 앞의 답을 받아야 다음 주소를 알 수 있으니, LTE에서 왕복 150 ms씩 세 번이면 화면이 뜨기까지 약 0.45초가 걸립니다. 이처럼 한 번에 덜 받아 여러 번 묻게 되는 것을 언더페칭(under-fetching)이라고 합니다. 게다가 응답마다 필드가 수십 개씩 들어 있어, 필요한 값은 1 KB인데 14 KB를 내려받는 오버페칭(over-fetching)도 함께 일어납니다.',
 k:'웹 화면, 앱 화면, 시계 앱이 필요로 하는 데이터는 모두 다릅니다. 화면마다 전용 REST 주소를 만들기 시작하면 주소가 끝없이 늘어납니다.',
 ps:{mob:'3 round trips · 450 ms',rest:'used 1 of 14 KB'},
 f:[['mob','rest','GET /orders/42'],['rest','mob','40 fields · 6 KB','ack'],['mob','rest','GET /users/7'],['rest','mob','User · 3 KB','ack'],['mob','rest','GET /products/301'],['rest','mob','Product · 5 KB','ack'],{n:['mob','3 trips · 450 ms']}]},
{t:'필요한 것만 한 번에: GraphQL',te:'GraphQL: ask for exactly what you need',se:'One query lists the exact fields, and the server gathers them from each service.',s:'질의 하나에 필요한 필드만 적어 보내면, 서버가 여러 곳에서 모아 딱 그만큼만 돌려준다.',show:SHOW2,e:act(['mob','gql'],['gql','rest'],['gql','users'],['gql','prd']),m:['모바일 앱 → GraphQL 서버','약 170 ms','딱 1 KB','장보기 목록 한 장'],
 x:'GraphQL에서는 앱이 여러 주소 대신 /graphql 한 곳으로 질의 하나를 보냅니다. 질의에는 order(id: 42) { status buyer { name } product { photo } }처럼 화면에 필요한 필드만 나무 모양으로 적습니다. GraphQL 서버는 미리 정한 스키마(어떤 타입에 어떤 필드가 있는지)를 보고, 주문은 쇼핑 API에서, 이름은 회원 서비스에서, 사진은 상품 서비스에서 동시에 모아 옵니다. 서버끼리는 데이터센터 안에서 몇 ms면 되니, 휴대폰은 LTE 왕복 한 번인 약 170 ms 만에 정확히 1 KB를 받습니다. 새 화면이 생겨도 서버를 고치지 않고 질의만 바꾸면 됩니다.',
 k:'대신 모든 요청이 같은 주소로 가서 HTTP 캐시를 쓰기 어렵고, 깊게 중첩된 질의 하나가 서버를 오래 붙잡을 수 있습니다. 그래서 질의의 깊이와 비용에 한도를 둡니다.',
 ps:{mob:'1 round trip · 170 ms',gql:'3 sources → 1 KB'},
 f:[['mob','gql','query { order(42) {…} }','push'],{n:['gql','Resolve 3 fields']},{p:[['gql','rest','order 42'],['gql','users','user 7'],['gql','prd','product 301']]},{p:[['rest','gql','status','ack'],['users','gql','name','ack'],['prd','gql','photo','ack']]},['gql','mob','Exactly 1 KB','ack'],{n:['mob','1 trip · 170 ms']}]},
{t:'약속을 바꿀 때: 버전 관리',te:'Changing the contract: versioning',se:'Old apps keep using /v1 while new apps move to /v2, until the old version is retired.',s:'옛 앱은 /v1을 계속 쓰고 새 앱은 /v2로 옮긴다. 옛 버전은 충분히 알린 뒤에 닫는다.',show:SHOW,e:act(['web','rest'],['mob','rest']),m:['쇼핑 API','v1 종료까지 수개월','v1 · v2 함께 운영','개정판 교과서'],
 x:'가격 필드를 숫자 19900에서 {amount: 19900, currency: "KRW"} 모양으로 바꾸고 싶다고 해 봅시다. 웹 앱은 배포하면 바로 바뀌지만, 휴대폰에 깔린 옛 앱은 사용자가 업데이트할 때까지 몇 달씩 남아 있어서 응답 모양이 갑자기 바뀌면 그 앱들이 깨집니다. 그래서 바뀐 모양은 /v2/orders라는 새 버전으로 내고, 옛 앱이 쓰는 /v1/orders는 그대로 둡니다. /v1 사용량이 예를 들어 30%에서 1% 아래로 떨어지면, 응답 머리말과 공지로 미리 알린 날짜에 /v1을 닫습니다. 필드를 새로 더하기만 하는 변경은 옛 앱이 모르는 필드를 무시하므로 버전을 올리지 않아도 됩니다.',
 k:'GraphQL은 주소에 버전을 붙이는 대신 새 필드를 더하고 옛 필드에 @deprecated 표시를 붙입니다. 어떤 방식이든 "이미 내보낸 약속은 함부로 깨지 않는다"가 원칙입니다.',
 ps:{web:'uses /v2',mob:'old app · /v1',rest:'v1 + v2 both live'},
 f:[['web','rest','GET /v2/orders/42'],['rest','web','price: {amount, currency}','ack'],['mob','rest','GET /v1/orders/42'],['rest','mob','price: 19900','ack'],{n:['rest','v1 traffic 30% → 1%']},{n:['rest','v1 retires June 30']}]},
{t:'무엇을 고를까',te:'Which one to use',se:'Public and simple: REST. Fast service-to-service calls: gRPC. Many screens with different needs: GraphQL.',s:'외부 공개와 단순한 읽기·쓰기는 REST, 서비스 사이 빠른 호출은 gRPC, 화면마다 필요가 다르면 GraphQL.',show:SHOW2,e:act(['web','rest'],['mob','gql'],['rest','users'],['gql','users']),m:['설계 단계','—','—','편지 · 내선 전화 · 주문서'],
 x:'외부 개발자에게 여는 공개 API나 단순한 읽기·쓰기라면 REST가 가장 무난합니다. 누구나 아는 HTTP 그대로라서 curl 한 줄로 시험해 볼 수 있고, GET 응답은 CDN에 캐시할 수 있습니다. 회사 안에서 서비스끼리 1초에 수만 번 부르는 호출이라면 작고 빠르며 약속이 엄격한 gRPC가 잘 맞습니다. 웹, iOS, 안드로이드처럼 화면 종류가 많고 화면마다 필요한 데이터 조합이 자주 바뀐다면 GraphQL이 요청 수와 데이터 양을 함께 줄여 줍니다. 그래서 큰 서비스는 바깥에는 REST나 GraphQL을, 안쪽에는 gRPC를 두는 식으로 섞어 씁니다.',
 k:'방식보다 중요한 것은 일관성입니다. 이름 짓기, 오류 형식, 페이지 나누기 규칙이 API마다 제각각이면 어떤 방식을 골라도 쓰기 어렵습니다.',
 ps:{rest:'REST · public',users:'gRPC · internal',gql:'GraphQL · app screens'},
 f:[{n:['rest','Public · cacheable']},{n:['users','Internal · fast · strict']},{n:['gql','Flexible screens']},{p:[['web','rest','REST'],['mob','gql','GraphQL']]},{p:[['rest','users','gRPC','push'],['gql','users','gRPC','push']]}]}];
""" + SPACE + r"""
const MLAB=['지금 일하는 곳','걸리는 시간','주고받는 양','비유'];
"""

PUBSUB = ICONS + r"""
const SCALE=.85;
const NODES={user:{t:'ph',l:'손님',e:'Shopper',tile:'a'},shop:{t:'srv',chip:'ORD',l:'주문 서비스 (발행자)',e:'Order service',tile:'g'},topic:{t:'topic',l:'토픽: orders',e:'Topic · orders',tile:'v'},email:{t:'srv',chip:'MAIL',l:'메일 서비스',e:'Email service',tile:'w'},points:{t:'srv',chip:'PTS',l:'포인트 서비스',e:'Points service',tile:'w'},stats:{t:'srv',chip:'BI',l:'분석 서비스',e:'Analytics',tile:'w'},fraud:{t:'srv',chip:'FRD',l:'사기 탐지 (새로 추가)',e:'Fraud check · new',tile:'a'}};
const LAND={user:[0,.55],shop:[.22,.55],topic:[.48,.55],email:[.8,0],points:[1,.5],stats:[.8,1],fraud:[.48,1]};
const PORT={user:[.12,0],shop:[.85,0],topic:[.4,.36],fraud:[.88,.58],email:[.12,.8],points:[.5,1],stats:[.88,.86]};
const ZONES=[];
const ALL=[['user','shop'],['shop','topic'],['topic','email'],['topic','points'],['topic','stats'],['topic','fraud']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const SHOW=['user','shop','topic','email','points','stats'];
const FAN=[['topic','email'],['topic','points'],['topic','stats']];
const STEPS=[
{t:'한 번 알리면 모두가 듣는다',te:'Publish once, every subscriber hears',se:'A publisher posts an event to a topic, and every subscriber of that topic gets its own copy.',s:'발행자가 토픽에 이벤트를 올리면, 그 토픽을 구독한 모두가 각자 사본을 받는다.',show:SHOW,e:act(['shop','topic'],...FAN),m:['토픽','—','구독자 3곳','라디오 방송'],
 x:'주문이 들어오면 확인 메일 보내기, 포인트 적립, 매출 집계처럼 여러 팀이 할 일이 생깁니다. 주문 서비스가 세 서비스를 하나씩 직접 부르면, 그중 하나만 느려져도 주문이 느려지고 하나가 멈추면 주문까지 실패합니다. Pub/Sub(발행/구독)에서는 주문 서비스가 "주문이 들어왔다"는 사실을 토픽(topic)이라는 게시판에 한 번 올리기만 합니다. 메일, 포인트, 분석 서비스는 그 토픽을 미리 구독(subscribe)해 두었다가 각자 사본을 받아 자기 일을 합니다. 발행자는 누가 듣는지 모르고, 구독자도 누가 보냈는지 신경 쓰지 않습니다.',
 k:'라디오 방송국은 청취자가 몇 명인지 몰라도 방송합니다. 듣고 싶은 사람이 주파수를 맞추는 것, 그것이 구독입니다.',
 ps:{shop:'1 publisher',topic:'3 subscribers'},
 f:[{n:['shop','Publisher']},['shop','topic','Event','push'],{n:['topic','Topic: orders']},{p:[['topic','email','copy'],['topic','points','copy'],['topic','stats','copy']]},{n:['points','Subscribers']}]},
{t:'OrderPlaced 이벤트가 퍼진다',te:'One OrderPlaced event fans out',se:'Order #1042 is published once and reaches email, points and analytics at the same time.',s:'1042번 주문 이벤트가 한 번 발행되어 메일·포인트·분석 서비스에 동시에 닿는다.',show:SHOW,e:act(['user','shop'],['shop','topic'],...FAN),m:['주문 서비스 → 토픽 → 3곳','발행 약 5 ms','사본 3개','단체 문자'],
 x:'민아가 3만 원어치를 주문하자 주문 서비스는 주문을 DB에 저장하고 OrderPlaced {orderId: 1042, userId: 7, total: 30000} 이벤트를 orders 토픽에 발행합니다. 브로커가 "잘 받았다"고 답하는 데 약 5 ms면 충분해서, 민아는 메일 발송이나 포인트 적립을 기다리지 않고 바로 주문 완료 화면을 봅니다. 그 사이 메일 서비스는 영수증을 보내고, 포인트 서비스는 1%인 300점을 쌓고, 분석 서비스는 오늘 매출에 3만 원을 더합니다. 세 일은 서로 기다리지 않고 동시에 진행됩니다. 이벤트 이름이 "메일을 보내라" 같은 명령이 아니라 "주문됐다"라는 과거형 사실이라는 점이 중요합니다.',
 k:'명령은 받는 쪽을 알아야 보낼 수 있지만, 사실은 누가 듣든 상관없이 알릴 수 있습니다. 그래서 이벤트 이름은 OrderPlaced, PaymentFailed처럼 과거형으로 짓습니다.',
 ps:{shop:'published · 5 ms',email:'receipt sent',points:'+300 points',stats:'sales +₩30,000'},
 f:[['user','shop','Order ₩30,000'],['shop','topic','OrderPlaced #1042','push'],['topic','shop','Stored','ack'],['shop','user','Order done','ack'],{p:[['topic','email','#1042'],['topic','points','#1042'],['topic','stats','#1042']]},{n:['email','Receipt sent']},{n:['points','+300 points']},{n:['stats','Sales +₩30,000']}]},
{t:'한쪽이 멈춰도 주문은 된다',te:'Decoupled: a subscriber is down, orders go on',se:'The points service is down for 10 minutes; its events wait in the topic and it catches up later.',s:'포인트 서비스가 10분 동안 멈춰도 주문은 계속되고, 그 몫의 이벤트는 토픽에서 기다린다.',show:SHOW,st:{points:'dead'},e:act(['user','shop'],['shop','topic'],['topic','email'],['topic','stats']),m:['토픽','포인트만 10분 늦음','밀린 이벤트 600개','부재중 우편함'],
 x:'저녁 8시, 포인트 서비스가 배포 실수로 10분 동안 멈췄습니다. 주문 서비스가 포인트 서비스를 직접 불렀다면 그 10분 동안 들어온 주문 약 600건이 모두 실패했을 것입니다. 하지만 주문 서비스는 토픽에 발행만 하므로 아무 문제 없이 주문을 받고, 메일과 분석 서비스도 평소처럼 일합니다. 포인트 서비스 몫의 이벤트 600개는 토픽에 그대로 남아 기다립니다. 서비스가 다시 살아나면 마지막으로 읽은 곳부터 이어 읽어, 1~2분 만에 밀린 적립을 모두 따라잡습니다.',
 k:'이렇게 서로의 존재나 상태에 기대지 않는 것을 느슨한 결합(decoupling)이라고 합니다. 대신 포인트가 몇 분 늦게 쌓일 수 있다는 점은 받아들여야 합니다.',
 ps:{points:'down · 10 min',topic:'600 events waiting',shop:'orders still OK'},
 f:[['user','shop','Order'],['shop','topic','OrderPlaced','push'],{p:[['topic','email','event'],['topic','stats','event']]},{n:['points','Down · 10 min']},{n:['topic','600 waiting for PTS']},{n:['shop','Orders still OK']}]},
{t:'작업 큐와 무엇이 다를까',te:'Not a work queue: one copy per group',se:'A queue gives each message to one worker; a topic gives every subscriber group its own copy.',s:'작업 큐는 메시지 하나를 작업자 한 명에게, 토픽은 구독 그룹마다 한 부씩 준다.',show:SHOW,e:act(['shop','topic'],...FAN),m:['토픽 → 구독 그룹','—','그룹마다 1부','신문 배달과 업무 분담'],
 x:'메시지 큐에서는 메시지 하나를 작업자 중 딱 한 명이 가져가 처리합니다. 일을 나눠 하는 것이 목적이기 때문입니다. 토픽에서는 구독하는 그룹마다 모든 이벤트를 한 부씩 받습니다. 메일, 포인트, 분석은 서로 다른 일을 하니 셋 다 1042번 주문 이벤트를 받아야 합니다. 그런데 메일 서비스가 서버 2대로 늘어나면 두 대가 같은 메일을 두 번 보내면 안 되므로, 두 대를 하나의 소비자 그룹(consumer group)으로 묶어 그룹 안에서는 큐처럼 이벤트를 나눠 갖게 합니다.',
 k:'"그룹 사이에는 방송, 그룹 안에서는 분담"이라고 기억하면 됩니다. Kafka의 소비자 그룹, AWS의 SNS와 SQS 조합이 모두 이 구조입니다.',
 ps:{topic:'1 copy per group',email:'group of 2 · split',points:'gets every event'},
 f:[['shop','topic','#1042','push'],{p:[['topic','email','#1042'],['topic','points','#1042'],['topic','stats','#1042']]},{n:['email','Group: 2 servers']},['shop','topic','#1043','push'],{p:[['topic','email','#1043'],['topic','points','#1043'],['topic','stats','#1043']]},{n:['email','#1042→A · #1043→B']}]},
{t:'순서는 키마다 지킨다',te:'Ordering: per key, per partition',se:'The topic is split into partitions; events with the same order ID always land in the same one, in order.',s:'토픽은 여러 파티션으로 나뉘고, 같은 주문 번호의 이벤트는 늘 같은 파티션에 순서대로 들어간다.',show:SHOW,e:act(['shop','topic'],['topic','email']),m:['토픽 파티션','—','파티션 3개','창구가 여러 개인 은행'],
 x:'이벤트가 1초에 수만 개씩 오면 토픽 하나를 한 줄로만 처리하기 버겁습니다. 그래서 토픽을 파티션(partition)이라는 여러 줄로 나누고, 이벤트마다 키(key)를 붙여 hash(키) % 3처럼 들어갈 줄을 정합니다. 주문 번호를 키로 쓰면 1042번 주문의 OrderPlaced, OrderPaid, OrderShipped는 모두 같은 파티션 1번에 들어온 순서대로 쌓입니다. 그래서 메일 서비스가 "배송 시작" 메일을 "주문 접수" 메일보다 먼저 보내는 일이 생기지 않습니다. 다만 1042번과 1043번처럼 서로 다른 주문끼리의 순서는 보장되지 않습니다.',
 k:'전체 순서를 지키려면 파티션을 하나만 써야 하고, 그러면 처리 속도에 한계가 생깁니다. 순서가 정말 필요한 단위(주문 하나, 계좌 하나)를 키로 고르는 것이 설계의 핵심입니다.',
 ps:{shop:'key = order ID',topic:'key 1042 → partition 1',email:'Placed→Paid→Shipped'},
 f:[['shop','topic','#1042 Placed','push'],{n:['topic','key 1042 → P1']},['shop','topic','#1042 Paid','push'],['shop','topic','#1042 Shipped','push'],{n:['topic','P1: Placed, Paid, Shipped']},['topic','email','Placed'],['topic','email','Paid'],['topic','email','Shipped'],{n:['email','Mails in order']}]},
{t:'지난 이벤트를 다시 읽는다',te:'Offsets and replay',se:'The topic keeps events for 7 days; each group remembers its offset and can rewind to reprocess.',s:'토픽은 이벤트를 7일간 보관하고, 그룹마다 어디까지 읽었는지(오프셋)를 기억한다. 되감아 다시 읽을 수도 있다.',show:SHOW,e:act(['topic','stats'],['topic','email']),m:['분석 서비스','12만 개 재처리 약 4분','오프셋 880,000부터','녹화 방송 되감기'],
 x:'Kafka 같은 로그형 브로커는 이벤트를 읽었다고 지우지 않고, 번호(오프셋, offset)를 매겨 정해진 기간 동안 보관합니다(예: 7일). 그리고 구독 그룹마다 "몇 번까지 읽었다"는 오프셋을 따로 기억합니다. 어제 분석 서비스에 버그가 있어 할인 금액을 빼먹고 매출을 계산했다고 해 봅시다. 버그를 고친 뒤 분석 그룹의 오프셋을 어제 0시 위치인 880,000번으로 되감으면, 그 뒤의 이벤트 12만 개를 다시 읽어 매출을 올바르게 다시 계산할 수 있습니다. 메일 그룹의 오프셋은 그대로라서 손님에게 메일이 다시 가지 않습니다.',
 k:'지나간 일을 기록한 장부가 남아 있으면 버그 수정, 새 통계, 테스트 데이터 채우기에 몇 번이고 다시 쓸 수 있습니다. 대신 보관 기간이 길수록 저장 비용도 늘어납니다.',
 ps:{topic:'kept 7 days',stats:'rewound to 880,000',email:'offset 1,000,412'},
 f:[{n:['topic','Kept 7 days']},{n:['email','Offset 1,000,412']},{n:['stats','Bug fixed']},['stats','topic','Rewind to 880,000'],{n:['topic','Replay 120k events']},['topic','stats','880,000…','push'],['topic','stats','…1,000,412','push'],{n:['stats','Sales recalculated']}]},
{t:'새 구독자는 그냥 붙는다',te:'Add a subscriber, touch nothing else',se:'A new fraud-check service subscribes to the topic, and the order service changes not a single line.',s:'새 사기 탐지 서비스가 토픽을 구독한다. 주문 서비스는 코드 한 줄도 바꾸지 않는다.',show:[...SHOW,'fraud'],e:act(['shop','topic'],...FAN,['topic','fraud']),m:['토픽 → 사기 탐지','주문 서비스 배포 0번','구독자 4곳','새 청취자'],
 x:'보안팀이 의심스러운 주문을 찾는 사기 탐지 서비스를 새로 만들었습니다. 직접 호출 구조였다면 주문 서비스 팀에 부탁해 코드를 고치고, 테스트하고, 다시 배포해야 했을 것입니다. Pub/Sub에서는 사기 탐지 서비스가 orders 토픽을 구독하기만 하면 다음 주문부터 이벤트가 도착합니다. 원한다면 오프셋을 7일 전으로 정해 지난 주문들부터 훑어볼 수도 있습니다. 1분에 주문을 20번 넘게 한 계정을 찾아내면, 이 서비스도 FraudSuspected라는 새 이벤트를 발행해 다른 서비스들이 듣게 할 수 있습니다.',
 k:'편리한 만큼 흐름이 코드에 드러나지 않는다는 대가가 있습니다. 누가 어떤 이벤트를 듣는지와 이벤트의 모양(스키마)을 따로 정리해 두어야 나중에 길을 잃지 않습니다.',
 ps:{fraud:'new · subscribed',shop:'0 lines changed',topic:'4 subscribers'},
 f:[{n:['fraud','Subscribe: orders']},{n:['shop','No code change']},['shop','topic','#1044','push'],{p:[['topic','email','#1044'],['topic','points','#1044'],['topic','stats','#1044'],['topic','fraud','#1044']]},{n:['fraud','20 orders/min? Flag']}]}];
""" + SPACE + r"""
const MLAB=['지금 일하는 곳','걸리는 시간','받는 쪽','비유'];
"""

MICRO = ICONS + r"""
const SCALE=.8;
const NODES={user:{t:'ph',l:'손님 앱',e:'Shopper app',tile:'a'},mono:{t:'mono',chip:'APP',l:'모놀리스',e:'Monolith app',tile:'g'},mdb:{t:'db',l:'공유 DB',e:'One shared DB',tile:'b'},gw:{t:'gw',l:'API 게이트웨이',e:'API gateway',tile:'g'},reg:{t:'reg',l:'서비스 레지스트리',e:'Service registry',tile:'a'},cat:{t:'srv',chip:'CAT',l:'상품 서비스',e:'Catalog service',tile:'w'},ord:{t:'srv',chip:'ORD',l:'주문 서비스',e:'Order service',tile:'w'},pay:{t:'srv',chip:'PAY',l:'결제 서비스',e:'Payment service',tile:'w'},odb:{t:'db',l:'주문 DB',e:'Orders DB',tile:'b'},pdb:{t:'db',l:'결제 DB',e:'Payments DB',tile:'b'}};
const LAND={user:[0,.55],gw:[.26,.55],mono:[.52,.55],mdb:[.88,.55],reg:[.26,0],ord:[.56,.08],odb:[1,0],cat:[.56,1],pay:[.8,.58],pdb:[1,1]};
const PORT={user:[.12,0],reg:[.88,0],gw:[.42,.3],mono:[.5,.42],mdb:[.5,.86],ord:[.86,.36],odb:[.9,.6],cat:[.12,.6],pay:[.5,.76],pdb:[.15,1]};
const ZONES=[];
const ALL=[['user','mono'],['mono','mdb'],['user','gw'],['gw','reg'],['gw','ord'],['gw','cat'],['reg','ord'],['ord','odb'],['ord','pay'],['pay','pdb']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const M1=['user','mono','mdb'],SV=['cat','ord','pay','odb','pdb'],GW=['user','gw',...SV],ALLM=['user','gw','reg',...SV];
const STEPS=[
{t:'하나로 묶인 앱: 모놀리스',te:'The monolith: one app, one deploy',se:'Catalog, orders and payments live in one program and one database, and call each other as plain functions.',s:'상품·주문·결제 기능이 한 프로그램과 한 DB 안에 있고, 서로 함수 호출로 부른다.',show:M1,e:act(['user','mono'],['mono','mdb']),m:['모놀리스','함수 호출 0.001 ms 미만','앱 전체가 1개','한 지붕 대가족'],
 x:'작은 쇼핑몰은 보통 프로그램 하나로 시작합니다. 상품 보기, 주문, 결제 기능이 모두 한 코드 묶음 안에 모듈로 들어 있고, 하나의 DB를 함께 씁니다. 이런 구조를 한 덩어리 돌이라는 뜻의 모놀리스(monolith)라고 합니다. 주문 모듈이 결제 모듈을 부르는 것은 같은 메모리 안의 함수 호출이라 0.001 ms도 걸리지 않고, 주문 저장과 결제 기록을 DB 트랜잭션 하나로 묶어 "둘 다 되거나 둘 다 안 되게" 만들기도 쉽습니다. 배포할 것도 하나, 로그를 볼 곳도 하나라서 개발자 다섯 명이 빠르게 기능을 만들기에 아주 좋습니다.',
 k:'모놀리스는 낡은 방식이 아니라 가장 좋은 출발점입니다. Shopify나 Stack Overflow처럼 큰 서비스도 잘 다듬은 모놀리스로 운영됩니다.',
 ps:{mono:'1 app · 3 modules',mdb:'1 shared DB'},
 f:[['user','mono','Checkout'],{n:['mono','order() → pay()']},['mono','mdb','1 transaction','push'],['mdb','mono','Committed','ack'],['mono','user','Done','ack']]},
{t:'덩치가 커지면 생기는 일',te:'When the monolith grows',se:'With 150 developers, every deploy ships everything, and one bug in search can take down checkout.',s:'개발자가 150명이 되면 배포마다 전부가 함께 나가고, 검색 기능의 버그 하나가 결제까지 멈춘다.',show:M1,st:{mono:'dead'},e:act(['user','mono'],['mono','mdb']),m:['모놀리스','배포 약 40분','전체를 함께 배포·확장','부엌 하나에 요리사 150명'],
 x:'몇 년 뒤 회사가 커져 개발자 150명이 같은 코드를 고친다고 해 봅시다. 작은 수정 하나를 내보내려 해도 전체를 다시 빌드하고 테스트하느라 배포에 40분이 걸리고, 다른 팀의 변경과 엉켜 결국 일주일에 한 번만 배포하게 됩니다. 상품 검색 모듈의 메모리 누수 하나가 프로그램 전체를 멈추게 하면, 상관없는 결제까지 함께 멈춥니다. 검색만 바쁜데도 늘릴 때는 메모리 16 GB짜리 앱 전체를 통째로 복제해야 합니다. 모든 팀이 같은 DB 표를 건드리니, 표 하나를 바꾸려 해도 여러 팀의 허락이 필요합니다.',
 k:'문제의 핵심은 코드의 크기보다 "사람과 팀이 서로를 기다리는 것"입니다. 마이크로서비스는 기술 문제만큼이나 조직 문제를 풀려고 등장했습니다.',
 ps:{mono:'one bug · all down',mdb:'every team edits it',user:'checkout failed'},
 f:[{n:['mono','150 devs · 1 codebase']},{n:['mdb','Shared by all teams']},{n:['mono','Search memory leak']},{n:['mono','Whole app down']},['user','mono','Checkout','lost'],{n:['user','Checkout failed too']}]},
{t:'서비스로 나눈다',te:'Split into services that own their data',se:'Each service does one business job and owns its database; others reach that data only through its API.',s:'서비스마다 한 가지 업무를 맡고 자기 DB를 가진다. 남의 데이터는 그 서비스의 API로만 묻는다.',show:SV,e:act(['ord','odb'],['ord','pay'],['pay','pdb']),m:['서비스 3개','호출마다 수 ms','서비스마다 따로','가게를 나눈 푸드코트'],
 x:'마이크로서비스(microservices)는 앱을 업무 단위로 잘라, 각각을 따로 실행되는 작은 프로그램으로 만드는 방식입니다. 상품 서비스, 주문 서비스, 결제 서비스는 각자 맡은 팀이 있고, 각자 자기 DB를 가집니다. 주문 서비스가 결제 상태를 알고 싶으면 결제 DB를 직접 읽지 않고 결제 서비스의 API에 "1042번 주문은 결제됐나요?"라고 묻습니다. 그래야 결제 팀이 DB 구조를 바꿔도 API 약속만 지키면 다른 팀은 아무것도 고칠 필요가 없습니다. 이 규칙이 무너져 여러 서비스가 한 DB를 함께 쓰면, 나눠 놓고도 서로 묶여 있는 "분산 모놀리스"가 됩니다.',
 k:'나누는 기준은 화면·로직·DB 같은 기술 계층이 아니라 업무입니다. "이 팀이 혼자 결정하고 배포할 수 있는가"가 좋은 경계를 가리는 질문입니다.',
 ps:{ord:'owns Orders DB',pay:'owns Payments DB',cat:'owns catalog'},
 f:[{n:['ord','Owns Orders DB']},{n:['pay','Owns Payments DB']},['ord','odb','Save #1042','push'],['ord','pay','POST /payments','push'],['pay','pdb','Record'],['pay','ord','Paid','ack'],{n:['ord','Never reads Payments DB']}]},
{t:'정문은 하나: API 게이트웨이',te:'API gateway: one front door',se:'The app knows one address; the gateway checks the login once and routes /products and /orders to the right service.',s:'앱은 주소 하나만 안다. 게이트웨이가 로그인을 한 번 확인하고 /products와 /orders를 알맞은 서비스로 보낸다.',show:GW,e:act(['user','gw'],['gw','cat'],['gw','ord']),m:['API 게이트웨이','1~2 ms 추가','정문 1개','건물 안내 데스크'],
 x:'서비스가 20개로 늘었는데 앱이 서비스마다 주소를 따로 알고 있어야 한다면, 서비스를 하나 나누거나 옮길 때마다 앱을 다시 내보내야 합니다. API 게이트웨이(API gateway)는 바깥에서 들어오는 모든 요청을 받는 단 하나의 정문입니다. api.shop.com/products/…로 오면 상품 서비스로, /orders/…로 오면 주문 서비스로 보냅니다. 로그인 토큰 확인, 초당 요청 수 제한, HTTPS 암호 풀기처럼 모든 서비스에 필요한 일도 여기서 한 번만 합니다. 덕분에 각 서비스는 자기 업무에만 집중할 수 있습니다.',
 k:'모든 요청이 지나가는 곳이라 게이트웨이가 멈추면 전부 멈춥니다. 그래서 여러 대를 띄워 두고, 업무 로직은 넣지 않고 가볍게 유지합니다.',
 ps:{user:'knows 1 address',gw:'auth · 2 routes'},
 f:[['user','gw','GET /products/301'],{n:['gw','Token OK · rate OK']},['gw','cat','→ Catalog'],['cat','gw','Product','ack'],['gw','user','200 OK','ack'],['user','gw','POST /orders'],['gw','ord','→ Orders','push'],['ord','gw','201 Created','ack']]},
{t:'어디 있는지 묻는다: 서비스 디스커버리',te:'Service discovery: a live phonebook',se:'Instances register themselves and send heartbeats; the gateway asks the registry where the healthy copies are.',s:'서비스는 켜지면 레지스트리에 등록하고 주기적으로 살아 있음을 알린다. 게이트웨이는 레지스트리에 위치를 묻는다.',show:ALLM,e:act(['gw','reg'],['reg','ord'],['gw','ord']),m:['서비스 레지스트리','10초마다 확인','사본 3개 중 2개 정상','스스로 고쳐지는 전화번호부'],
 x:'주문 서비스는 지금 서버 3대에서 돌고 있지만, 배포나 자동 확장 때마다 서버가 바뀌어 IP 주소도 계속 달라집니다. 그래서 서비스는 켜질 때 서비스 레지스트리(service registry)에 "order = 10.0.1.7:8080"처럼 자기 위치를 등록합니다. 그리고 10초마다 "아직 살아 있다"는 신호(heartbeat)를 보내거나, 레지스트리가 /health 주소를 찔러 상태를 확인합니다. 신호가 30초 동안 끊긴 사본은 목록에서 빠지므로, 게이트웨이가 "order 어디 있어?"라고 물으면 정상인 사본의 주소만 받습니다. Consul, etcd, 쿠버네티스의 Service가 이 역할을 합니다.',
 k:'주소를 설정 파일에 적어 두는 대신 order라는 이름으로 찾기 때문에, 서버가 몇 번 바뀌어도 부르는 쪽은 그대로입니다. 저절로 고쳐지는 전화번호부라고 생각하면 됩니다.',
 ps:{reg:'order 2/3 healthy',gw:'asks by name'},
 f:[['ord','reg','Register 10.0.1.7','push'],['ord','reg','Heartbeat','beat'],{n:['reg','order: 3 copies']},{n:['reg','10.0.1.9 silent 30 s']},{n:['reg','order: 2 healthy']},['gw','reg','Where is order?'],['reg','gw','10.0.1.7, .8','ack'],['gw','ord','POST /orders','push']]},
{t:'따로 배포하고 따로 늘린다',te:'Deploy and scale each one alone',se:'Payments ships v2.3 on its own in 5 minutes, and only the order service grows to 12 copies for the sale.',s:'결제 팀은 혼자 5분 만에 새 버전을 내보내고, 할인 행사 때는 주문 서비스만 12대로 늘린다.',show:ALLM,e:act(['user','gw'],['gw','ord'],['reg','ord'],['ord','pay']),m:['주문 · 결제 서비스','배포 약 5분','서비스마다 따로','푸드코트 가게들'],
 x:'결제 팀은 새 카드사 연동을 마치자 다른 팀을 기다리지 않고 결제 서비스 v2.3만 5분 만에 배포합니다. 문제가 생겨도 결제 서비스만 이전 버전으로 되돌리면 되고, 상품 검색은 그동안 아무 영향을 받지 않습니다. 밤 9시 할인 행사로 주문이 평소의 4배가 되면 주문 서비스만 3대에서 12대로 늘리고, 상품 서비스는 3대 그대로 둡니다. 서비스마다 맞는 도구를 고를 수도 있어서, 검색에는 검색 엔진을, 결제에는 트랜잭션에 강한 SQL DB를 씁니다. 이렇게 운영하는 회사들은 하루에도 수십, 수백 번 배포합니다.',
 k:'팀 하나가 서비스 하나를 처음부터 끝까지 책임지는 것이 핵심입니다. "만든 사람이 운영한다(you build it, you run it)"는 말이 여기서 나왔습니다.',
 ps:{ord:'×12 copies (sale)',pay:'v2.3 · 5-min deploy',cat:'×3 · untouched'},
 f:[{n:['pay','Deploy v2.3 · 5 min']},{n:['cat','Untouched']},{p:[['user','gw','Orders ×4'],['gw','ord','Orders ×4','push']]},{n:['ord','Scale 3 → 12']},['ord','reg','12 copies registered','push'],['ord','pay','Charge','push'],['pay','ord','OK (v2.3)','ack']]},
{t:'공짜는 아니다: 네트워크와 부분 장애',te:'The price: network calls and partial failure',se:'Function calls became network calls that can be slow or fail, so each service must cope when another is down.',s:'함수 호출이 네트워크 호출이 되어 느려지거나 실패할 수 있다. 다른 서비스가 멈춰도 버티게 만들어야 한다.',show:ALLM,st:{pay:'dead'},e:act(['user','gw'],['gw','ord'],['ord','pay'],['ord','odb']),m:['주문 서비스','호출마다 1~5 ms','장애는 결제에만','이사 간 이웃에게 전화하기'],
 x:'모놀리스에서 0.001 ms이던 함수 호출이 이제는 1~5 ms짜리 네트워크 호출이 되고, 결제 한 번이 서비스 여섯 곳을 거치면 그만큼 느려지고 실패할 곳도 늘어납니다. 결제 서비스가 멈추면 주문 서비스는 2초 타임아웃 뒤 주문을 "결제 대기"로 저장하고 나중에 다시 시도하는 식으로, 부분 장애를 견디도록 따로 만들어야 합니다. 주문과 결제가 다른 DB에 있으니 트랜잭션 하나로 묶을 수 없어, 실패하면 앞 단계를 되돌리는 사가(saga) 같은 방법이 필요합니다. 요청 하나가 어디서 느려졌는지도 여러 서비스의 기록을 이어 봐야 알 수 있습니다. 그래서 개발자가 10~20명 이하이거나 업무 경계가 아직 분명하지 않은 새 서비스라면, 모듈을 잘 나눈 모놀리스로 시작하는 편이 낫습니다.',
 k:'자동 배포, 모니터링, 분산 추적 같은 기반 없이 서비스를 나누면 장점보다 고통이 먼저 옵니다. 나누는 것은 필요해졌을 때 해도 늦지 않습니다.',
 ps:{pay:'down',ord:'saved · pay pending',cat:'still serving'},
 f:[['user','gw','Checkout'],['gw','ord','POST /orders','push'],['ord','pay','Charge','lost'],{n:['pay','Down']},{n:['ord','Timeout 2 s']},['ord','odb','Save: payment pending','push'],['ord','gw','202 Accepted','ack'],{n:['ord','Retry payment later']}]}];
""" + SPACE + r"""
const MLAB=['지금 일하는 곳','걸리는 시간','배포 · 확장 단위','비유'];
"""

OBS = ICONS + r"""
const SCALE=.8;
const NODES={user:{t:'ph',l:'손님',e:'Shopper',tile:'a'},chk:{t:'srv',chip:'CHK',l:'결제 화면 서비스',e:'Checkout service',tile:'w'},pay:{t:'srv',chip:'PAY',l:'결제 서비스',e:'Payment service',tile:'w'},pdb:{t:'db',l:'결제 DB',e:'Payments DB',tile:'b'},col:{t:'box',chip:'OTel',p:'g',l:'수집기',e:'Collector',tile:'g'},logs:{t:'logs',l:'로그 저장소',e:'Logs',tile:'m'},dash:{t:'dash',l:'메트릭 대시보드',e:'Metrics dashboard',tile:'w'},trc:{t:'trace',l:'트레이스',e:'Traces',tile:'v'},oncall:{t:'ph',c:'#ff6b6f',l:'당직자 휴대폰',e:'On-call phone',tile:'a'}};
const LAND={user:[0,1],chk:[.36,1],pay:[.68,1],pdb:[1,1],col:[.52,.5],dash:[.2,0],logs:[.52,0],trc:[.84,0],oncall:[0,.42]};
const PORT={dash:[.12,0],trc:[.88,0],oncall:[.12,.34],logs:[.85,.34],col:[.5,.5],chk:[.15,.76],pay:[.85,.76],user:[.15,1],pdb:[.85,1]};
const ZONES=[];
const ALL=[['user','chk'],['chk','pay'],['pay','pdb'],['chk','col'],['pay','col'],['col','logs'],['col','dash'],['col','trc'],['dash','oncall']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const SHOW=['user','chk','pay','pdb','col','logs','dash','trc'],SHOW2=[...SHOW,'oncall'];
const STEPS=[
{t:'밖에서 안을 들여다본다',te:'Seeing inside from the outside',se:'Services emit logs, metrics and traces; a collector ships them to tools where we can ask questions.',s:'서비스는 로그·메트릭·트레이스를 내보내고, 수집기가 이를 모아 저장소와 화면으로 보낸다.',show:SHOW,e:act(['user','chk'],['chk','pay'],['chk','col'],['pay','col'],['col','logs'],['col','dash'],['col','trc']),m:['서비스 → 수집기','—','로그 · 메트릭 · 트레이스','비행기 계기판과 블랙박스'],
 x:'금요일 밤, 고객센터에 "결제 버튼을 누르면 한참 돌기만 한다"는 문의가 들어오기 시작합니다. 서버 안을 직접 들여다볼 수는 없으니, 서비스가 밖으로 내보내는 신호만 보고 무슨 일인지 알아내야 합니다. 이렇게 밖으로 나온 신호만으로 안의 상태를 알아낼 수 있는 정도를 관측성(observability)이라고 합니다. 신호는 크게 세 가지로, 일어난 일을 글로 남긴 로그, 숫자로 센 메트릭, 요청 하나의 여정을 그린 트레이스입니다. 각 서비스는 OpenTelemetry 같은 표준 도구로 신호를 수집기에 보내고, 수집기가 이를 알맞은 저장소로 나눠 보냅니다.',
 k:'모니터링이 "서버가 살아 있나?"처럼 미리 정한 질문에 답한다면, 관측성은 "왜 카드 결제만 느리지?"처럼 처음 보는 질문에도 답할 수 있게 해 줍니다.',
 ps:{user:'"checkout is slow"',col:'3 kinds of signals'},
 f:[['user','chk','Pay'],['chk','pay','Charge'],{n:['user','Spinning…']},{p:[['chk','col','signals','beat'],['pay','col','signals','beat']]},{p:[['col','logs','logs'],['col','dash','metrics'],['col','trc','traces']]}]},
{t:'로그: 무슨 일이 있었나',te:'Logs: events with context',se:'A log line records one event with its context: time, level, service, request ID and details.',s:'로그 한 줄은 사건 하나를 맥락과 함께 남긴다. 시각, 수준, 서비스, 요청 번호, 세부 내용.',show:SHOW,e:act(['pay','col'],['col','logs']),m:['로그 저장소','검색 수 초','오류 312건 / 10분','항해 일지'],
 x:'로그는 프로그램이 "이런 일이 있었다"고 남기는 기록입니다. "결제 실패"라고만 쓰면 쓸모가 적고, {"time": "21:14:03", "level": "ERROR", "service": "payment", "request_id": "a7f3", "order": 1042, "ms": 2000}처럼 맥락을 키와 값으로 남겨야 나중에 조건으로 걸러 찾을 수 있습니다. 이렇게 남긴 것을 구조화 로그(structured log)라고 합니다. 로그 저장소에서 level=ERROR AND service=payment로 검색하면 지난 10분간의 오류 312건이 바로 보입니다. 하루 로그가 수억 줄이 되기도 해서, 보통 14일 정도만 보관하고 성공한 요청의 자세한 로그는 일부만 남깁니다.',
 k:'로그에는 비밀번호나 카드 번호 같은 민감한 정보를 절대 남기지 않습니다. 요청 번호(request_id)를 꼭 넣어 두면 여러 서비스의 로그를 한 줄로 이을 수 있습니다.',
 ps:{pay:'ERROR · a7f3',logs:'312 errors · 10 min'},
 f:[{n:['pay','Card API timeout']},['pay','col','{level: ERROR, id: a7f3}','push'],['col','logs','log line'],{n:['logs','level=ERROR service=pay']},{n:['logs','312 hits · 10 min']}]},
{t:'메트릭: 숫자로 본 흐름',te:'Metrics: counters and percentiles',se:'Metrics count things over time: requests per second, error rate, and latency percentiles such as p50 and p99.',s:'메트릭은 시간에 따른 숫자다. 초당 요청 수, 오류율, p50·p99 같은 응답 시간 백분위.',show:SHOW,e:act(['chk','col'],['pay','col'],['col','dash']),m:['메트릭 대시보드','10초마다 갱신','p50 120 ms · p99 1.8초','자동차 계기판'],
 x:'메트릭은 10초마다 "결제 요청 1,200건/초, 오류 0.4%"처럼 숫자를 세어 남깁니다. 사건마다 한 줄씩 남기는 로그와 달리 숫자 몇 개만 저장하므로 싸고 빠르며, 몇 달 치를 그래프로 그려도 부담이 없습니다. 응답 시간은 평균보다 백분위로 봐야 합니다. 요청 100개 중 99개가 0.1초, 1개가 10초라면 평균은 약 0.2초로 멀쩡해 보이지만, p99(100명 중 가장 느린 1명이 겪는 시간)는 10초이고 그 손님은 떠납니다. 지금 대시보드에는 p50 120 ms, p99 1.8초가 보입니다.',
 k:'흔히 RED로 기억합니다. 초당 요청 수(Rate), 오류율(Errors), 응답 시간(Duration). 서비스마다 이 셋만 그려 두어도 대부분의 문제가 먼저 숫자로 드러납니다.',
 ps:{dash:'p50 120 ms · p99 1.8 s',chk:'1,200 req/s'},
 f:[{p:[['chk','col','requests +1','beat'],['pay','col','latency 1.7 s','beat']]},['col','dash','every 10 s'],{n:['dash','1,200 req/s']},{n:['dash','Errors 0.4%']},{n:['dash','p50 120 ms · p99 1.8 s']}]},
{t:'증상에 경보를 건다',te:'Alert on symptoms, against an SLO',se:'The goal is 99% of checkouts under 1 s; when p99 stays above it for 5 minutes, the on-call phone rings.',s:'목표는 "결제 99%가 1초 안에". p99가 5분 넘게 이를 넘으면 당직자의 휴대폰이 울린다.',show:SHOW2,e:act(['col','dash'],['dash','oncall']),m:['대시보드 → 당직자','5분 지속 뒤 경보','SLO: 99%가 1초 안','화재 경보기'],
 x:'팀은 "30일 동안 결제 요청의 99%가 1초 안에 끝난다"는 목표를 정해 두었습니다. 이것을 SLO(Service Level Objective)라고 하고, 나머지 1%는 써도 되는 실패 예산(error budget)입니다. 경보는 CPU 90%처럼 원인일 수도 있는 숫자가 아니라, 손님이 실제로 겪는 증상에 겁니다. CPU가 높아도 손님이 빠르게 결제하고 있다면 새벽에 사람을 깨울 이유가 없기 때문입니다. 21시 14분, p99가 5분 넘게 1.8초로 목표를 넘자 경보 시스템이 당직 엔지니어의 휴대폰을 울립니다.',
 k:'경보가 너무 자주 울리면 사람들은 결국 무시하게 됩니다. "지금 손님이 불편을 겪고 있고, 사람이 손을 써야 하는가"에 해당하는 경보만 휴대폰을 울리게 합니다.',
 ps:{dash:'p99 1.8 s > SLO 1 s',oncall:'paged 21:14'},
 f:[{n:['dash','SLO: 99% < 1 s']},{n:['dash','p99 1.8 s for 5 min']},['dash','oncall','PAGE: checkout slow','push'],{n:['oncall','21:14 · Acknowledged']}]},
{t:'트레이스: 요청 하나의 여정',te:'Traces: one request across services',se:'A trace ID travels with the request; each service records a span, and together they show where the time went.',s:'요청에 붙은 트레이스 번호가 서비스를 따라가고, 서비스마다 구간(span)을 남겨 시간이 어디서 쓰였는지 보여 준다.',show:SHOW,e:act(['user','chk'],['chk','pay'],['pay','pdb'],['chk','col'],['pay','col'],['col','trc']),m:['트레이스','1.9초 중 DB 1.65초','구간 3개','택배 배송 조회'],
 x:'메트릭은 "느리다"는 것을, 트레이스는 "어디서 느린지"를 알려 줍니다. 결제 화면 서비스는 요청을 받을 때 a7f3 같은 트레이스 번호를 만들고, 결제 서비스를 부를 때 이 번호를 traceparent라는 HTTP 머리말에 실어 보냅니다. 각 서비스는 일을 시작하고 끝낸 시각을 구간(span)으로 기록해 같은 번호와 함께 보내고, 트레이스 화면은 이를 폭포 모양의 막대로 그려 줍니다. 그림을 보면 전체 1.9초 중 결제 서비스가 1.75초를 쓰고, 그 안에서 결제 DB 질의 하나가 1.65초를 차지합니다. 범위가 서비스 하나에서 질의 하나로 좁혀졌습니다.',
 k:'모든 요청을 추적하면 데이터가 너무 많아서, 보통 일부(예: 1%)만 남기되 느리거나 실패한 요청은 꼭 남기도록 설정합니다.',
 ps:{trc:'trace a7f3 · 1.9 s',pay:'span 1.75 s',pdb:'query 1.65 s'},
 f:[['user','chk','Pay · trace a7f3'],['chk','pay','traceparent: a7f3','push'],['pay','pdb','SELECT … (1.65 s)'],['pdb','pay','Rows','ack'],{p:[['chk','col','span 1.9 s','beat'],['pay','col','span 1.75 s','beat']]},['col','trc','Trace a7f3'],{n:['trc','DB span: 1.65 s']}]},
{t:'세 신호를 이어 원인을 찾는다',te:'Connect the signals to find the cause',se:'The trace points to one slow query, and its logs show 2 million rows scanned since yesterday\'s deploy.',s:'트레이스가 느린 질의 하나를 가리키고, 같은 번호의 로그가 어제 배포 뒤 200만 줄을 훑고 있음을 보여 준다.',show:SHOW,e:act(['col','dash'],['col','trc'],['col','logs'],['pay','pdb']),m:['대시보드 → 트레이스 → 로그','약 10분','원인: 인덱스 삭제','증거를 잇는 탐정'],
 x:'당직자는 대시보드의 p99 그래프에서 튀어 오른 지점을 눌러, 그 시각의 느린 요청인 트레이스 a7f3으로 바로 넘어갑니다. 트레이스에서 가장 긴 구간은 결제 DB의 SELECT … WHERE card_id = ? 질의였습니다. 이번에는 같은 트레이스 번호로 로그를 검색하자 "rows_scanned=2,000,000"이라는 줄이 나옵니다. 배포 기록을 보니 어제 저녁 v3.4 배포에 card_id 인덱스를 지우는 변경이 섞여 들어갔습니다. 메트릭으로 증상을, 트레이스로 위치를, 로그로 이유를 찾은 것입니다.',
 k:'세 신호가 트레이스 번호와 시각으로 서로 연결되어 있다는 것이 관측성의 힘입니다. 따로 노는 세 도구였다면 같은 일을 하는 데 몇 시간이 걸렸을 것입니다.',
 ps:{trc:'slowest: DB query',logs:'2M rows scanned',pdb:'index missing · v3.4'},
 f:[{n:['dash','Spike at 21:09']},['dash','col','Example: a7f3'],['col','trc','Open a7f3'],{n:['trc','Slowest: DB query']},['trc','col','Logs for a7f3?'],['col','logs','trace_id=a7f3'],{n:['logs','rows_scanned=2,000,000']},{n:['pdb','Index dropped in v3.4']}]},
{t:'고치고, 숫자로 확인한다',te:'Fix it, then watch the numbers recover',se:'After the index is restored, p99 drops from 1.8 s to 240 ms and the alert clears by itself.',s:'인덱스를 되살리자 p99가 1.8초에서 240 ms로 떨어지고, 경보는 저절로 풀린다.',show:SHOW2,e:act(['pay','pdb'],['user','chk'],['chk','pay'],['col','dash'],['dash','oncall']),m:['대시보드','약 5분 만에 회복','p99 240 ms','열이 내린 체온계'],
 x:'팀은 card_id 인덱스를 다시 만들고, 몇 분 뒤 그 질의는 1.65초에서 3 ms로 빨라집니다. 대시보드의 p99는 1.8초에서 240 ms로 내려가고, 목표 아래로 돌아오자 경보도 저절로 "해결됨"으로 바뀝니다. 고쳤다고 바로 끝내지 않고, 숫자가 실제로 회복되는 것을 확인한 뒤에야 마무리합니다. 다음 날에는 누구도 탓하지 않는 사후 검토(postmortem)를 쓰고, 인덱스 삭제를 배포 전에 잡아내는 검사와 "느린 DB 질의" 패널을 새로 더합니다. 이번 장애로 이번 달 실패 예산의 약 30%를 썼다는 것도 기록합니다.',
 k:'관측성은 장애가 난 뒤에 붙이는 것이 아니라 코드를 쓸 때 함께 심는 것입니다. 오늘 장애에서 떠올린 질문은 다음 대시보드와 경보로 남깁니다.',
 ps:{dash:'p99 240 ms · OK',pdb:'index scan · 3 ms',oncall:'alert resolved'},
 f:[['pay','pdb','CREATE INDEX card_id','push'],{n:['pdb','Query 3 ms']},['user','chk','Pay'],['chk','pay','Charge'],['pay','chk','OK · 0.2 s','ack'],['col','dash','p99 240 ms'],{n:['dash','Back under SLO']},['dash','oncall','RESOLVED','ack']]}];
""" + SPACE + r"""
const MLAB=['지금 보는 곳','걸리는 시간','신호','비유'];
"""

out.update({
    "apis": lesson(TPL, title="REST, RPC, GraphQL", h1="프로그램은 서로 어떻게 대화할까",
                   lead="앱과 서버, 서버와 서버는 API라는 약속으로 대화합니다. REST의 주소와 동사, 상태 코드, gRPC, GraphQL, 버전 관리를 7단계로 따라가 보세요.",
                   aria="API 방식 비교 구성도", note="시간과 크기는 설명을 위한 대략값입니다.",
                   rtitle="REST, RPC &amp; GraphQL", data=APIS),
    "pubsub": lesson(TPL, title="Pub/Sub과 이벤트", h1="한 번 알리면 모두가 듣는다",
                     lead="주문 하나가 들어오면 메일, 포인트, 분석 서비스가 함께 움직입니다. 토픽과 구독, 큐와의 차이, 파티션 순서, 오프셋과 재처리를 7단계로 따라가 보세요.",
                     aria="Pub/Sub 이벤트 흐름도", note="개수와 시간은 설명을 위한 대략값입니다.",
                     rtitle="Pub/Sub &amp; Events", data=PUBSUB),
    "microservices": lesson(TPL, title="모놀리스와 마이크로서비스", h1="앱을 나누면 무엇이 달라질까",
                            lead="한 덩어리 앱은 단순하지만 커지면 무거워집니다. 서비스 나누기, API 게이트웨이, 서비스 디스커버리, 따로 배포하기와 그 대가를 7단계로 따라가 보세요.",
                            aria="모놀리스와 마이크로서비스 구성도", note="숫자는 설명을 위한 예시입니다.",
                            rtitle="Monolith vs Microservices", data=MICRO),
    "observability": lesson(TPL, title="관측성: 로그·메트릭·트레이스", h1="느려진 결제, 범인을 찾아라",
                            lead="서버 안은 볼 수 없지만, 서버가 내보내는 신호는 볼 수 있습니다. 로그, 메트릭, 경보, 트레이스로 느린 결제의 원인을 찾는 과정을 7단계로 따라가 보세요.",
                            aria="관측성 구성도", note="시간과 수치는 설명을 위한 예시입니다.",
                            rtitle="Observability", data=OBS),
})
