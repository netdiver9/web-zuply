"""One-page composition guides: a grid of cards, each a red-line diagram next to an illustrated example.
Usage (zuply folder): python3 learn-src/builder/build_guides.py
Writes public/learn/<id>/index.html for every guide in GUIDES.
Add ?slide=0 … ?slide=4 to the URL for the Instagram carousel slides (screenshot each at 1080 x 1350)."""
import json, subprocess
from pathlib import Path

# ---------------------------------------------------------------- the cards
# Each card: t title, s tip (one line), p picture options, m marks for the diagram.
# Picture (60 x 90, portrait): bg 'wall'|'park'|'sea'|'beach'|'city'|'room'|'trees' · sky 'day'|'sunset'|'pale' · hz horizon y
#   ppl [{x, fy, k, c shirt, hair, back, sd silhouette 0..1, gz gaze, seat, blur, smile}] · hold [i, j] hands joined
#   road (boardwalk to vx, hz) · door arch · stairs · puddle reflection · rows (repeating trees) · bench · fg flowers · hands close-up
#   grid (thirds) · bb background blur
# Marks (SECTIONS): ['thirds'] ['cross',x,y] ['h',y] ['v',x] ['line',x1,y1,x2,y2] ['arrow',x1,y1,x2,y2] ['both',x1,y1,x2,y2] ['rect',x,y,w,h] ['dot',x,y] ['ring',x,y,r]
A = '#e9845a'   # person 1 shirt
B = '#3c82e0'   # person 2 shirt
HA, HB = '#5a3a24', '#2a1d14'

DUO = [
 dict(t='어깨 나란히', s='가운데에 나란히. 어깨를 붙이고 같은 높이로.', p=dict(bg='wall', ppl=[dict(x=24, fy=86, k=1.45, c=A, hair=HA, smile=1), dict(x=37, fy=86, k=1.55, c=B, hair=HB, smile=1)]), m=[['v', 30], ['h', 45]]),
 dict(t='둘을 한쪽 1/3에', s='둘을 한 덩어리로 보고 1/3 선에. 나머지는 장소가 말한다.', p=dict(bg='park', hz=48, ppl=[dict(x=38, fy=80, k=1.05, c=A, hair=HA), dict(x=47, fy=80, k=1.1, c=B, hair=HB)]), m=[['thirds'], ['dot', 42, 30]]),
 dict(t='앞뒤로 비켜서기', s='한 명은 앞, 한 명은 반걸음 뒤. 초점은 앞사람.', p=dict(bg='park', hz=40, bb=1, ppl=[dict(x=40, fy=80, k=1.1, c=B, hair=HB, blur=1.1), dict(x=22, fy=94, k=1.7, c=A, hair=HA, smile=1)]), m=[['arrow', 22, 70, 38, 38]]),
 dict(t='마주 보기', s='서로를 보면 이야기가 생긴다. 가슴 위로 가까이.', p=dict(bg='park', hz=40, bb=1.4, ppl=[dict(x=17, fy=112, k=2.3, c=A, hair=HA, gz=1, smile=1), dict(x=44, fy=112, k=2.4, c=B, hair=HB, gz=-1, smile=1)]), m=[['both', 21, 38, 39, 38]]),
 dict(t='같은 곳 바라보기', s='둘 다 한쪽을 보고, 그 앞에 여백을 남긴다.', p=dict(bg='sea', hz=46, ppl=[dict(x=38, fy=86, k=1.25, c=A, hair=HA, gz=-1), dict(x=48, fy=86, k=1.32, c=B, hair=HB, gz=-1)]), m=[['arrow', 34, 42, 8, 42], ['arrow', 44, 48, 18, 48]]),
 dict(t='손잡고 걸어오기', s='카메라 쪽으로 천천히 걸어오게 하고 연사로.', p=dict(bg='trees', hz=40, road=1, vx=30, ppl=[dict(x=24, fy=84, k=1.3, c=A, hair=HA, smile=1), dict(x=37, fy=84, k=1.38, c=B, hair=HB, smile=1)], hold=[0, 1]), m=[['arrow', 30, 40, 30, 70], ['line', 24, 62, 37, 62]]),
 dict(t='뒷모습과 큰 풍경', s='뒷모습을 작게, 풍경은 크게. 하늘에 여백을.', p=dict(bg='beach', hz=58, ppl=[dict(x=27, fy=82, k=.72, c=A, hair=HA, back=1), dict(x=33, fy=82, k=.76, c=B, hair=HB, back=1)], hold=[0, 1]), m=[['h', 58], ['rect', 19, 52, 22, 32]]),
 dict(t='문 안의 두 사람', s='문, 아치, 터널을 액자로. 둘은 그 안 가운데.', p=dict(bg='park', hz=56, door=1, ppl=[dict(x=26, fy=80, k=.95, c=A, hair=HA), dict(x=34, fy=80, k=1, c=B, hair=HB)]), m=[['rect', 11, 14, 38, 74]]),
 dict(t='길 끝의 두 사람', s='길이 모이는 곳에 둘을 세우면 시선이 따라간다.', p=dict(bg='trees', hz=46, road=1, vx=30, ppl=[dict(x=27, fy=56, k=.45, c=A, hair=HA), dict(x=32, fy=56, k=.47, c=B, hair=HB)]), m=[['line', 4, 90, 28, 48], ['line', 56, 90, 32, 48]]),
 dict(t='앉고 서기', s='한 명은 앉고 한 명은 서서 머리 높이를 다르게.', p=dict(bg='park', hz=44, bench=1, ppl=[dict(x=24, fy=78, k=1.2, c=A, hair=HA, seat=1, smile=1), dict(x=39, fy=84, k=1.4, c=B, hair=HB, gz=-1)]), m=[['line', 22, 52, 39, 34], ['dot', 22, 52], ['dot', 39, 34]]),
 dict(t='노을 실루엣', s='해를 둘 뒤에 두고 하늘에 밝기를 맞춘다.', p=dict(bg='beach', sky='sunset', hz=62, ppl=[dict(x=23, fy=86, k=1.5, sd=1, gz=1), dict(x=37, fy=86, k=1.6, sd=1, gz=-1)]), m=[['ring', 30, 52, 8], ['h', 62]]),
 dict(t='셀카는 살짝 위에서', s='팔을 눈높이보다 조금 위로 뻗고, 얼굴을 맞대 화면을 채운다.', p=dict(bg='park', hz=36, bb=1.2, ppl=[dict(x=20, fy=118, k=2.4, c=A, hair=HA, gz=.4, smile=1), dict(x=41, fy=116, k=2.4, c=B, hair=HB, gz=-.4, smile=1)]), m=[['arrow', 30, 4, 30, 30], ['line', 12, 42, 48, 40]]),
]

