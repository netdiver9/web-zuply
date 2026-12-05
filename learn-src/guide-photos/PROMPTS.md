# 구도 가이드 실사 사진 만들기

카드마다 AI 이미지 생성 도구(ChatGPT, Gemini 등)에 아래 문구를 넣어 사진을 만들고, 정해진 파일 이름으로 저장한다.

## 저장 위치

| 가이드 | 폴더 | 파일 이름 |
|---|---|---|
| 두 사람 구도 가이드 | `learn-src/guide-photos/duo-guide/` | `01.png` … `12.png` |
| 구도 가이드 | `learn-src/guide-photos/composition-guide/` | `01.png` … `12.png` |

- jpg, png, webp 모두 된다. 세로 2:3이 아니어도 가운데를 잘라 맞춘다.
- 넣은 뒤 `python3 learn-src/builder/build_guides.py`를 실행하면 사진이 있는 카드만 실사로 바뀐다. 없는 카드는 일러스트 그대로다.

## 잘 만드는 요령

1. **같은 사람 유지**: 첫 장(01)을 만든 뒤, 다음 장부터는 그 사진을 첨부하고 "같은 두 사람으로"라고 덧붙인다.
2. **비율**: 모든 장을 세로 2:3(예: 1024 × 1536)으로 만든다.
3. **구도가 핵심**: 문구의 위치 설명(왼쪽 1/3, 화면 아래쪽 등)이 맞는지 확인하고, 틀리면 그 부분만 다시 요청한다.
4. **글자 없음**: 사진 속에 글자, 로고, 워터마크가 들어가면 다시 만든다.
5. **실존 인물 금지**: 연예인이나 실제 인물을 닮게 하지 않는다.

## 공통 문구 (모든 장 앞에 붙인다)

```
Photorealistic lifestyle photo, natural light, looks like it was shot on a modern smartphone,
vertical 2:3 aspect ratio, no text, no logos, no watermark.
```

### 두 사람 구도 가이드의 인물 (01–12 공통)

```
The same Korean couple in their late 20s in every image.
Woman: shoulder-length wavy dark brown hair, light sage-green cardigan over a white T-shirt, cream wide-leg trousers, white sneakers.
Man: short black hair, light gray crewneck sweatshirt, navy chinos, white sneakers.
Natural, relaxed expressions.
```

### 구도 가이드의 인물 (사람이 나오는 장)

```
A Korean woman in her late 20s with a short black bob, mustard-yellow light jacket, white T-shirt, light blue jeans, white sneakers.
```

---

## 두 사람 구도 가이드 (`duo-guide`)

| 번호 | 카드 | 문구 |
|---|---|---|
| 01 | 어깨 나란히 | Full-body shot of the couple standing side by side, shoulders touching, centered in the frame, both smiling at the camera, against a plain warm-beige wall, soft even light, eye-level camera. |
| 02 | 둘을 한쪽 1/3에 | Wide shot in a green park with hills in the distance. The couple stands together, small in the frame (about one quarter of the frame height), placed on the right third of the image; the left two thirds show open lawn and sky. |
| 03 | 앞뒤로 비켜서기 | The woman stands in the foreground on the left, sharp and in focus, smiling at the camera, framed from mid-thigh up; the man stands one step behind her on the right, softly out of focus. Shallow depth of field, park background. |
| 04 | 마주 보기 | Close-up from the chest up: the couple faces each other in profile and looks into each other's eyes, smiling, woman on the left, man on the right, softly blurred green park background. |
| 05 | 같은 곳 바라보기 | The couple stands on the right side of the frame on a seaside promenade, both looking toward the left at the sea; open space on the left side of the frame in the direction they are looking. Calm sea and clear sky. |
| 06 | 손잡고 걸어오기 | Full-body shot of the couple walking toward the camera hand in hand on a tree-lined path, laughing naturally, centered, path lines leading into the distance behind them. |
| 07 | 뒷모습과 큰 풍경 | Seen from behind, the couple stands holding hands on a sandy beach looking at the sea; they are small in the lower part of the frame and the sky fills the upper two thirds. |
| 08 | 문 안의 두 사람 | Shot from outside a dark wooden arched doorway; the couple stands in the bright garden beyond, centered inside the arch, which frames them on all sides like a picture frame. |
| 09 | 길 끝의 두 사람 | A long straight wooden boardwalk lined with trees; the couple stands small at the far end where the lines of the boardwalk converge, centered. Strong one-point perspective. |
| 10 | 앉고 서기 | The woman sits on a wooden park bench on the left, smiling at the camera; the man stands beside the bench on the right, looking down at her. Their heads form a diagonal. |
| 11 | 노을 실루엣 | Backlit at sunset on a beach: the couple stands facing each other as dark silhouettes against an orange and purple sky, the setting sun between them near the horizon. Exposed for the sky. |
| 12 | 셀카는 살짝 위에서 | Selfie-style close-up taken from slightly above eye level: the couple presses their cheeks together and smiles up at the camera, faces fill the frame, softly blurred park behind. (No phone visible in the frame.) |

