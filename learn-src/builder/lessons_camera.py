# Camera lessons (domain: 카메라). Executed inside build_lessons.py / build_one.py.

CAMERA = r"""
const DEV_EXTRA=(n,s)=>{
 if(n.t==='scn'){let g='',top;const pz=s*.16;
  g=csh(s*.18,s*.18)+box(s*.16,s*.16,pz,0,['#e9845a','#c8643c','#a24d2c'],{top:`<ellipse cx="0" cy="0" rx="${s*.12}" ry="${s*.12}" fill="#6b4a2f"/>`})+
   `<path d="M0 ${-pz-s*.05}C${s*.02} ${-pz-s*.25} ${-s*.03} ${-pz-s*.35} 0 ${-pz-s*.5}" stroke="#2f8f5b" stroke-width="2.4" fill="none" stroke-linecap="round"/>`+
   `<path d="M0 ${-pz-s*.25}q${s*.14} ${-s*.04} ${s*.16} ${-s*.14}q${-s*.12} ${-s*.02} ${-s*.16} ${s*.14}z" fill="#5ec393" stroke="#1b2a22" stroke-width="1"/>`;
  const fy=-pz-s*.58;for(let i=0;i<6;i++){const a=i*Math.PI/3;g+=`<ellipse cx="${(Math.cos(a)*s*.09).toFixed(1)}" cy="${(fy+Math.sin(a)*s*.09).toFixed(1)}" rx="${s*.07}" ry="${s*.05}" transform="rotate(${i*60} ${(Math.cos(a)*s*.09).toFixed(1)} ${(fy+Math.sin(a)*s*.09).toFixed(1)})" fill="#ff8fa3" stroke="#1b2a22" stroke-width="1"/>`}
  g+=`<circle cx="0" cy="${fy}" r="${s*.055}" fill="#ffc233" stroke="#1b2a22" stroke-width="1"/>`;
  const sx=-s*.42,sy=-s*.72;g+=`<circle cx="${sx}" cy="${sy}" r="${s*.1}" fill="#ffc233" stroke="#1b2a22" stroke-width="1.2"/>`+[...Array(8)].map((_,i)=>{const a=i*Math.PI/4;return `<path d="M${(sx+Math.cos(a)*s*.14).toFixed(1)} ${(sy+Math.sin(a)*s*.14).toFixed(1)}L${(sx+Math.cos(a)*s*.2).toFixed(1)} ${(sy+Math.sin(a)*s*.2).toFixed(1)}" stroke="#f5a300" stroke-width="2" stroke-linecap="round"/>`}).join('');
  top=fy-s*.18;return {g,top}}
 if(n.t==='lens'){const r=s*.34,ry=r*ISO,h=s*.5;let g=`<ellipse class="sh" cx="0" cy="${ry*.35}" rx="${r*1.12}" ry="${ry*.85}"/>`+
   `<path class="ol" d="M${-r} ${-h}V0A${r} ${ry} 0 0 0 ${r} 0V${-h}Z" fill="#2a3138"/>`;
  for(const f of [.25,.45,.62])g+=`<path d="M${-r} ${-h*f}A${r} ${ry} 0 0 0 ${r} ${-h*f}" fill="none" stroke="#5b6670" stroke-width="2.2"/>`;
  g+=`<path d="M${-r} ${-h*.82}A${r} ${ry} 0 0 0 ${r} ${-h*.82}" fill="none" stroke="#e5484d" stroke-width="1.6"/>`+
   `<ellipse class="ol" cx="0" cy="${-h}" rx="${r}" ry="${ry}" fill="#1b2128"/><ellipse cx="0" cy="${-h}" rx="${r*.82}" ry="${ry*.82}" fill="#3c82e0"/>`;
  const hx=[...Array(6)].map((_,i)=>{const a=i*Math.PI/3+Math.PI/6;return `${(Math.cos(a)*r*.38).toFixed(1)},${(-h+Math.sin(a)*r*.38*ISO).toFixed(1)}`}).join(' ');
  g+=`<polygon points="${hx}" fill="#0b1117" stroke="#9fc4f5" stroke-width="1"/>`+`<ellipse cx="${-r*.35}" cy="${-h-ry*.35}" rx="${r*.22}" ry="${ry*.14}" fill="#fff" opacity=".55" transform="rotate(-12 ${-r*.35} ${-h-ry*.35})"/>`;
  return {g,top:-h-ry}}
 if(n.t==='shut'){const U=s*.3,V=s*.24,Z=s*.3;let st='';for(let i=0;i<5;i++)st+=`<rect x="${-U*.8}" y="${-V*.8+i*V*.32}" width="${U*1.6}" height="${V*.26}" rx="1" fill="${i<2?'#3a4047':'#565f68'}"/>`;
  const g=csh(U,V)+box(U,V,Z,0,DARK,{top:`<rect x="${-U*.86}" y="${-V*.86}" width="${U*1.72}" height="${V*1.72}" rx="2" fill="#15191c"/>`+st,rf:LED(V*.4,Z*.35,s*.022,'#e5484d')});return {g,top:-(U+V)*ISO-Z}}
 if(n.t==='sens'){const A=s*.36,L=s*.27;const C=['#e5484d','#2ebd6b','#2ebd6b','#3c82e0'];let px='';const k=4,c=2*L*.86/k;
  for(let j=0;j<k;j++)for(let i=0;i<k;i++)px+=`<rect x="${-L*.86+i*c+.6}" y="${-L*.86+j*c+.6}" width="${c-1.2}" height="${c-1.2}" fill="${C[(j%2)*2+(i%2)]}"/>`;
  const g=csh(A,A)+box(A,A,s*.05,0,PCB)+box(L,L,s*.06,s*.05,['#e0b450','#c39433','#a27a25'],{top:`<rect x="${-L*.92}" y="${-L*.92}" width="${L*1.84}" height="${L*1.84}" fill="#11161b"/>`+px});return {g,top:-(A+A)*ISO-s*.11}}
 if(n.t==='sd'){const U=s*.2,V=s*.27,Z=s*.05;const g=csh(U,V)+box(U,V,Z,0,['#3c82e0','#2a62b0','#1f4a86'],{top:`<path d="M${-U*.85} ${-V*.85}H${U*.4}L${U*.85} ${-V*.45}V${V*.85}H${-U*.85}Z" fill="#2f6fd6" stroke="#9fc4f5" stroke-width=".8"/>`+[...Array(5)].map((_,i)=>`<rect x="${-U*.7+i*U*.28}" y="${-V*.78}" width="${U*.18}" height="${V*.28}" fill="#e0b450"/>`).join('')+`<text x="0" y="${V*.35}" text-anchor="middle" dominant-baseline="central" style="font:700 ${(s*.13).toFixed(0)}px 'Space Grotesk',sans-serif;fill:#fff">SD</text>`});
  return {g,top:-(U+V)*ISO-Z}}
 return null};
const SCALE=.82;
const NODES={scene:{t:'scn',l:'피사체와 빛',e:'Scene + light',tile:'g'},lens:{t:'lens',l:'렌즈와 조리개',e:'Lens + aperture',tile:'w'},shutter:{t:'shut',l:'셔터',e:'Shutter',tile:'w'},sensor:{t:'sens',l:'이미지 센서',e:'Image sensor',tile:'v'},isp:{t:'cpu',chip:'ISP',l:'이미지 처리 칩',e:'ISP',tile:'g'},card:{t:'sd',l:'메모리 카드',e:'Memory card',tile:'b'},screen:{t:'ph',c:'#ffc233',l:'화면',e:'Screen',tile:'a'}};
const LAND={scene:[0,.05],lens:[.32,.05],shutter:[.64,.05],sensor:[1,.42],isp:[.64,.95],card:[.3,.95],screen:[1,1]};
const PORT={scene:[.14,0],lens:[.8,.1],shutter:[.2,.34],sensor:[.82,.52],isp:[.3,.72],card:[.1,1],screen:[.84,.98]};
const ZONES=[];
const ALL=[['scene','lens'],['lens','shutter'],['shutter','sensor'],['sensor','isp'],['isp','card'],['isp','screen']];
const act=(...p)=>ALL.map(([x,y])=>[x,y,p.some(([a,b])=>(a===x&&b===y)||(a===y&&b===x))?'':'d']);
const SHOW=['scene','lens','shutter','sensor','isp','card','screen'];
const STEPS=[
{t:'카메라는 빛을 기록하는 기계',te:'A camera records light',se:'Light from the scene passes the lens and shutter, hits the sensor, and becomes a photo file.',s:'장면의 빛이 렌즈와 셔터를 지나 센서에 닿고, 처리를 거쳐 사진 파일이 된다.',show:SHOW,e:act(...ALL),m:['7개 부품','—','—','눈과 뇌'],
 ps:{scene:'Sunlight on a flower',sensor:'Ready',card:'128 GB free'},
 x:'사진은 결국 빛을 기록한 것입니다. 해에서 나온 빛이 꽃에 부딪혀 튕겨 나오고, 그 빛이 렌즈를 지나 카메라 안의 이미지 센서에 닿습니다. 셔터는 빛이 센서에 닿는 시간을 정하고, 센서는 빛의 양을 숫자로 바꿉니다. 마지막으로 이미지 처리 칩(ISP)이 숫자를 보기 좋은 사진으로 다듬어 화면에 보여 주고 메모리 카드에 저장합니다.',
 k:'사람의 눈과 비슷합니다. 렌즈는 수정체, 조리개는 눈동자, 센서는 망막, ISP는 본 것을 해석하는 뇌입니다.',
 f:[{n:['scene','Reflected light']},['scene','lens','Light'],['lens','shutter','Light'],['shutter','sensor','Light','push'],['sensor','isp','Numbers'],{p:[['isp','screen','Preview','ack'],['isp','card','Photo','ack']]}]},
{t:'렌즈가 빛을 모아 상을 맺는다',te:'The lens focuses the light',se:'Glass elements bend the light so each point of the scene lands as one sharp point on the sensor.',s:'렌즈는 빛을 굴절시켜 장면의 한 점을 센서 위의 한 점으로 모은다.',show:SHOW,e:act(['scene','lens'],['lens','shutter']),m:['렌즈','초점 2 m · 50 mm','—','돋보기'],
 ps:{lens:'Focus 2 m · 50 mm',scene:'2 m away'},
 x:'꽃의 한 점에서 나온 빛은 사방으로 퍼집니다. 렌즈는 여러 장의 유리로 이 빛을 꺾어 센서 위의 한 점에 다시 모읍니다. 초점을 맞춘다는 것은 렌즈 안의 유리를 앞뒤로 움직여, 2 m 앞의 꽃이 센서 위에 정확히 맺히도록 하는 일입니다. 초점 거리 24 mm 렌즈는 넓게 보이고(광각), 85 mm 렌즈는 좁고 크게 보입니다(망원).',
 k:'자동 초점(AF)은 센서의 일부 화소로 상이 선명한지 재고, 가장 선명해지는 위치로 렌즈를 1초도 안 되어 옮깁니다.',
 f:[['scene','lens','Spreading light'],{n:['lens','Bend → one point']},{n:['lens','AF: move 0.3 mm']},['lens','shutter','Sharp image','push']]},
{t:'조리개가 빛의 양과 배경 흐림을 정한다',te:'The aperture sets light and blur',se:'A wider opening lets in more light and blurs the background; a smaller one keeps more in focus.',s:'조리개를 열면 빛이 많이 들어오고 배경이 흐려지며, 조이면 앞뒤가 모두 선명해진다.',show:SHOW,e:act(['scene','lens'],['lens','shutter']),m:['조리개','f/1.8 → f/8','약 1/20로 줄어듦','눈동자'],
 ps:{lens:'f/1.8 · blurry background',shutter:'More light in'},
 x:'렌즈 안에는 여러 장의 날개로 된 조리개가 있어 빛이 지나는 구멍의 크기를 바꿉니다. 크기는 f 값으로 나타내며, f/1.8처럼 숫자가 작을수록 구멍이 큽니다. f/1.8에서 f/8로 조이면 들어오는 빛은 약 1/20로 줄어듭니다. 구멍이 크면 초점이 맞는 범위(심도)가 얕아져, 인물 사진처럼 배경이 부드럽게 흐려집니다.',
 k:'f 값이 한 단계(1.4배) 커질 때마다 빛은 절반으로 줄어듭니다. f/2 → f/2.8 → f/4 → f/5.6처럼 외워 두면 편합니다.',
 f:[{n:['lens','f/1.8: wide open']},['scene','lens','Lots of light'],{n:['lens','f/8: narrow']},['lens','shutter','Less light']]},
{t:'셔터가 빛을 받는 시간을 정한다',te:'The shutter sets the time',se:'A fast shutter freezes motion; a slow one lets in more light but blurs anything that moves.',s:'셔터가 빠르면 움직임이 멈춘 듯 찍히고, 느리면 빛은 많이 받지만 움직이는 것이 흐려진다.',show:SHOW,e:act(['lens','shutter'],['shutter','sensor']),m:['셔터','1/1000 s ~ 1/15 s','시간에 비례','눈꺼풀'],
 ps:{shutter:'1/250 s',sensor:'Exposing'},
 x:'셔터는 센서 앞의 막이 열려 있는 시간입니다. 1/1000초면 달리는 강아지의 털까지 멈춘 듯 찍히고, 1/15초면 같은 장면이 길게 번집니다. 셔터를 두 배 오래 열면 빛도 두 배 들어옵니다. 스마트폰과 미러리스 카메라는 막 대신 센서의 줄을 위에서 아래로 차례로 읽는 전자 셔터를 많이 써서, 아주 빠르게 움직이는 물체가 기울어져 보이기도 합니다(롤링 셔터).',
 k:'사진의 밝기는 조리개(구멍 크기), 셔터(시간), ISO(증폭)의 조합으로 정해집니다. 하나를 바꾸면 나머지로 균형을 맞춥니다.',
 f:[{n:['shutter','Open']},['lens','shutter','Light'],['shutter','sensor','1/250 s of light','push'],{n:['shutter','Close']}]},
{t:'센서가 빛을 전기로 바꾼다',te:'The sensor turns light into numbers',se:'Millions of tiny photodiodes count the light that hits them; ISO amplifies that signal.',s:'수백만 개의 작은 화소가 받은 빛의 양을 전기로 바꾸고, ISO는 그 신호를 증폭한다.',show:SHOW,e:act(['shutter','sensor'],['sensor','isp']),m:['이미지 센서','2,400만 화소 · ISO 400','ISO만큼 증폭','빗물받이 양동이'],
 ps:{sensor:'24 MP · ISO 400',isp:'Raw numbers in'},
 x:'이미지 센서에는 2,400만 개(24 MP) 같은 아주 작은 화소가 바둑판처럼 놓여 있습니다. 각 화소는 빛 알갱이(광자)가 닿을 때마다 전자를 모으고, 셔터가 닫히면 모인 전자의 양을 0부터 수천 사이의 숫자로 읽어 냅니다. 어두운 곳에서 ISO를 400에서 3200으로 올리면 신호를 8배로 키워 밝게 만들지만, 잡음(노이즈)도 함께 커집니다.',
 k:'센서가 크면 화소 하나가 받는 빛이 많아 어두운 곳에서 잡음이 적습니다. 풀프레임 카메라가 스마트폰보다 밤 사진에 강한 이유입니다.',
 f:[['shutter','sensor','Photons','push'],{n:['sensor','Each pixel counts light']},{n:['sensor','ISO 400 gain']},['sensor','isp','24M numbers']]},
{t:'색은 컬러 필터로 만든다',te:'Color comes from a filter mosaic',se:'Each pixel sees only red, green or blue; the missing colors are estimated from its neighbors.',s:'화소 하나는 빨강·초록·파랑 중 한 색만 보고, 나머지 두 색은 주변 화소로 추정한다.',show:SHOW,e:act(['sensor','isp']),m:['센서 + ISP','RGGB 필터','화소마다 한 색','모자이크 그림'],
 ps:{sensor:'RGGB mosaic',isp:'Demosaic → full color'},
 x:'센서의 화소는 원래 빛의 세기만 알고 색은 모릅니다. 그래서 화소 위에 빨강(R), 초록(G), 파랑(B) 필터를 RGGB 바둑판 무늬로 덮어(베이어 패턴) 화소마다 한 가지 색만 받게 합니다. 초록이 두 배인 것은 사람 눈이 초록에 가장 민감하기 때문입니다. ISP는 각 화소에 없는 두 색을 이웃 화소의 값으로 계산해 채워 넣는데, 이 과정을 디모자이크라고 합니다.',
 k:'2,400만 화소 사진의 색 정보 중 3분의 2는 계산으로 채운 값입니다. 그래서 같은 센서라도 처리 방식에 따라 색감이 달라집니다.',
 f:[{n:['sensor','R G / G B']},['sensor','isp','One color per pixel'],{n:['isp','Fill missing colors']}]},
{t:'ISP가 사진을 완성한다',te:'The ISP finishes the photo',se:'The image processor fixes color, removes noise, sharpens and compresses the photo into a JPEG.',s:'이미지 처리 칩은 색을 맞추고 잡음을 줄이고 선명하게 다듬은 뒤 JPEG로 압축한다.',show:SHOW,e:act(['sensor','isp'],['isp','card'],['isp','screen']),m:['ISP','화이트밸런스 5200K','—','사진 현상소'],
 ps:{isp:'WB 5200K · NR · sharpen',card:'IMG_0412.JPG · 6 MB',screen:'Photo shown'},
 x:'ISP는 사진을 위한 전용 칩입니다. 먼저 조명 색을 판단해 흰색이 희게 보이도록 맞추고(화이트밸런스), 어두운 부분의 잡음을 줄이고, 윤곽을 살짝 선명하게 하고, 밝기 곡선을 다듬습니다. 마지막으로 원래 약 70 MB인 데이터를 JPEG로 압축해 약 6 MB 파일로 메모리 카드에 저장합니다. 이 모든 일이 셔터를 누르고 1초도 안 되어 끝납니다.',
 k:'RAW 파일은 이 처리를 하기 전의 센서 숫자를 그대로 담습니다. 나중에 컴퓨터에서 색과 밝기를 훨씬 자유롭게 바꿀 수 있습니다.',
 f:[['sensor','isp','Raw data'],{n:['isp','White balance']},{n:['isp','Noise reduction']},{n:['isp','JPEG ~1/10 size']},{p:[['isp','card','IMG_0412.JPG','ack'],['isp','screen','Preview','ack']]}]},
{t:'스마트폰은 여러 장을 합친다',te:'Phones merge many frames',se:'Phones capture a burst of frames and merge them, so night shots look bright and clean.',s:'스마트폰은 짧은 시간에 여러 장을 찍어 합쳐, 어두운 곳에서도 밝고 깨끗한 사진을 만든다.',show:SHOW,e:act(['shutter','sensor'],['sensor','isp'],['isp','screen'],['isp','card']),m:['ISP + AP','9장 합성','어두워도 밝게','겹쳐 그린 그림'],
 ps:{sensor:'9 frames captured',isp:'Aligned + merged',screen:'Night mode photo'},
 x:'스마트폰은 센서가 작아 한 장으로는 어두운 곳에서 잡음이 많습니다. 그래서 셔터를 누르기 전후로 여러 장을 연속으로 찍어 두고, 손떨림만큼 어긋난 위치를 맞춘 뒤 겹쳐 합칩니다. 9장을 합치면 무작위 잡음은 평균되어 줄고 빛은 모여, 야간 모드 사진이 밝고 깨끗해집니다. 밝은 하늘과 어두운 그림자를 함께 살리는 HDR, 배경을 흐리게 하는 인물 모드도 같은 계산 사진 기술입니다.',
 k:'요즘 스마트폰 사진의 품질은 렌즈와 센서만큼이나 이 계산(소프트웨어와 AI)에 달려 있습니다.',
 f:[{n:['sensor','Burst: 9 frames']},['shutter','sensor','Frames','push'],['sensor','isp','9 frames'],{n:['isp','Align shake']},{n:['isp','Merge + denoise']},{p:[['isp','screen','Night photo','ack'],['isp','card','Saved','ack']]}]}];
const MLAB=['지금 일하는 곳','설정 값','빛의 양','비유'];
"""

out.update({
    "camera": lesson(TPL, title="카메라의 원리", h1="카메라는 어떻게 사진을 찍을까",
                     lead="빛이 렌즈와 셔터를 지나 센서에 닿고, 숫자가 되어 사진 파일이 되기까지. 조리개, 셔터, ISO, 컬러 필터, 스마트폰의 합성 사진까지 8단계로 따라가 보세요.",
                     aria="디지털 카메라 구조도", note="설정 값과 크기는 일반적인 카메라와 스마트폰 기준 예시입니다.",
                     rtitle="How a Camera Works", data=CAMERA),
})