BASIC = [
 dict(t='삼분할', s='피사체를 1/3 선이나 교차점에. 가운데는 피한다.', p=dict(bg='park', hz=56, ppl=[dict(x=40, fy=78, k=1.3, c=B, hair=HB, gz=-1)]), m=[['thirds'], ['dot', 40, 30], ['arrow', 34, 38, 8, 38]]),
 dict(t='가운데 대칭', s='대칭이 멋진 곳은 일부러 정가운데에.', p=dict(bg='room', door=1, ppl=[dict(x=30, fy=80, k=1, c=A, hair=HA)]), m=[['v', 30], ['cross', 30, 46]]),
 dict(t='수평선 1/3', s='수평선은 반듯하게, 위나 아래 1/3 선에.', p=dict(bg='sea', hz=60, ppl=[]), m=[['h', 60], ['h', 30]]),
 dict(t='대각선', s='계단, 난간, 지붕선을 비스듬히 넣으면 움직임이 생긴다.', p=dict(bg='city', stairs=1, ppl=[dict(x=36, fy=80, k=1.55, c=A, hair=HA)]), m=[['line', 4, 88, 56, 22]]),
 dict(t='리딩 라인', s='길과 난간이 피사체로 모이게 선다.', p=dict(bg='trees', hz=42, road=1, vx=30, ppl=[dict(x=30, fy=52, k=.45, c=B, hair=HB)]), m=[['line', 4, 90, 29, 44], ['line', 56, 90, 31, 44]]),
 dict(t='액자 구도', s='문, 창, 나뭇가지 사이로 찍어 테두리를 만든다.', p=dict(bg='park', hz=56, door=1, ppl=[dict(x=30, fy=80, k=1, c=B, hair=HB)]), m=[['rect', 11, 14, 38, 74]]),
 dict(t='큰 여백', s='작은 피사체와 넓은 빈 공간. 하늘이나 벽을 크게.', p=dict(bg='beach', sky='pale', hz=74, ppl=[dict(x=47, fy=86, k=.55, c=A, hair=HA)]), m=[['rect', 4, 4, 52, 62], ['dot', 47, 70]]),
 dict(t='반영', s='물웅덩이나 유리에 비친 모습을 아래에 함께.', p=dict(bg='city', hz=50, puddle=1, ppl=[dict(x=30, fy=50, k=1, c=B, hair=HB)]), m=[['h', 50], ['both', 30, 20, 30, 80]]),
 dict(t='반복과 패턴', s='같은 모양이 줄지어 있으면 리듬이 생긴다. 하나만 다르게.', p=dict(bg='park', hz=60, rows=1, ppl=[dict(x=46, fy=86, k=1.45, c='#e5484d', hair=HA)]), m=[['v', 8], ['v', 18], ['v', 28], ['ring', 46, 42, 9]]),
 dict(t='전경 넣기', s='앞에 꽃이나 잎을 걸쳐 깊이를 만든다.', p=dict(bg='park', hz=48, fg=1, ppl=[dict(x=34, fy=84, k=1.5, c=A, hair=HA)]), m=[['rect', 2, 60, 24, 28], ['dot', 34, 37]]),
 dict(t='낮은 앵글', s='무릎을 굽혀 올려 찍으면 길어 보이고 배경이 하늘이 된다.', p=dict(bg='park', hz=82, low=1, ppl=[dict(x=30, fy=90, k=2, c=B, hair=HB)]), m=[['arrow', 10, 86, 24, 50]]),
 dict(t='위에서 내려 찍기', s='책상 위 물건과 음식은 바로 위에서 가지런히.', p=dict(top=1), m=[['thirds']]),
]