## 구도 가이드 (`composition-guide`)

| 번호 | 카드 | 문구 |
|---|---|---|
| 01 | 삼분할 | The woman stands on a green hill on the right third of the frame, looking toward the left; her face sits near the upper-right third intersection; open sky and distant hills on the left. |
| 02 | 가운데 대칭 | Perfectly symmetrical view through a long white corridor with arched doorways; the woman stands exactly in the center at the far end. Camera at the center line, level. |
| 03 | 수평선 1/3 | Calm sea and sky only, no people. The horizon is perfectly level and sits on the lower third line; dramatic clouds fill the upper two thirds. |
| 04 | 대각선 | An outdoor concrete staircase running diagonally from the bottom left to the top right of the frame, with a metal handrail; the woman walks up near the top. |
| 05 | 리딩 라인 | A straight road lined with tall trees on both sides; the lines of the road converge at the center of the frame where the woman walks away, small. |
| 06 | 액자 구도 | Shot through an old stone archway; the woman stands in a sunlit garden beyond, centered and framed by the dark arch. |
| 07 | 큰 여백 | Minimal composition: the woman is very small near the bottom right of the frame on a pale beach; a huge empty pale sky fills most of the frame. |
| 08 | 반영 | After the rain in a city plaza: the woman stands on wet pavement and her full reflection appears in a large puddle in the lower half of the frame; buildings behind. Camera low, close to the puddle. |
| 09 | 반복과 패턴 | A row of identical trees (or identical blue doors) repeating across the frame; the woman in a red jacket instead of yellow stands in front of one of them on the right, the only element that breaks the pattern. |
| 10 | 전경 넣기 | Blurred pink and yellow flowers in the bottom-left foreground; behind them, in focus, the woman stands in a park with hills in the distance. |
| 11 | 낮은 앵글 | Very low angle from knee height looking up at the woman standing on grass; she looks tall, and the background is mostly blue sky. |
| 12 | 위에서 내려 찍기 | Flat lay shot from directly above a wooden table: a plate of pasta in the center, a cup of latte with latte art at the top right, a fork on the left, a small flower and a folded napkin, neatly arranged. No people. |

## 넣은 뒤 할 일

```bash
python3 learn-src/builder/build_guides.py          # 사진 연결
```

인스타용 이미지도 다시 뽑으려면 Claude에게 "가이드 인스타 이미지 다시 만들어줘"라고 하면 된다.

## 알아 둘 점

- 인스타그램은 AI로 만든 사실적인 이미지에 "AI 정보" 표시를 요구할 수 있다. 올릴 때 표시 여부를 확인한다.
- 생성 도구마다 이용 약관이 다르다. 상업적 이용이 허용되는 도구와 요금제인지 확인한다.
