# Chat system design lesson, ported from the original hand-built page to the shared template.
CHAT = r"""
const ZONES=[];
const SCALE=.8;
const NODES={alice:{t:'ph',c:'#7fd3a8',l:'서아',e:'Seoa',tile:'w'},bob:{t:'ph',c:'#c9b8ff',l:'지호',e:'Jiho',tile:'w'},gwA:{t:'srv',chip:'GW A',l:'게이트웨이 A',e:'Gateway A',tile:'g'},gwB:{t:'srv',chip:'GW B',l:'게이트웨이 B',e:'Gateway B',tile:'g'},gwC:{t:'srv',chip:'GW C',l:'게이트웨이 C',e:'Gateway C',tile:'g'},registry:{t:'srv',chip:'REG',l:'세션 레지스트리',e:'Session registry',tile:'v'},push:{t:'srv',chip:'PUSH',l:'푸시 알림',e:'Push service',tile:'a'},store:{t:'db',l:'메시지 저장소',e:'Message store',tile:'b'}};
const LAND={alice:[0,.45],gwA:[.25,.45],registry:[.5,0],push:[.84,0],gwB:[.75,.45],bob:[1,.5],store:[.34,1],gwC:[.66,1]};
const PORT={alice:[.12,0],push:[.62,0],gwA:[.12,.34],registry:[.88,.3],store:[.3,.66],gwB:[.88,.64],gwC:[.46,.98],bob:[.88,1]};
const STEPS=[
{t:'두 사람, 하나의 약속',te:'Two people, one promise',se:'No message lost, all in order, each delivered exactly once.',s:'메시지는 사라지지 않고, 순서대로, 딱 한 번.',show:['alice','bob'],e:[['alice','bob','d']],m:['?','?','?','?'],
 x:'서아가 지호에게 메시지를 보냅니다. 단순해 보이지만 조건이 붙습니다. 메시지는 하나도 사라지면 안 되고, 보낸 순서대로, 딱 한 번만 보여야 합니다. 둘 다 접속해 있다면 0.2초 안에 도착해야 하고요.',
 k:'속도보다 신뢰가 먼저입니다. 아무리 빨라도 메시지가 하나라도 빠지면 실패한 설계입니다.',
 f:[{n:['alice','No loss · In order · Once']},['alice','bob','Hi?'],{n:['bob','How to guarantee?']}]},
{t:'연결을 열어 둔다',te:'Keep the line open',se:'A persistent connection lets the server speak first.',s:'서버가 먼저 말을 걸 수 있게 연결을 유지한다.',show:['alice','gwA','gwB','bob'],e:[['alice','gwA'],['gwB','bob']],m:['—','3,000만','—','—'],
 x:'일반 HTTP는 클라이언트가 물어야만 서버가 답합니다. 채팅은 서버가 먼저 "새 메시지 왔어"라고 알려야 하므로, 각 기기는 게이트웨이와 WebSocket 연결을 계속 열어 둡니다. 주기적인 하트비트로 연결이 살아 있는지 확인합니다.',
 k:'동시 접속 3,000만 명을 서버당 5만 연결로 나누면 게이트웨이가 약 600대 필요합니다. 서버 대수는 메시지 수가 아니라 연결 수가 정합니다.',
 f:[{p:[['alice','gwA','ping','beat'],['bob','gwB','ping','beat']]},{p:[['gwA','alice','pong','beat'],['gwB','bob','pong','beat']]},{n:['gwA','Holding 50k connections']}]},
{t:'지호는 어디에 있을까',te:'Where is Jiho?',se:'The session registry knows which server Jiho is connected to.',s:'지호가 붙어 있는 서버를 레지스트리에서 찾는다.',show:['alice','gwA','registry','gwB','bob'],e:[['alice','gwA'],['gwA','registry'],['gwA','gwB'],['gwB','bob']],m:['80 ms','3,000만','있음','보장 안 됨'],
 x:'서아는 게이트웨이 A에, 지호는 게이트웨이 B에 붙어 있습니다. 게이트웨이 A는 세션 레지스트리(Redis)에 지호의 위치를 묻고, 답을 받아 게이트웨이 B로 메시지를 넘깁니다.',
 k:'게이트웨이는 연결이라는 상태를 가진 서버입니다. 그래서 누가 어디에 붙어 있는지 기록하는 지도가 따로 필요합니다. 다만 아직은 중간에 서버가 죽으면 메시지가 사라집니다.',
 f:[['alice','gwA','Hi'],['gwA','registry','Where is Jiho?'],{n:['registry','Jiho → B']},['registry','gwA','B','ack'],['gwA','gwB','Hi'],['gwB','bob','Hi'],{n:['bob','Delivered']}]},
{t:'전달보다 저장이 먼저',te:'Save first, then deliver',se:'Each message is stored and numbered before it is delivered.',s:'먼저 저장하고 순번을 붙인 뒤에 전달한다.',show:['alice','gwA','registry','store','gwB','bob'],e:[['alice','gwA'],['gwA','registry'],['gwA','store'],['gwA','gwB'],['gwB','bob']],m:['120 ms','3,000만','없음','seq 순번'],
 x:'게이트웨이 A는 메시지를 받자마자 저장소에 기록하고 대화방별 순번(seq)을 붙입니다. 저장에 성공한 뒤에야 서아에게 "전송됨"을 돌려주고, 그다음 지호에게 전달합니다.',
 k:'저장된 메시지는 서버가 죽어도 남습니다. seq 번호가 있으니 지호의 화면은 네트워크 사정과 상관없이 언제나 같은 순서로 정렬됩니다.',
 f:[['alice','gwA','Hi'],['gwA','store','Hi'],{n:['store','seq 42 saved']},['store','gwA','ok','ack'],{p:[['gwA','alice','Sent','ack'],['gwA','gwB','seq 42']]},['gwB','bob','seq 42'],{n:['bob','Shown in order']}]},
{t:'지호가 자리에 없을 때',te:'When Jiho is offline',se:'Offline users get a push alert, then catch up when they return.',s:'오프라인이면 푸시 알림, 돌아오면 이어서 받는다.',show:['alice','gwA','registry','store','push','bob'],st:{bob:'off'},e:[['alice','gwA'],['gwA','registry'],['gwA','store'],['gwA','push'],['push','bob','d']],m:['접속 시','3,000만','없음','seq 순번'],
 x:'지호의 연결이 끊겨 있으면 레지스트리에 위치가 없습니다. 메시지는 이미 저장되어 있으니 잃어버릴 걱정은 없고, 푸시 서비스(APNs, FCM)로 알림만 보냅니다. 지호가 돌아오면 마지막으로 읽은 seq 이후를 한 번에 받아 갑니다.',
 k:'오프라인 메시지를 따로 쌓아 둘 필요가 없습니다. 기기마다 어디까지 읽었는지(seq)만 기억하면 됩니다.',
 f:[['alice','gwA','Dinner tonight?'],['gwA','store','seq 43'],{n:['store','Saved']},['gwA','registry','Jiho?'],{n:['registry','Offline']},['gwA','push','Notify','push'],['push','bob','1 new message','push'],{n:['bob','On return: after seq 42']}]},
{t:'두 번 보내도 한 번만',te:'Sent twice, saved once',se:'A message ID makes a retried message count only once.',s:'재전송돼도 메시지 ID로 한 번만 저장한다.',show:['alice','gwA','registry','store','gwB','bob'],e:[['alice','gwA'],['gwA','registry'],['gwA','store'],['gwA','gwB'],['gwB','bob']],m:['120 ms','3,000만','없음','중복 없음'],
 x:'지하철에서 응답이 늦으면 서아의 앱은 같은 메시지를 다시 보냅니다. 앱이 처음 만든 메시지 ID를 함께 보내므로, 저장소는 이미 있는 ID를 보면 새로 저장하지 않고 기존 seq를 돌려줍니다.',
 k:'재시도는 막을 수 없습니다. 대신 같은 요청이 여러 번 와도 결과가 같도록(멱등성) 만듭니다.',
 f:[['alice','gwA','id a7f'],['gwA','store','id a7f'],{n:['store','seq 44 saved']},['store','gwA','seq 44','lost'],{w:450},{n:['alice','No reply · Retry']},['alice','gwA','id a7f'],['gwA','store','id a7f'],{n:['store','Duplicate · Ignored']},['store','gwA','seq 44','ack'],['gwA','alice','Sent','ack']]},
{t:'게이트웨이가 죽으면',te:'When a gateway goes down',se:'Even if a server dies, messages are recovered from the store.',s:'서버가 죽어도 저장소에서 빠짐없이 다시 받는다.',show:['alice','gwA','registry','store','gwB','gwC','bob'],st:{gwB:'dead'},e:[['alice','gwA'],['gwA','registry'],['gwA','store'],['gwB','bob','x'],['bob','gwC'],['gwC','store'],['gwC','registry']],m:['재접속 1초','3,000만','없음','seq 순번'],
 x:'게이트웨이 B가 갑자기 멈추면 지호의 연결도 함께 끊깁니다. 지호의 앱은 하트비트가 끊긴 것을 알아채고 게이트웨이 C에 다시 접속한 뒤, 레지스트리의 위치를 고치고 마지막 seq 이후 메시지를 받아 갑니다.',
 k:'원본은 저장소에 있고, 게이트웨이는 언제든 바꿔 끼울 수 있는 통로입니다. 그래서 서버 하나가 죽어도 메시지는 하나도 사라지지 않습니다.',
 f:[{n:['gwB','Server down']},{w:350},{n:['bob','Disconnected']},['bob','gwC','Reconnect'],['gwC','registry','Jiho = C'],['gwC','store','After seq 41?'],['store','gwC','42 · 43 · 44','ack'],['gwC','bob','3 messages','ack'],{n:['bob','Fully restored']}]}];
const MLAB=['전달 지연','동시 연결','유실 위험','순서 보장'];
"""

out.update({
    "chat": lesson(TPL, title="채팅 시스템 설계", h1="채팅 시스템 설계",
                   lead="메시지가 사라지지 않고, 순서대로, 딱 한 번만 도착하게 만드는 7단계. 단계를 넘기며 메시지가 실제로 어디를 지나가는지 보세요.",
                   aria="채팅 시스템 구성도", note="수치는 설명을 위한 예시 규모입니다.",
                   rtitle="Designing a Chat System", data=CHAT),
})