# ---------------------------------------------------------------- what each guide shows
# Sections of 3 cards. Card: n = photo / fallback picture number, t title, s tip, lens, ht camera height,
# m guide marks drawn on top of the photo (same 60 x 90 coordinates as the photo).
SECTIONS = {
 'duo-guide': [
  ('거리', 'Distance', '둘 사이의 거리와 눈길이 관계를 말한다.', [
   dict(n=1, t='딱 붙어 나란히', s='어깨를 맞대고 머리 높이를 비슷하게. 배경은 단순한 벽이 좋다.', lens='1배', ht='가슴 높이', m=[['v', 29], ['line', 24, 24, 33, 16], ['dot', 24, 24], ['dot', 33, 16]]),
   dict(n=3, t='한 걸음 앞뒤로', s='한 명은 카메라 쪽으로 한 걸음. 초점은 앞사람 눈에.', lens='2배 · 인물 모드', ht='눈높이', m=[['arrow', 23, 30, 37, 22], ['ring', 23, 27, 6]]),
   dict(n=12, t='얼굴 맞대고 셀카', s='팔을 눈보다 조금 높이 들고, 볼을 붙여 화면을 채운다.', lens='전면 카메라', ht='눈보다 위', m=[['arrow', 31, 2, 31, 12], ['line', 20, 37, 43, 20], ['dot', 20, 37], ['dot', 43, 20]]),
   dict(n=4, t='눈 맞추기', s='서로를 보게 하고 가슴 위로 가까이. 웃음이 터질 때 연사.', lens='2배', ht='눈높이', m=[['both', 19, 33, 39, 26]]),
  ]),
  ('시선과 움직임', 'Gaze & Motion', '어디를 보고 어떻게 움직이느냐가 이야기를 만든다.', [
   dict(n=5, t='같은 풍경 보기', s='둘이 같은 쪽을 보고, 그 방향에 여백을 남긴다.', lens='1배', ht='가슴 높이', m=[['thirds'], ['arrow', 30, 26, 6, 26]]),
   dict(n=10, t='앉아서 올려다보기', s='한 명은 앉고 한 명은 서서 눈높이를 엇갈리게.', lens='1배', ht='허리 높이', m=[['line', 22, 35, 37, 12], ['dot', 22, 35], ['dot', 37, 12]]),
   dict(n=6, t='걸어오는 순간', s='손잡고 천천히 걸어오게 하고, 셔터를 길게 눌러 연사.', lens='2배', ht='가슴 높이', m=[['arrow', 30, 58, 30, 86], ['line', 18, 50, 42, 50]]),
   dict(n=7, t='등 돌린 두 사람', s='뒷모습은 작게, 하늘은 크게. 표정 대신 분위기를 담는다.', lens='0.5배', ht='가슴 높이', m=[['h', 58], ['rect', 18, 44, 26, 42]]),
  ]),
  ('장소와 빛', 'Place & Light', '장소를 액자처럼, 길잡이처럼 쓰고 빛으로 분위기를 더한다.', [
   dict(n=2, t='넓은 잔디 위 둘', s='둘을 1/3 선에 세우고 나머지는 풍경에 맡긴다.', lens='1배', ht='가슴 높이', m=[['thirds'], ['ring', 46, 30, 9]]),
   dict(n=8, t='아치 속 두 사람', s='문이나 아치 밖에서 찍어 둘레를 액자로 만든다.', lens='1배', ht='가슴 높이', m=[['rect', 9, 8, 44, 80]]),
   dict(n=9, t='가로수길 끝', s='길이 모이는 곳에 둘을 세우면 시선이 따라간다.', lens='2배', ht='허리 높이', m=[['line', 3, 90, 30, 40], ['line', 57, 90, 30, 40], ['dot', 30, 40]]),
   dict(n=11, t='노을 그림자', s='해를 둘 사이에 두고, 하늘을 눌러 밝기를 맞춘다.', lens='1배', ht='허리 높이', m=[['ring', 30, 66, 5], ['h', 62], ['both', 24, 28, 34, 24]]),
  ]),
 ],
 'composition-guide': [
  ('어디에 둘까', 'Placement', '피사체의 자리와 색만 바꿔도 사진이 달라진다.', [
   dict(n=1, t='1/3 지점에 서기', s='격자를 켜고 얼굴을 교차점 가까이. 보는 쪽에 여백.', lens='1배', ht='눈높이', m=[['thirds'], ['dot', 42, 29], ['arrow', 36, 34, 10, 34]]),
   dict(n=2, t='정가운데 대칭', s='좌우가 같은 곳은 일부러 한가운데에.', lens='1배', ht='가슴 높이', m=[['v', 30], ['cross', 30, 40]]),
   dict(n=7, t='텅 빈 여백', s='피사체는 작게, 빈 하늘이나 벽을 크게.', lens='1배', ht='눈높이', m=[['rect', 4, 4, 52, 56], ['dot', 49, 68]]),
   dict(n=9, t='하나만 다른 색', s='반복되는 모양 속에 하나만 다르게 두면 눈에 띈다.', lens='1배', ht='가슴 높이', m=[['v', 6], ['v', 14], ['v', 24], ['ring', 40, 32, 10]]),
  ]),
  ('선과 테두리', 'Lines & Frames', '화면 속 선과 테두리가 시선을 끌고 간다.', [
   dict(n=3, t='수평선 낮게', s='수평선을 반듯하게, 아래 1/3에. 하늘이 주인공.', lens='1배', ht='눈높이', m=[['h', 62], ['h', 30]]),
   dict(n=4, t='계단 대각선', s='계단과 난간을 비스듬히 넣어 움직임을 만든다.', lens='0.5배', ht='허리 높이', m=[['line', 2, 83, 58, 10]]),
   dict(n=5, t='길이 모이는 곳', s='길 가운데 서서, 선이 모이는 끝에 피사체를.', lens='2배', ht='가슴 높이', m=[['line', 2, 90, 29, 46], ['line', 58, 90, 31, 46], ['dot', 29, 52]]),
   dict(n=6, t='아치 너머로', s='어두운 문이나 아치를 테두리로, 밝은 곳의 피사체를.', lens='1배', ht='가슴 높이', m=[['rect', 12, 10, 36, 80]]),
  ]),
  ('겹침과 시점', 'Layers & Viewpoint', '앞뒤를 겹치고 높이를 바꾸면 새 장면이 된다.', [
   dict(n=10, t='꽃 사이로', s='렌즈 앞에 꽃을 바짝 대고 피사체에 초점.', lens='2배', ht='허리 높이', m=[['rect', 1, 44, 26, 45], ['dot', 37, 18]]),
   dict(n=8, t='물웅덩이 반영', s='폰을 물 가까이 낮춰 위아래를 함께 담는다.', lens='0.5배', ht='바닥 가까이', m=[['h', 45], ['both', 29, 8, 29, 82]]),
   dict(n=11, t='무릎 높이에서', s='무릎을 굽혀 올려 찍으면 길어 보이고 하늘이 배경.', lens='0.5배', ht='무릎 높이', m=[['arrow', 8, 86, 24, 50]]),
   dict(n=12, t='바로 위에서', s='책상 위는 수직으로 내려 찍고 가지런히.', lens='1배', ht='머리 위', m=[['thirds'], ['ring', 28, 47, 14]]),
  ]),
 ],
}

GUIDES = {
    'duo-guide': dict(title='둘이 함께 찍는 12장면', en='12 Shots for Two', cards=DUO,
                      lead='거리, 시선과 움직임, 장소와 빛. 세 가지만 바꿔도 커플, 친구, 가족 사진이 달라집니다.'),
    'composition-guide': dict(title='한 장으로 보는 구도 12', en='12 Ways to Frame a Shot', cards=BASIC,
                              lead='어디에 둘까, 선과 테두리, 겹침과 시점. 사람·풍경·사물 어디에나 쓰는 구도 12가지.'),
}

JS = r"""
// 사진 보호: 우클릭 저장·드래그·길게 눌러 저장을 막는다 (캡처까지 막을 수는 없어 사진에 워터마크를 새겨 둔다)
document.addEventListener('contextmenu',e=>{if(e.target.closest&&e.target.closest('.ph'))e.preventDefault()});
document.addEventListener('dragstart',e=>{if(e.target.closest&&e.target.closest('.ph'))e.preventDefault()});
const R=v=>(+v).toFixed(1);
// a person, feet at (0,0), about 36 units tall at k=1
function PER(p){const g=(p.gz||0)*1.3,c=p.c||'#3c82e0',hair=p.hair||'#3a2a20',BODY='M-8 0V-19Q-8 -25 0 -25Q8 -25 8 -19V0Z';
 let h;
 if(p.sd)h=`<path d="${BODY}" fill="#1a1420"/><rect x="-1.6" y="-28" width="3.2" height="4" fill="#1a1420"/><circle cy="-31" r="4.4" fill="#1a1420"/>`;
 else if(p.back)h=`<path d="${BODY}" fill="${c}"/><path d="M0 -25Q8 -25 8 -19V0H0Z" fill="#000" opacity=".18"/><rect x="-1.6" y="-28" width="3.2" height="4" fill="#e7b088"/><circle cy="-31" r="4.4" fill="${hair}"/>`;
 else{h=`<path d="${BODY}" fill="${c}"/><path d="M0 -25Q8 -25 8 -19V0H0Z" fill="#000" opacity=".18"/><rect x="-1.6" y="-28" width="3.2" height="4" fill="#e7b088"/><circle cy="-31" r="4.3" fill="#f2c39b"/>`+
  `<path d="M-4.4 -31.4Q-4.6 -36.2 0 -36.2Q4.6 -36.2 4.4 -31.4Q2 -33.8 -4.4 -31.4Z" fill="${hair}"/><circle cx="${R(-1.6+g)}" cy="-30.4" r=".55" fill="#1b2a22"/><circle cx="${R(1.6+g)}" cy="-30.4" r=".55" fill="#1b2a22"/>`+
  (p.smile?`<path d="M${R(-1.5+g)} -28.8Q${R(g)} -27.1 ${R(1.5+g)} -28.8Z" fill="#a65a3a"/>`:`<path d="M${R(-1.1+g)} -28.6Q${R(g)} -27.9 ${R(1.1+g)} -28.6" stroke="#a65a3a" stroke-width=".5" fill="none"/>`)}
 const sy=p.seat?.72:1;return `<g transform="translate(${R(p.x)} ${R(p.fy)}) scale(${R(p.k)} ${R(p.k*sy)})">${h}</g>`}
function PIC(o,uid){let d='',n=0;const blur=(v,c)=>{if(!v)return c;const id=uid+'b'+(n++);d+=`<filter id="${id}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="${v}"/></filter>`;return `<g filter="url(#${id})">${c}</g>`};
 const hz=o.hz??50;let L='',M='',F='';
 if(o.hands){L=`<rect width="60" height="90" fill="#efe2cf"/><rect y="58" width="60" height="32" fill="#c99a68"/>`;
  M=`<path d="M-4 48Q14 40 26 44L34 47Q38 50 34 53L22 56Q8 60 -4 60Z" fill="#f2c39b" stroke="#c98d68" stroke-width=".6"/><path d="M64 40Q46 36 34 41L27 45Q24 48 28 51L38 53Q52 56 64 54Z" fill="#e7b088" stroke="#b97a55" stroke-width=".6"/>`+
   `<path d="M26 44q3 -2 6 0M28 49q3 -2 6 0" stroke="#c98d68" stroke-width=".5" fill="none"/><circle cx="31" cy="46.6" r="1.6" fill="none" stroke="#f5c542" stroke-width=".9"/><path d="M-4 46Q8 42 14 44V60H-4Z" fill="${'#e9845a'}"/><path d="M64 38Q56 37 50 38V56H64Z" fill="${'#3c82e0'}"/>`;
  return `<defs>${d}</defs>${L}${M}`}
 if(o.top){L=`<rect width="60" height="90" fill="#d9c7ad"/>`+[14,32,50,68].map(y=>`<path d="M0 ${y}H60" stroke="#cbb595" stroke-width=".7"/>`).join('');
  M=`<circle cx="30" cy="46" r="15" fill="#fff" stroke="#ddd" stroke-width=".5"/><circle cx="30" cy="46" r="9" fill="#eba63a"/><circle cx="27" cy="43" r="1.6" fill="#d23a2e"/><circle cx="33" cy="48" r="1.6" fill="#d23a2e"/><path d="M30 40q3 -3 5 0q-3 2 -5 0z" fill="#3e9a4f"/>`+
   `<circle cx="47" cy="18" r="6.5" fill="#fff"/><circle cx="47" cy="18" r="4.4" fill="#8a5a36"/><path d="M10 30V64" stroke="#c4ccd2" stroke-width="1.4" stroke-linecap="round"/><rect x="8" y="72" width="16" height="11" rx="1" fill="#f8f6f0" transform="rotate(-8 16 77)"/><circle cx="48" cy="76" r="4" fill="#ff8fa3"/><circle cx="48" cy="76" r="1.3" fill="#ffd34d"/>`;
  return `<defs>${d}</defs>${L}${M}`}
 const S={day:['#79bbf0','#d6eeff'],sunset:['#5e5aa8','#ffb36b'],pale:['#dceaf4','#f6f9fb']}[o.sky||'day'];
 d+=`<linearGradient id="${uid}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${S[0]}"/><stop offset="1" stop-color="${S[1]}"/></linearGradient>`;
 if(o.bg==='wall'||o.bg==='room')L=`<rect width="60" height="90" fill="${o.bg==='wall'?'#ece4d8':'#e3dccf'}"/><rect y="${o.bg==='wall'?84:82}" width="60" height="10" fill="#cfc4b4"/>`;
 else{L=`<rect width="60" height="${hz}" fill="url(#${uid}s)"/>`;
  if(o.sky==='sunset')L+=`<circle cx="30" cy="${hz-10}" r="7" fill="#ff8a3d"/><circle cx="30" cy="${hz-10}" r="11" fill="#ffb36b" opacity=".35"/>`;
  else if(o.sky!=='pale')L+=`<circle cx="48" cy="12" r="3.6" fill="#ffd34d"/>`;
  if(o.bg==='sea'||o.bg==='beach'){L+=`<rect y="${hz}" width="60" height="90" fill="${o.sky==='sunset'?'#6c5a8e':'#3f86c4'}"/>`+[2,5,9].map(dy=>`<path d="M0 ${hz+dy}H60" stroke="#ffffff" stroke-width=".5" stroke-dasharray="6 5" opacity=".6"/>`).join('');
   if(o.bg==='beach')L+=`<path d="M0 ${hz+12}Q30 ${hz+8} 60 ${hz+12}V90H0Z" fill="${o.sky==='sunset'?'#b98a6a':'#ead9b5'}"/>`}
  else if(o.bg==='city'){let c='';[18,26,14,30,20,24,16].forEach((h,i)=>{c+=`<rect x="${i*9-1}" y="${hz-h}" width="8.4" height="${h}" fill="#9fb0c2"/>`;for(let y=hz-h+3;y<hz-2;y+=4)for(let x=i*9+.6;x<i*9+7;x+=2.6)c+=`<rect x="${R(x)}" y="${y}" width="1.2" height="1.8" fill="#dbe6f0"/>`});
   L+=c+`<rect y="${hz}" width="60" height="90" fill="#b3b8be"/>`}
  else{L+=`<path d="M0 ${hz}L8 ${hz-9}L16 ${hz-3}L26 ${hz-13}L36 ${hz-4}L46 ${hz-11}L60 ${hz-2}V${hz}Z" fill="#7c9bc4"/><rect y="${hz}" width="60" height="90" fill="#88c67b"/><rect y="${hz}" width="60" height="1.4" fill="#5f9e58"/>`;
   if(o.bg==='trees'||o.rows)for(let i=0;i<7;i++){const x=4+i*9;L+=`<rect x="${x-.7}" y="${hz-4}" width="1.4" height="6" fill="#7a5233"/><circle cx="${x}" cy="${hz-8}" r="4.4" fill="#3f8f55"/>`}}}
 if(o.road){const v=o.vx??30;L+=`<path d="M${v-1} ${hz}H${v+1}L60 90H0Z" fill="#b99a74"/>`+[.2,.4,.6,.8].map(t=>{const y=hz+(90-hz)*t*t,w=1+29*t*t;return `<path d="M${R(v-w)} ${R(y)}H${R(v+w)}" stroke="#9c7d58" stroke-width=".5"/>`}).join('')+
  `<path d="M${v-1} ${hz}L0 90M${v+1} ${hz}L60 90" stroke="#7a5b3e" stroke-width="1.2"/>`}
 if(o.stairs){let s='';for(let i=0;i<9;i++){const x=-2+i*7,y=88-i*7;s+=`<path d="M${x} ${y}H${x+7}V${y-7}" fill="none" stroke="#8a8f96" stroke-width="1.2"/><rect x="${x}" y="${y-7}" width="7" height="${90-y+7}" fill="#c9cdd2"/>`}
  L+=s+`<path d="M-2 78L62 14" stroke="#5b6670" stroke-width="1"/>`}
 if(o.bench)L+=`<rect x="10" y="72" width="28" height="3" rx="1" fill="#8a5a36"/><rect x="12" y="75" width="2" height="9" fill="#5e3c22"/><rect x="34" y="75" width="2" height="9" fill="#5e3c22"/><rect x="10" y="62" width="28" height="2.4" rx="1" fill="#8a5a36"/>`;
 if(o.bb)L=blur(o.bb,L);
 const ppl=o.ppl||[];
 M=ppl.map(p=>p.blur?blur(p.blur,PER(p)):PER(p)).join('');
 if(o.hold){const [a,b]=o.hold.map(i=>ppl[i]);const y=a.fy-11*a.k;M+=`<path d="M${R(a.x+7*a.k)} ${R(y)}Q${R((a.x+b.x)/2)} ${R(y+2)} ${R(b.x-7*b.k)} ${R(b.fy-11*b.k)}" stroke="#f2c39b" stroke-width="${R(2.2*a.k)}" stroke-linecap="round" fill="none"/>`}
 if(o.puddle){M+=`<rect y="${hz}" width="60" height="${90-hz}" fill="#6f8aa3" opacity=".55"/><g transform="translate(0 ${hz*2}) scale(1 -1)" opacity=".55">${ppl.map(PER).join('')}<rect width="60" height="${hz}" fill="url(#${uid}s)" opacity=".2"/></g>`}
 if(o.door)F=`<path fill-rule="evenodd" d="M-1 -1H61V91H-1ZM12 91V30Q12 14 30 14Q48 14 48 30V91Z" fill="#8a6a48"/><path d="M12 91V30Q12 14 30 14Q48 14 48 30V91" fill="none" stroke="#5e452d" stroke-width="1.6"/>`;
 if(o.fg)F+=`<path d="M-2 92V70Q8 62 20 70Q28 76 30 92Z" fill="#3e8a4f"/>`+[[4,70],[11,67],[18,72],[8,77],[24,80],[14,82]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="2.6" fill="${['#ff8fa3','#ffd34d','#fff'][i%3]}"/><circle cx="${x}" cy="${y}" r=".9" fill="#e09a1a"/>`).join('');
 if(o.low)L+='';
 return `<defs>${d}</defs>${L}${M}${F}`}
// guide marks drawn over the photo: white halo + green line
function OV(ms){const G='#00c46a',L=(d,w=1.2,ex='')=>`<path d="${d}" stroke="#fff" stroke-opacity=".9" stroke-width="${w+1.6}" fill="none" stroke-linecap="round"/><path d="${d}" stroke="${G}" stroke-width="${w}" fill="none" stroke-linecap="round" ${ex}/>`;
 const head=(x1,y1,x2,y2)=>{const a=Math.atan2(y2-y1,x2-x1),s=3.2,p=(t)=>`${R(x2-s*Math.cos(a+t))} ${R(y2-s*Math.sin(a+t))}`;return `<path d="M${p(.5)}L${x2} ${y2}L${p(-.5)}" stroke="#fff" stroke-width="2.8" fill="none" stroke-linejoin="round"/><path d="M${p(.5)}L${x2} ${y2}L${p(-.5)}" stroke="${G}" stroke-width="1.2" fill="none" stroke-linejoin="round"/>`};
 let g='';for(const m of ms){const [k,...a]=m;
  if(k==='thirds')g+=L('M20 0V90M40 0V90M0 30H60M0 60H60',.6,'stroke-dasharray="2 1.6"');
  if(k==='v')g+=L(`M${a[0]} 3V87`);
  if(k==='h')g+=L(`M2 ${a[0]}H58`,1.1,'stroke-dasharray="3 2"');
  if(k==='cross')g+=L(`M${a[0]-7} ${a[1]}H${a[0]+7}M${a[0]} ${a[1]-7}V${a[1]+7}`);
  if(k==='line')g+=L(`M${a[0]} ${a[1]}L${a[2]} ${a[3]}`);
  if(k==='arrow')g+=L(`M${a[0]} ${a[1]}L${a[2]} ${a[3]}`)+head(...a);
  if(k==='both')g+=L(`M${a[0]} ${a[1]}L${a[2]} ${a[3]}`)+head(...a)+head(a[2],a[3],a[0],a[1]);
  if(k==='rect')g+=L(`M${a[0]} ${a[1]}h${a[2]}v${a[3]}h${-a[2]}Z`);
  if(k==='ring')g+=L(`M${a[0]-a[2]} ${a[1]}a${a[2]} ${a[2]} 0 1 0 ${2*a[2]} 0a${a[2]} ${a[2]} 0 1 0 ${-2*a[2]} 0`);
  if(k==='dot')g+=`<circle cx="${a[0]}" cy="${a[1]}" r="1.9" fill="${G}" stroke="#fff" stroke-width=".9"/>`}
 return g}
const BASE=location.protocol==='file:'?'.':(location.pathname.startsWith('/learn')?'/learn/':'/')+GID;
const PH=(c,cls='')=>`<figure class="ph ${cls}">${c.ph?`<img src="${BASE}/photos/${c.ph}" alt="${c.t}${TX.alt}" width="600" height="900">`:`<svg viewBox="0 0 60 90" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${PIC(c.p,'c'+c.no)}</svg>`}<svg class="ov" viewBox="0 0 60 90" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${OV(c.m)}</svg><b class="no">${String(c.no).padStart(2,'0')}</b></figure>`;
const CARD=c=>`<li class="card">${PH(c)}<div class="bd"><h3>${c.t}</h3><p class="meta"><span>${c.lens}</span><span>${c.ht}</span></p><p class="tip">${c.s}</p></div></li>`;
const EN=window.LANG==='en';
if(EN)SECS.forEach((s,i)=>{const t=I18N.sections[i];s.h=t.h;s.d=t.d;s.en='';s.cards.forEach((c,j)=>{const x=t.cards[j];c.t=x.t;c.s=x.s;c.lens=x.lens;c.ht=x.ht})});
const TX=EN?{title:I18N.title,lead:I18N.lead,kicker:I18N.ui.kicker,swipe:I18N.ui.swipe,end:I18N.ui.end_title,foot:I18N.ui.slide_foot,alt:' example photo'}
 :{title:TITLE,lead:LEAD,kicker:'구도 가이드',swipe:'옆으로 넘겨 보세요',end:'저장해 두고, 찍기 전에 꺼내 보세요',foot:'초록 선은 구도를 잡는 기준선입니다',alt:' 예시 사진'};
let no=0;SECS.forEach(s=>s.cards.forEach(c=>c.no=++no));
const params=new URLSearchParams(location.search),SL=params.get('slide');
if(SL!==null){const i=+SL,last=SECS.length+1;document.body.className='slide';let h='';
 if(i===0){const pick=SECS.flatMap(s=>s.cards).filter((c,k)=>[0,3,5,6,8,10].includes(k));
  h=`<div class="cover"><div class="ct"><small>ZUPLY LEARN · ${TX.kicker}</small><h1>${TX.title}</h1><p>${TX.lead}</p><span class="swipe">${TX.swipe} →</span></div><div class="mosaic">${pick.map(c=>PH(c,'mini')).join('')}</div></div>`}
 else if(i<last){const s=SECS[i-1];h=`<div class="sec-slide"><header><b>${i}/${SECS.length}</b><h2>${s.h}<em>${s.en}</em></h2><p>${s.d}</p></header><ol class="row">${s.cards.map(CARD).join('')}</ol></div>`}
 else{const all=SECS.flatMap(s=>s.cards);h=`<div class="end"><ol class="thumbs">${all.map(c=>`<li>${PH(c,'mini')}<span>${c.t}</span></li>`).join('')}</ol><h2>${TX.end}</h2><p class="url">zuply.co.kr/learn/cam</p><p class="by">@seunghwan.daily</p></div>`}
 document.body.innerHTML=`<div class="frame">${h}<footer class="sf">ZUPLY Learn · zuply.co.kr/learn · ${TX.foot}</footer></div>`}
else{document.getElementById('secs').innerHTML=SECS.map(s=>`<section class="sec"><div class="sec-h"><h2>${s.h}</h2><em lang="en">${s.en}</em></div><p>${s.d}</p><ol class="cards">${s.cards.map(CARD).join('')}</ol></section>`).join('');
 if(EN){const U=I18N.ui;document.documentElement.lang='en';document.title=I18N.title+' · ZUPLY Learn';
  document.querySelector('.top h1').textContent=I18N.title;document.querySelector('.top p').textContent=I18N.lead;
  document.getElementById('tg').textContent=U.toggle;document.getElementById('bartx').textContent=U.bar;
  document.getElementById('more').innerHTML=`${U.more_before}<a href="composition">${U.more_link}</a>${U.more_after}`;
  document.getElementById('ftr').textContent='© ZUPLY · '+U.footer_1}
 const lb=document.getElementById('langBtn');lb.textContent=EN?'한국어':'English';lb.setAttribute('aria-label',EN?'한국어로 보기':'View in English');
 lb.onclick=()=>{const u=new URL(location.href);u.searchParams.set('lang',EN?'ko':'en');location.href=u.href};
 const tg=document.getElementById('tg');tg.onclick=()=>{const on=tg.getAttribute('aria-pressed')!=='true';tg.setAttribute('aria-pressed',on);document.body.classList.toggle('noov',!on)};
 {let h;try{h=sessionStorage.getItem('learnHome')}catch(e){}const a=document.getElementById('home');a.href=h||(location.pathname.startsWith('/learn')?'/learn':'/');if(h)a.textContent=EN?'← ZUPLY Learn Camera':'← ZUPLY Learn 카메라'}}
"""

PAGE = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · ZUPLY Learn</title>
<meta name="description" content="{lead}">
<meta property="og:title" content="{title} · ZUPLY Learn">
<meta property="og:description" content="{lead}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#07130d);--ink:light-dark(#0b0b10,#e9f3ee);--muted:light-dark(#56615b,#9db3a8);--green:#00a862;--green-ink:light-dark(#00754a,#3fd897);--line:light-dark(#d3e5db,#1f3a2d);--mist:light-dark(#eafaf2,#0c2018)}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 'IBM Plex Sans KR',system-ui,sans-serif}}
.lang{{float:right;font:600 15px 'Space Grotesk','IBM Plex Sans KR',sans-serif;min-height:40px;padding:0 18px;border-radius:999px;border:1.5px solid #fff;background:transparent;color:#fff;cursor:pointer}}.lang:focus-visible{{outline:3px solid #fff;outline-offset:2px}}
[data-lang=en] .top .en,[data-lang=en] .sec-h em{{display:none}}
.top{{background:var(--green);color:#fff;padding:clamp(24px,4vw,48px) max(5vw,16px,calc((100% - 1240px) / 2 + max(5vw,16px)))}}
.top a{{color:#fff;text-decoration:none;font:600 14px 'Space Grotesk',sans-serif;opacity:.9}}.top a:hover{{text-decoration:underline;opacity:1}}
.top h1{{font:700 clamp(32px,5.5vw,56px)/1.1 'Space Grotesk','IBM Plex Sans KR',sans-serif;letter-spacing:-.02em;margin:10px 0 0}}
.top .en{{font:600 16px 'Space Grotesk',sans-serif;opacity:.85;margin:6px 0 0}}
.top p{{margin:12px 0 0;max-width:56ch;opacity:.95}}
main{{max-width:1240px;margin:0 auto;padding:clamp(20px,3vw,36px) max(5vw,16px)}}
.bar{{display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px;margin:0 0 8px;color:var(--muted)}}
#tg{{font:600 15px 'IBM Plex Sans KR',sans-serif;min-height:40px;padding:0 16px;border-radius:999px;border:1.5px solid var(--ink);background:var(--bg);color:var(--ink);cursor:pointer}}
#tg[aria-pressed=true]{{background:var(--green);border-color:var(--green);color:#fff}}#tg:focus-visible{{outline:3px solid var(--green);outline-offset:2px}}
.sec{{margin:32px 0 0}}.sec-h{{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 12px}}
.sec-h h2{{font:700 clamp(24px,3vw,30px)/1.2 'Space Grotesk','IBM Plex Sans KR',sans-serif;margin:0}}.sec-h em{{font:600 16px 'Space Grotesk',sans-serif;font-style:normal;color:var(--green-ink)}}
.sec>p{{margin:2px 0 14px;color:var(--muted)}}
.cards{{list-style:none;margin:0;padding:0;display:grid;gap:18px;grid-template-columns:repeat(4,1fr)}}
@media (max-width:1000px){{.cards{{grid-template-columns:repeat(2,1fr)}}}}
@media (max-width:560px){{.cards{{grid-template-columns:1fr}}}}
.card{{display:flex;flex-direction:column;gap:10px}}
.ph{{position:relative;margin:0;border-radius:16px;overflow:hidden;aspect-ratio:2/3;background:var(--mist)}}
.ph img,.ph svg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}}
.ph{{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}}
.ph img{{-webkit-user-drag:none;user-drag:none;pointer-events:none}}
.ph .no{{position:absolute;left:10px;top:10px;font:700 15px 'Space Grotesk',sans-serif;background:rgba(11,11,16,.72);color:#fff;border-radius:999px;padding:2px 10px}}
body.noov .ov{{display:none}}
.bd h3{{margin:0;font:700 19px/1.3 'Space Grotesk','IBM Plex Sans KR',sans-serif}}
.meta{{margin:4px 0 0;display:flex;flex-wrap:wrap;gap:6px}}.meta span{{font-size:13px;font-weight:600;color:var(--green-ink);background:var(--mist);border-radius:999px;padding:1px 10px}}
.tip{{margin:6px 0 0;color:var(--muted);font-size:15px}}
.more{{margin:36px 0 0;color:var(--muted)}}.more a{{color:var(--green-ink);font-weight:600}}
footer{{padding:24px max(5vw,16px);color:var(--muted);font-size:14px;text-align:center}}
/* Instagram carousel: ?slide=0..5, screenshot 1080 x 1350 */
body.slide{{width:1080px;height:1350px;overflow:hidden;background:#f4f1ea;color:#0b0b10}}
.frame{{position:relative;width:1080px;height:1350px;padding:56px 60px 96px;display:flex;flex-direction:column;justify-content:center}}
.sf{{position:absolute;left:0;right:0;bottom:34px;text-align:center;font:600 19px 'Space Grotesk','IBM Plex Sans KR',sans-serif;color:#6b6a63}}
.slide .ph{{border-radius:22px}}.slide .ph .no{{font-size:20px;left:14px;top:14px;padding:3px 14px}}
.cover{{display:flex;flex-direction:column;gap:34px}}
.mosaic{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:0 56px}}
.ct small{{font:700 22px 'Space Grotesk','IBM Plex Sans KR',sans-serif;color:#00754a;letter-spacing:.02em}}
.ct h1{{font:700 84px/1.08 'Space Grotesk','IBM Plex Sans KR',sans-serif;letter-spacing:-.03em;margin:14px 0 0}}
.ct p{{font-size:28px;line-height:1.45;color:#3d4842;margin:16px 0 0}}
.swipe{{display:inline-block;margin-top:22px;font:700 24px 'IBM Plex Sans KR',sans-serif;background:#00a862;color:#fff;border-radius:999px;padding:8px 24px}}
.sec-slide header b{{font:700 24px 'Space Grotesk',sans-serif;color:#00754a}}
.sec-slide h2{{font:700 88px/1.1 'Space Grotesk','IBM Plex Sans KR',sans-serif;letter-spacing:-.02em;margin:8px 0 0;display:flex;align-items:baseline;gap:20px}}
.sec-slide h2 em{{font:600 30px 'Space Grotesk',sans-serif;font-style:normal;color:#00754a}}
.sec-slide header p{{font-size:30px;color:#3d4842;margin:12px 0 0}}
.row{{list-style:none;margin:44px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}}
.slide .bd h3{{font-size:27px;margin-top:8px}}.slide .meta{{margin-top:8px}}.slide .meta span{{font-size:17px;background:#e2efe7;color:#00754a;padding:2px 12px}}
.slide .tip{{font-size:19px;line-height:1.5;color:#3d4842;margin-top:8px}}
.end{{display:flex;flex-direction:column;align-items:center;text-align:center}}
.thumbs{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,1fr);gap:12px;width:100%}}
.thumbs span{{display:block;font-size:16px;font-weight:600;margin-top:6px;line-height:1.3}}.thumbs .ph .no{{font-size:14px;left:8px;top:8px;padding:1px 8px}}
.end h2{{font:700 58px/1.25 'IBM Plex Sans KR',sans-serif;margin:72px 0 0;letter-spacing:-.02em}}
.end .url{{font:700 40px 'Space Grotesk',sans-serif;color:#00754a;margin:26px 0 0}}.end .by{{font:600 28px 'Space Grotesk',sans-serif;margin:8px 0 0}}
</style>
<script>window.LANG=(()=>{{try{{const q=new URLSearchParams(location.search).get('lang');if(q==='ko'||q==='en'){{localStorage.setItem('learnLang',q);return q}}const s=localStorage.getItem('learnLang');if(s==='ko'||s==='en')return s}}catch(e){{}}return (navigator.language||'ko').toLowerCase().startsWith('ko')?'ko':'en'}})();document.documentElement.dataset.lang=window.LANG;</script>
</head>
<body>
<header class="top">
  <button class="lang" id="langBtn" type="button">English</button>
  <a class="home" id="home" href="/">← ZUPLY Learn</a>
  <h1>{title}</h1>
  <div class="en" lang="en">{en}</div>
  <p>{lead}</p>
</header>
<main>
  <div class="bar"><button id="tg" type="button" aria-pressed="true">초록 기준선 보기</button><span id="bartx">사진 위 초록 선은 사람의 자리, 시선, 화면을 나누는 기준입니다.</span></div>
  <div id="secs"></div>
  <p class="more" id="more">왜 이렇게 찍는지 자세히 보려면 <a href="composition">구도 잡는 법</a> 강의에서 Before / After로 비교해 보세요.</p>
</main>
<footer id="ftr">© ZUPLY · 사진과 그림의 무단 복제·재배포를 금지합니다. 링크 공유는 자유롭게 해 주세요.<br>Photos and illustrations © ZUPLY. Please share the link instead of the images.</footer>
<script>
const SECS={secs},GID='{gid}',TITLE={jtitle},LEAD={jlead},I18N={i18n};
{js}
</script>
</body>
</html>
"""

root = Path('public/learn')
# 영어 번역 (한국어/English 선택): 카드·섹션 순서는 SECTIONS 와 같다
I18N_GUIDES = json.loads((Path(__file__).resolve().parent / 'i18n' / 'guides_en.json').read_text(encoding='utf-8'))
SRC = Path(__file__).resolve().parent.parent / 'guide-photos'
# 모든 가이드 사진에 새기는 워터마크 (오른쪽 아래 배지 + 가운데 옅은 대각선). 다시 만들기: make_watermark.swift
WATERMARK = Path(__file__).resolve().parent / 'watermark.png'


def photo(gid, i):
    """learn-src/guide-photos/<gid>/NN.(jpg|png|webp) -> public/learn/<gid>/photos/NN.jpg (600 x 900, 2:3 crop)."""
    for ext in ('jpg', 'jpeg', 'png', 'webp'):
        src = SRC / gid / f'{i:02d}.{ext}'
        if src.exists():
            out = root / gid / 'photos' / f'{i:02d}.jpg'
            out.parent.mkdir(parents=True, exist_ok=True)
            newest = max(src.stat().st_mtime, WATERMARK.stat().st_mtime)
            if not out.exists() or out.stat().st_mtime < newest:
                # 2:3 로 자르고 워터마크를 새긴다. 원본 메타데이터(촬영 정보 등)는 버린다.
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-i', str(WATERMARK), '-filter_complex',
                                '[0]scale=600:900:force_original_aspect_ratio=increase:flags=lanczos,crop=600:900[p];[p][1]overlay=0:0',
                                '-map_metadata', '-1', '-q:v', '3', str(out)], check=True)
            return out.name
    return None


for gid, g in GUIDES.items():
    secs, n_ph = [], 0
    for h, en, desc, items in SECTIONS[gid]:
        cards = []
        for it in items:
            base = g['cards'][it['n'] - 1]
            c = dict(t=it['t'], s=it['s'], lens=it['lens'], ht=it['ht'], m=it['m'], p=base['p'])
            ph = photo(gid, it['n'])
            if ph:
                c['ph'] = ph; n_ph += 1
            cards.append(c)
        secs.append(dict(h=h, en=en, d=desc, cards=cards))
    print(gid, 'photos', n_ph, '/', sum(len(x['cards']) for x in secs))
    html = PAGE.format(title=g['title'], en=g['en'], lead=g['lead'], gid=gid, jtitle=json.dumps(g['title'], ensure_ascii=False),
                       jlead=json.dumps(g['lead'], ensure_ascii=False), secs=json.dumps(secs, ensure_ascii=False), js=JS,
                       i18n=json.dumps(I18N_GUIDES[gid], ensure_ascii=False))
    d = root / gid
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(html, encoding='utf-8')
    print('wrote', d / 'index.html')
