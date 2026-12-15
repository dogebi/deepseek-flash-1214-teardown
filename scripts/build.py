#!/usr/bin/env python3
"""deepseek-flash-1214-teardown — DeepSeek V4.1-Flash 12월(1214) 판 롱폼 리뷰 해부, 4개 언어."""
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = "xDugLObvJKA"
DATE = "2026.12.15"
CHANNEL = "AI-Native Software Engineer"
SLUG = "deepseek-flash-1214-teardown"
BASE = f"https://dogebi.github.io/{SLUG}/"

T = {
"ko": {
 "title": "DeepSeek Flash 12월 판: 이름은 그대로, 모델이 바뀌었다 — 영상 해부",
 "desc": "DeepSeek V4.1-Flash 12월(1214) 체크포인트를 다룬 6:49 리뷰 영상의 대본 구조, 슬라이드 템플릿, 표 읽기와 근거 표기 방식을 정리한 해부 노트.",
 "kicker": "영상 해부 노트 · 모델 리뷰",
 "h1a": "같은 이름,", "h1b": "바뀐 모델", "h1e": "DeepSeek Flash 12월 판",
 "lede": "DeepSeek V4.1-Flash 12월(1214) 판을 다룬 6분 49초 롱폼 리뷰. 영상은 발표 점수(터미널 39.2→61.1)를 자랑하기보다 표의 각주와 같은 이름 뒤에서 바뀐 모델, 무인 실행 권한을 먼저 읽으라고 말한다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "대상"},
 "subjects": "V4.1-Flash 1214 · Terminal-Bench 4.1 · OSWorld V2.1 · Computer Use",
 "toc_title": "목차",
 "toc": [["s1", "한 줄 결론"], ["s2", "무엇이 나왔나"], ["s3", "발표 점수"], ["s4", "표 읽기"], ["s5", "별칭·병렬 호출·컴퓨터 조작"], ["s6", "권한과 해석"], ["s7", "영상 해부"], ["script", "대본"]],
 "s1": {"h": "한 줄 결론",
   "p": "딥시크가 12월 14일 V4.1-Flash 12월(1214) 판을 공개했다. API 모델 이름 deepseek-flash 와 가격은 그대로인데, 그 이름 뒤에서 응답하는 모델이 웹·앱·API 모두 같은 날 바뀌었다. 새 판은 컴퓨터 조작과 병렬 도구 호출을 앞세우고, 영상은 점수 자체보다 점수표를 읽는 법과 무인 실행 권한 설계를 먼저 보자고 말한다.",
   "k": [["61.1", "Terminal-Bench 4.1 (10월 판 39.2)"], ["46.5", "Terminal-Bench Science (11.3 →)"], ["65.7", "THU-ResearchMath (42.7 →)"], ["6:49", "영상 길이 · 챕터 12개"]],
   "note": "수치는 모두 영상이 인용한 DeepSeek 자체 측정값입니다. 영상 내레이션·화면 기준."},
 "s2": {"h": "무엇이 나왔나",
   "p": "영상의 스펙 표는 짧다. 날짜, 라이선스, 컨텍스트, 칩, 그리고 딥시크가 스스로 인정한 격차까지 한 장에 담는다. 뒤에서 나오는 거의 모든 논의가 이 다섯 줄 위에 얹힌다.",
   "rows": [
     ["공개", "2026-12-14 · V4.1-Flash 1214 (12월 판)"],
     ["배포", "웹·앱·API가 같은 날 새 모델로 교체"],
     ["가중치", "MIT 라이선스 · 허깅페이스 공개"],
     ["컨텍스트", "100만 토큰"],
     ["학습", "엔비디아 GPU + 어센드 칩"],
     ["자체 평가", "최상위 독점 모델과는 아직 격차가 있다고 발표문에 적음"]
   ]},
 "s3": {"h": "발표 점수 — 모두 자체 측정",
   "p": "영상은 점수를 읽기 전에 “모두 딥시크가 직접 잰 숫자”라는 점을 먼저 짚는다. 코딩 에이전트 점수는 자체 하네스가 아니라 Claude Code에서 쟀다는 각주도 소개한다.",
   "th": ["벤치마크", "10월 판", "12월 판", "비교 모델"],
   "tr": [
     ["Terminal-Bench 4.1", "39.2", "61.1", "GPT 6.2 Sol 61.5 · Opus 66.4 · 클로드 계열 68.2"],
     ["Terminal-Bench Science", "11.3", "46.5", "GPT 67.1 · Opus 63.3"],
     ["THU-ResearchMath", "42.7", "65.7", "GPT 86.2 · Opus 81.3"],
     ["OSWorld V2.1 (별표 부분집합 82문제)", "74.9", "83.3", "GPT 75.5 · Opus 87.2"]
   ],
   "charts": ["ref01", "ref02", "ref03"],
   "chartcap": {"ref01": "터미널 작업은 GPT 6.2 Sol과 거의 같아졌고 Opus 5.5가 앞선다.", "ref02": "컴퓨터 조작은 별표가 붙은 점수끼리만 비교한다.", "ref03": "연구 수준 수학은 아직 격차가 크다."}},
 "s4": {"h": "표 읽기 — 각주가 시험지를 바꾼다",
   "p": "OSWorld V2.1의 별표는 “인터넷이 없는 82문제 부분집합”에서 잰 값이다. 모델이 답을 검색하지 못하게 하려는 설정이고, 별표가 없는 Minimax·Kimi 점수는 각 회사 보고서에서 가져온 값이다. 같은 표 안에 두 가지 시험지가 섞여 있는 셈이다.",
   "p2": "별표끼리만 모으면 12월 판 83.3 · 10월 판 74.9 · GPT 75.5 · Opus 87.2다. 벤치마크 버전도 봐야 한다 — 10월 판이 처음 나왔을 때 Terminal-Bench 4.0 점수는 42.3이었고, 이번 표의 39.2는 4.1로 다시 잰 값이다.",
   "p3": "또 하나, 병렬 도구 호출의 이득은 종단 시간 감소인데 발표 그림에는 구체적인 시간 숫자가 없다. 영상은 “그림에만 있어서 오늘은 말하지 않겠다”고 선을 긋는다.",
   "quote": ["점수표는 각주부터 읽습니다. 어떤 하네스로 쟀는지, 별표는 무엇인지, 벤치마크 버전은 몇인지.", "05:44 해석 1"]},
 "s5": {"h": "별칭·병렬 호출·컴퓨터 조작",
   "p": "병렬 도구 호출은 같은 출력 길이로 도구 결과를 기다리는 왕복을 줄여 종단 시간을 줄인다. 파일 세 개를 순차로 부르면 왕복이 세 번이지만 한 번에 부르면 기다림이 한 번으로 줄어든다. 발표 그래프 축도 “점수 대 비용”에서 “점수 대 걸린 시간”으로 바뀌었다.",
   "p2": "가격표의 공식 모델 이름은 deepseek-flash 와 deepseek-v4-pro 두 개다. deepseek-flash 뒤에서는 이제 12월 판이 응답하고, 옛 이름 deepseek-v4-flash 요청도 12월 판이 처리한다. 날짜가 붙은 이름이 없어서 “같은 코드가 어느 날부터 다른 모델에게 가는” 상황이 되고, 영상은 여러분의 작업에서도 점수가 오르는 쪽인지 따로 확인하라고 말한다.",
   "p3": "컴퓨터 조작은 12월 판부터 지원되며 10월 판과 V4 Pro는 “권하지 않는다”고 한다. 모델은 앱 창을 보고 누를 곳과 칠 것을 정하고, 실제 조작은 클라이언트가 해서 결과를 다시 모델에 돌려준다. DeepSeek Harness 내장 플러그인은 기본 꺼짐, Codex는 메시지 창에서 컴퓨터 도구, Claude Code·Cursor는 MCP 서버를 붙여야 한다."},
 "s6": {"h": "권한 설계와 해석 4가지",
   "p": "에이전트는 사용자가 승인한 앱만 조작한다. MCP 서버로 붙이면 기본은 앱마다 접근을 물어보는 방식이다. 그런데 Claude Code를 무인으로 돌리면 물어볼 사람이 없고, 동의 설정을 허용으로 바꾸면 그 연결의 모든 앱 접근 요청이 자동 승인된다. 영상은 가이드도 모든 요청을 자동 승인하려는 경우에만 그렇게 하라고 적었다는 점, 승인 전에 이용약관이 자동화를 허용하는지 확인하라는 점을 강조한다.",
   "p2": "후반부는 발표와 해석을 분리한다. 딥시크는 12월 판이 커널 작성·프레임워크 설계 같은 자기 학습 능력을 키웠다고 하고 내부 벤치마크 두 개를 만들었다고 하지만, 바깥에서 확인할 수 없는 내부 벤치마크라 방향 정도로 읽어야 한다.",
   "ul": ["점수표는 각주부터 읽는다 — 하네스, 별표, 벤치마크 버전.",
          "점수와 함께 걸린 시간을 재고, 읽기 도구와 쓰기 도구는 나눠 둔다.",
          "별칭 뒤의 모델은 바뀐다 — 자주 쓰는 과제 묶음으로 재측정한다.",
          "무인 조작의 허용 범위는 그 연결의 모든 앱 — 조작할 앱이 적은 전용 환경에서 돌린다."],
   "quote": ["여러분의 파이프라인은 이름 뒤에 모델이 바뀐 걸 알아챌 수 있을까요?", "06:41 정리"]},
 "s7": {"h": "영상 해부 — 슬라이드와 12챕터",
   "p": "영상은 얼굴 없이 어두운 슬라이드, 표, 가로 막대 차트만으로 6분 49초를 버틴다. 상단 좌측에 러닝 헤더(“DeepSeek Flash / 이름은 그대로, 모델이 바뀌었다”)가 고정되고, 슬라이드 유형은 타이틀 카드·키-값 카드·큰 숫자 비교·가로 막대·각주 표·권한 다이어그램 6종이다.",
   "p2": "챕터 12개가 설명란에 있고 슬라이드 전환과 대체로 맞는다. 강점은 주장과 출처의 분리, 벤치마크 각주 읽기, 불리한 사실 공개다. 약점은 정적인 화면, 높은 정보 밀도, 자동 자막의 고유명사 오인식(“GPT-4의 61.5”로 받아쓰지만 설명란은 GPT 6.2 Sol), 긴 정보 나열형 제목, 설명란에 구독 유도가 없다는 점이다.",
   "chap": [["00:00", "DeepSeek Flash: 이름은 그대로, 모델이 바뀌었다"], ["00:25", "무엇이 나왔나"], ["00:53", "발표 점수: 10월 판 → 12월 판"], ["01:22", "다른 모델과 나란히"], ["01:56", "표 읽기: 별표 하나가 시험지를 바꾼다"], ["02:43", "병렬 도구 호출: 점수보다 걸린 시간"], ["03:19", "같은 이름, 다른 모델"], ["03:59", "컴퓨터 조작"], ["04:37", "권한 설계: 승인한 앱만, 무인이면?"], ["05:14", "자기 학습을 돕는 모델?"], ["05:41", "저희 해석 4가지"], ["06:23", "정리"]],
   "figs": [
     ["thumb.jpg", "", "썸네일 — 제목과 같은 정보 나열형 카드"],
     ["grid_0.jpg", "00:00–01:30", "타이틀 카드, 용어 박스, '무엇이 나왔나' 카드, 39.2 → 61.1 비교"],
     ["grid_1.jpg", "01:30–03:00", "경쟁 모델 막대 차트, 각주 달린 OSWorld 표, 표 읽기, 병렬 호출"],
     ["grid_2.jpg", "03:00–04:30", "'같은 이름' 가격표 별칭 표, 컴퓨터 조작 동작, 스택별 지원 방식"],
     ["grid_3.jpg", "04:30–06:00", "무인 실행 동의 설정 경고, 권한 흐름, 자기 학습 방향"],
     ["grid_4.jpg", "06:00–06:49", "해석 4가지 카드, 점수 요약, 질문형 클로징, 페이드아웃"]
   ],
   "note": "프레임은 YouTube 스토리보드 타일(약 4.5초 간격, 320×180)을 시간 순으로 이은 것입니다. 고화질 포맷은 PO 토큰 차단으로 확인하지 못했고, 자막의 '클로드 68.2'는 설명란에 대응 모델명이 없어 확정하지 않았습니다."},
 "script": {"h": "전체 스크립트", "p": "YouTube 자동 자막을 정리한 원문(한국어)입니다. 고유명사 오인식 구간이 있으니 본문과 대조해 읽으세요.", "open": "스크립트 펼치기"},
 "srcnote": "원본 영상과 대본은 AI-Native Software Engineer의 것입니다. 수치와 화면을 인용해 정리한 노트이며 원본 mp4는 배포하지 않습니다. 권리자 요청 시 내리겠습니다.",
 "footer": ["원본 영상: AI-Native Software Engineer", "수치는 영상 내레이션·화면과 발표문 인용입니다."],
},
"en": {
 "title": "DeepSeek Flash December update: same name, new model — video teardown",
 "desc": "Teardown of a 6:49 review of DeepSeek V4.1-Flash December (1214) checkpoint: script structure, slide template, how to read its benchmark footnotes, and how it separates claims from evidence.",
 "kicker": "VIDEO TEARDOWN · MODEL REVIEW",
 "h1a": "Same name,", "h1b": "new model", "h1e": "DeepSeek Flash, December",
 "lede": "A 6:49 long-form review of DeepSeek V4.1-Flash's December (1214) checkpoint. Rather than bragging about the scores (terminal 39.2→61.1), the video asks you to read the footnotes, the model swap behind an unchanged alias, and the permission model for unattended computer use.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Subject"},
 "subjects": "V4.1-Flash 1214 · Terminal-Bench 4.1 · OSWorld V2.1 · Computer Use",
 "toc_title": "Contents",
 "toc": [["s1", "Verdict"], ["s2", "What shipped"], ["s3", "Reported scores"], ["s4", "Reading the table"], ["s5", "Alias, parallel calls, computer use"], ["s6", "Permissions and four readings"], ["s7", "Video anatomy"], ["script", "Transcript"]],
 "s1": {"h": "One-line verdict",
   "p": "On 14 December DeepSeek released the December (1214) checkpoint of V4.1-Flash. The API model name deepseek-flash and its price stayed the same, but the model answering behind that name was swapped on web, app and API on the same day. The update leans on computer use and parallel tool calls; the video argues you should read the footnotes and the permission design before the headline scores.",
   "k": [["61.1", "Terminal-Bench 4.1 (October: 39.2)"], ["46.5", "Terminal-Bench Science (from 11.3)"], ["65.7", "THU-ResearchMath (from 42.7)"], ["6:49", "running time · 12 chapters"]],
   "note": "All figures are DeepSeek's own measurements as quoted in the video — narration and on-screen."},
 "s2": {"h": "What shipped",
   "p": "The spec table is short: date, licence, context, silicon, and the gap DeepSeek admits to. Almost everything later in the video rests on these five rows.",
   "rows": [["Release", "2026-12-14 · V4.1-Flash 1214 (December)"],
            ["Distribution", "web, app and API switched the same day"],
            ["Weights", "MIT licence · on Hugging Face"],
            ["Context", "1 million tokens"],
            ["Training", "NVIDIA GPUs + Ascend chips"],
            ["Self-assessment", "the release notes admit a remaining gap to top proprietary models"]]},
 "s3": {"h": "Reported scores — all self-measured",
   "p": "Before any number the video notes they are all DeepSeek's own measurements. It also surfaces the footnote that coding-agent scores were measured in a Claude Code harness, not their own.",
   "th": ["Benchmark", "October", "December", "Compared with"],
   "tr": [["Terminal-Bench 4.1", "39.2", "61.1", "GPT 6.2 Sol 61.5 · Opus 66.4 · Claude 68.2"],
          ["Terminal-Bench Science", "11.3", "46.5", "GPT 67.1 · Opus 63.3"],
          ["THU-ResearchMath", "42.7", "65.7", "GPT 86.2 · Opus 81.3"],
          ["OSWorld V2.1 (starred 82-task subset)", "74.9", "83.3", "GPT 75.5 · Opus 87.2"]],
   "charts": ["ref01", "ref02", "ref03"],
   "chartcap": {"ref01": "Terminal work now matches GPT 6.2 Sol; Opus 5.5 is still ahead.", "ref02": "Computer use can only be compared star to star.", "ref03": "Research-level maths still lags well behind."}},
 "s4": {"h": "Reading the table — a footnote swaps the exam",
   "p": "The star on OSWorld V2.1 means the 82-task subset with no internet — a setting meant to stop the model looking up answers. Unstarred Minimax and Kimi numbers come from those companies' own reports, so one table mixes two different exams.",
   "p2": "Starred rows only: December 83.3 · October 74.9 · GPT 75.5 · Opus 87.2. Benchmark versions matter too — when the October checkpoint launched, Terminal-Bench 4.0 scored 42.3; the 39.2 in this table is a re-run on 4.1.",
   "p3": "One more: the gain from parallel tool calls is wall-clock time, and the numbers live only in a figure. The video draws a line — it will not quote times it cannot read off the slide.",
   "quote": ["Read a score table from its footnotes: which harness, what the star means, which benchmark version.", "05:44, reading 1"]},
 "s5": {"h": "Alias, parallel calls, computer use",
   "p": "Parallel tool calling keeps output length similar while cutting the round-trips spent waiting for tool results. Three files read one at a time is three waits; called together it is one. The release graph's axis moves from score-versus-cost to score-versus-time.",
   "p2": "The price list has two official names: deepseek-flash and deepseek-v4-pro. deepseek-flash now answers with the December checkpoint, and legacy deepseek-v4-flash requests are handled by it too. There is no dated name, so the same code silently starts reaching a different model — check your own workload separately rather than assuming scores went up.",
   "p3": "Computer use starts with the December checkpoint; October and V4 Pro are explicitly not recommended for it. The model looks at app windows and decides where to click and what to type; the client performs the action and returns the result. The built-in DeepSeek Harness plugin is off by default, Codex exposes computer tools in its message window, and Claude Code or Cursor needs an MCP server."},
 "s6": {"h": "Permission design and four readings",
   "p": "The agent can only touch apps the user has approved. Over MCP the default is to ask per app. In unattended runs nobody is there to answer, and turning consent to allow auto-approves every app-access request on that connection. The video stresses the guide only says to do that when you intend to auto-approve everything, and to check first whether the app's terms allow automation.",
   "p2": "The closing separates release from interpretation. DeepSeek says the December checkpoint grew self-improvement skills — kernel writing, framework design — and built two internal benchmarks, but those cannot be checked from outside and should be read as direction only.",
   "ul": ["Read score tables from the footnotes — harness, star, benchmark version.",
          "Measure wall-clock time too, and separate read tools from write tools.",
          "The model behind an alias changes — re-run a fixed task set when it does.",
          "Unattended computer use allows every app on that connection — use a dedicated environment."],
   "quote": ["Can your pipeline tell that the model behind the name changed?", "06:41, wrap-up"]},
 "s7": {"h": "Video anatomy — slides and 12 chapters",
   "p": "No face, only dark slides, tables and horizontal bars for 6:49. A running header sits top-left ('DeepSeek Flash / 이름은 그대로, 모델이 바뀌었다') and six slide types repeat: title card, key-value card, big-number comparison, bar chart, footnote table, permission diagram.",
   "p2": "Twelve chapters match the slide changes. Strengths: claims separated from sources, benchmark footnotes read aloud, inconvenient facts kept. Weaknesses: static visuals, dense slides, proper-noun mistranscription in auto captions ('GPT-4's 61.5' versus GPT 6.2 Sol in the description), a keyword-stuffed title, and no subscribe/comment call to action.",
   "chap": [["00:00", "DeepSeek Flash: same name, new model"], ["00:25", "What shipped"], ["00:53", "Reported scores: October → December"], ["01:22", "Side by side with other models"], ["01:56", "Reading the table: one star swaps the exam"], ["02:43", "Parallel tool calls: time, not score"], ["03:19", "Same name, different model"], ["03:59", "Computer use"], ["04:37", "Permission design: approved apps only, what if unattended?"], ["05:14", "A model that helps train models?"], ["05:41", "Our four readings"], ["06:23", "Wrap-up"]],
   "figs": [["thumb.jpg", "", "Thumbnail — the same keyword-stuffed title card"],
            ["grid_0.jpg", "00:00–01:30", "Title card, term boxes, what-shipped card, 39.2 → 61.1 comparison"],
            ["grid_1.jpg", "01:30–03:00", "Competitor bar chart, OSWorld table with footnotes, parallel-call diagram"],
            ["grid_2.jpg", "03:00–04:30", "Alias price list, computer-use mechanics, support per stack"],
            ["grid_3.jpg", "04:30–06:00", "Unattended consent warning, permission flow, self-improvement"],
            ["grid_4.jpg", "06:00–06:49", "Four readings, score summary, question close, fade out"]],
   "note": "Frames are YouTube storyboard tiles (~4.5 s apart, 320×180) stitched in time order. The high-quality format was behind a PO-token check, and the auto-caption's 'Claude 68.2' has no matching model name in the description."},
 "script": {"h": "Full transcript", "p": "The original Korean auto-captions, cleaned into paragraphs. Check proper nouns against the body text.", "open": "Open transcript"},
 "srcnote": "The video and transcript belong to AI-Native Software Engineer. This note quotes figures and frames and does not host the original mp4. Removed on request from the rights holder.",
 "footer": ["Source: AI-Native Software Engineer", "Figures quoted from narration, on-screen graphics and the release notes."],
},
"zh": {
 "title": "DeepSeek Flash 12 月版：名字不变，模型已换 — 视频拆解",
 "desc": "对 6 分 49 秒 DeepSeek V4.1-Flash 12 月（1214）检查点评测视频的拆解：脚本结构、幻灯片模板、如何读分数表的脚注，以及它如何区分主张与证据。",
 "kicker": "视频拆解 · 模型评测",
 "h1a": "名字不变，", "h1b": "模型已换", "h1e": "DeepSeek Flash 12 月版",
 "lede": "6 分 49 秒的 DeepSeek V4.1-Flash 12 月（1214）检查点评测长视频。它不炫耀分数（终端 39.2→61.1），而先提醒读脚注、同名别名背后被替换的模型，以及无人值守的执行权限。",
 "meta": {"src": "原视频", "pub": "发布", "sub": "对象"},
 "subjects": "V4.1-Flash 1214 · Terminal-Bench 4.1 · OSWorld V2.1 · Computer Use",
 "toc_title": "目录",
 "toc": [["s1", "一句话结论"], ["s2", "发布了什么"], ["s3", "公布分数"], ["s4", "读表"], ["s5", "别名·并行调用·电脑操作"], ["s6", "权限与四点解读"], ["s7", "视频结构"], ["script", "脚本"]],
 "s1": {"h": "一句话结论",
   "p": "DeepSeek 于 12 月 14 日发布 V4.1-Flash 12 月（1214）版。API 模型名 deepseek-flash 与价格不变，但网页、应用、API 在同一天都换成了新模型。新版本主打电脑操作与并行工具调用；视频主张先看脚注和无人值守权限设计，再看分数。",
   "k": [["61.1", "Terminal-Bench 4.1（10 月版 39.2）"], ["46.5", "Terminal-Bench Science（11.3 →）"], ["65.7", "THU-ResearchMath（42.7 →）"], ["6:49", "视频长度 · 12 个章节"]],
   "note": "所有数字均为视频引用的 DeepSeek 自测值（旁白与画面）。"},
 "s2": {"h": "发布了什么",
   "p": "规格表很短：日期、许可、上下文、芯片，以及官方承认的差距。后面的讨论几乎都建立在这五行之上。",
   "rows": [["发布", "2026-12-14 · V4.1-Flash 1214（12 月版）"],
            ["分发", "网页、应用、API 同一天切换"],
            ["权重", "MIT 许可 · Hugging Face 公开"],
            ["上下文", "100 万 token"],
            ["训练", "NVIDIA GPU + Ascend 芯片"],
            ["自评", "发布说明承认与顶级闭源模型仍有差距"]]},
 "s3": {"h": "公布分数 — 均为自测",
   "p": "在给出数字之前，视频先强调它们都是 DeepSeek 自己测的；并提到脚注：编程代理分数是在 Claude Code 框架中测得，而非自家框架。",
   "th": ["基准", "10 月版", "12 月版", "对比模型"],
   "tr": [["Terminal-Bench 4.1", "39.2", "61.1", "GPT 6.2 Sol 61.5 · Opus 66.4 · Claude 系 68.2"],
          ["Terminal-Bench Science", "11.3", "46.5", "GPT 67.1 · Opus 63.3"],
          ["THU-ResearchMath", "42.7", "65.7", "GPT 86.2 · Opus 81.3"],
          ["OSWorld V2.1（星号 82 题子集）", "74.9", "83.3", "GPT 75.5 · Opus 87.2"]],
   "charts": ["ref01", "ref02", "ref03"],
   "chartcap": {"ref01": "终端任务已接近 GPT 6.2 Sol，Opus 5.5 仍领先。", "ref02": "电脑操作只能星号对星号比较。", "ref03": "研究级数学仍有较大差距。"}},
 "s4": {"h": "读表 — 脚注换了考卷",
   "p": "OSWorld V2.1 的星号表示“无网络的 82 题子集”，用于防止模型查答案。没有星号的 Minimax、Kimi 分数来自各自公司的报告，同一张表里混了两套考卷。",
   "p2": "只比星号项：12 月版 83.3 · 10 月版 74.9 · GPT 75.5 · Opus 87.2。基准版本也要看——10 月版刚发布时 Terminal-Bench 4.0 得 42.3，本次表中的 39.2 是在 4.1 上重测的。",
   "p3": "另外，并行工具调用的收益是端到端时间，但具体时间只存在于图里。视频划清界限：图里读不到的数字，今天不念。",
   "quote": ["先读分数表的脚注：用的是什么框架、星号是什么、基准是哪个版本。", "05:44 解读一"]},
 "s5": {"h": "别名·并行调用·电脑操作",
   "p": "并行工具调用在输出长度相近的情况下，减少等待工具结果的往返次数。读三个文件，逐个调用要等三次；一起调用只等一次。发布图表的横轴也从“分数对成本”换成了“分数对耗时”。",
   "p2": "价格表里的官方模型名只有 deepseek-flash 与 deepseek-v4-pro。deepseek-flash 现在由 12 月版应答，旧名 deepseek-v4-flash 的请求也由 12 月版处理。没有带日期的名字，所以同一段代码迟早会悄悄连到另一个模型——视频提醒要单独验证自己的工作负载。",
   "p3": "电脑操作从 12 月版开始支持，10 月版与 V4 Pro 明确“不推荐”。模型看应用窗口决定点哪里、输入什么，实际操作由客户端执行并回传结果。DeepSeek Harness 内置插件默认关闭，Codex 在消息窗口中选择电脑工具，Claude Code、Cursor 需要挂 MCP 服务器。"},
 "s6": {"h": "权限设计与四点解读",
   "p": "代理只能操作使用者批准的应用。通过 MCP 接入时默认逐应用询问。无人值守运行时没人可回答，把同意设置改为允许，就会自动批准该连接的所有应用访问请求。视频强调指南只在打算自动批准全部请求时才这么写，并建议先确认应用条款是否允许自动化。",
   "p2": "后半部分把发布与解读分开。DeepSeek 称 12 月版提升了自我学习能力（内核编写、框架设计）并做了两个内部基准，但这些外部无法验证，只能当方向看。",
   "ul": ["读分数表先读脚注——框架、星号、基准版本。",
        "同时测量耗时，并把读类工具与写类工具分开。",
        "别名背后的模型会变——固定任务集重新测。",
        "无人值守的授权范围是整个连接的所有应用——放到专用环境里跑。"],
   "quote": ["你的流水线能发现名字背后的模型被换了吗？", "06:41 总结"]},
 "s7": {"h": "视频结构 — 幻灯片与 12 章节",
   "p": "全程无真人出镜，只用深色幻灯片、表格和横向条形图撑起 6 分 49 秒。左上角固定页眉（“DeepSeek Flash / 이름은 그대로, 모델이 바뀌었다”），幻灯片有 6 种：标题卡、键值卡、大数字对比、条形图、带脚注的表、权限流程图。",
   "p2": "说明栏有 12 个章节，基本对应页面切换。优点是主张与出处分离、逐条读基准脚注、公开不利事实。缺点是画面静止、信息密度高、自动字幕专有名词识别错误（“GPT-4 的 61.5”，说明栏为 GPT 6.2 Sol）、标题堆砌关键词、说明栏没有引导订阅。",
   "chap": [["00:00", "DeepSeek Flash：名字不变，模型已换"], ["00:25", "发布了什么"], ["00:53", "公布分数：10 月版 → 12 月版"], ["01:22", "与其他模型并列"], ["01:56", "读表：一个星号换了考卷"], ["02:43", "并行工具调用：比分数更看耗时"], ["03:19", "同名，不同模型"], ["03:59", "电脑操作"], ["04:37", "权限设计：只操作批准的应用，无人值守呢？"], ["05:14", "帮助自我训练的模型？"], ["05:41", "我们的四点解读"], ["06:23", "总结"]],
   "figs": [["thumb.jpg", "", "封面——与标题一样的信息堆砌卡"],
            ["grid_0.jpg", "00:00–01:30", "标题卡、术语框、“发布了什么”卡、39.2 → 61.1 对比"],
            ["grid_1.jpg", "01:30–03:00", "竞品条形图、带脚注的 OSWorld 表、读表、并行调用"],
            ["grid_2.jpg", "03:00–04:30", "别名价格表、电脑操作流程、各技术栈支持方式"],
            ["grid_3.jpg", "04:30–06:00", "无人值守同意警告、权限流程、自我训练方向"],
            ["grid_4.jpg", "06:00–06:49", "四点解读卡、分数总结、提问式结尾、淡出"]],
   "note": "画面取自 YouTube 故事板瓦片（约 4.5 秒间隔，320×180）按时间拼接。高画质格式因 PO token 限制未能确认；自动字幕的“Claude 68.2”在说明栏无对应模型名。"},
 "script": {"h": "完整脚本", "p": "YouTube 自动字幕整理的原韩文文本。专有名词可能有误识别，请与正文对照。", "open": "展开脚本"},
 "srcnote": "原视频与脚本归 AI-Native Software Engineer 所有。本页引用数字与画面，不托管原 mp4。权利方要求即下架。",
 "footer": ["原视频：AI-Native Software Engineer", "数字引用自旁白、画面与发布说明。"],
},
"ja": {
 "title": "DeepSeek Flash 12 月版：名前はそのまま、モデルは入れ替わった — 動画解剖",
 "desc": "6 分 49 秒の DeepSeek V4.1-Flash 12 月（1214）チェックポイント解説動画の解剖：台本構成、スライドテンプレート、スコア表の脚注の読み方、主張と根拠の分け方。",
 "kicker": "動画解剖ノート · モデルレビュー",
 "h1a": "名前はそのまま、", "h1b": "モデルは入れ替わった", "h1e": "DeepSeek Flash 12 月版",
 "lede": "DeepSeek V4.1-Flash の 12 月（1214）版を扱う 6 分 49 秒の長尺レビュー。スコア（ターミナル 39.2→61.1）を誇るより先に、脚注と同名エイリアスの裏で入れ替わったモデル、無人実行の権限設計を読むよう促す。",
 "meta": {"src": "元動画", "pub": "公開", "sub": "対象"},
 "subjects": "V4.1-Flash 1214 · Terminal-Bench 4.1 · OSWorld V2.1 · Computer Use",
 "toc_title": "目次",
 "toc": [["s1", "一行結論"], ["s2", "何が出たか"], ["s3", "発表スコア"], ["s4", "表の読み方"], ["s5", "別名・並列呼び出し・PC 操作"], ["s6", "権限と 4 つの解釈"], ["s7", "動画の解剖"], ["script", "スクリプト"]],
 "s1": {"h": "一行結論",
   "p": "DeepSeek は 12 月 14 日に V4.1-Flash の 12 月（1214）版を公開した。API のモデル名 deepseek-flash と価格は unchanged だが、その名前の裏で応答するモデルがウェブ・アプリ・API すべて同じ日に入れ替わった。新版は PC 操作と並列ツール呼び出しを前面に出し、動画はスコアより先に表の脚注と無人実行の権限設計を読めと語る。",
   "k": [["61.1", "Terminal-Bench 4.1（10 月版 39.2）"], ["46.5", "Terminal-Bench Science（11.3 →）"], ["65.7", "THU-ResearchMath（42.7 →）"], ["6:49", "動画の長さ · チャプター 12"]],
   "note": "数値はすべて動画が引用した DeepSeek 自社測定（ナレーション・画面）。"},
 "s2": {"h": "何が出たか",
   "p": "仕様表は短い。日付、ライセンス、コンテキスト、チップ、そして自ら認めた差までを 1 枚に載せる。以降の議論はほぼこの 5 行の上に乗る。",
   "rows": [["公開", "2026-12-14 · V4.1-Flash 1214（12 月版）"],
            ["配布", "ウェブ・アプリ・API が同日に新型へ切替"],
            ["重み", "MIT ライセンス · Hugging Face で公開"],
            ["コンテキスト", "100 万トークン"],
            ["学習", "NVIDIA GPU + Ascend チップ"],
            ["自己評価", "トップ独占モデルとの差はまだあると発表文に記載"]]},
 "s3": {"h": "発表スコア — すべて自社測定",
   "p": "数字の前に「すべて DeepSeek が自分で測った数値」と断る。コーディングエージェントの点は自社ハーネスではなく Claude Code で測ったという脚注も紹介する。",
   "th": ["ベンチマーク", "10 月版", "12 月版", "比較モデル"],
   "tr": [["Terminal-Bench 4.1", "39.2", "61.1", "GPT 6.2 Sol 61.5 · Opus 66.4 · Claude 系 68.2"],
          ["Terminal-Bench Science", "11.3", "46.5", "GPT 67.1 · Opus 63.3"],
          ["THU-ResearchMath", "42.7", "65.7", "GPT 86.2 · Opus 81.3"],
          ["OSWorld V2.1（星印 82 問サブセット）", "74.9", "83.3", "GPT 75.5 · Opus 87.2"]],
   "charts": ["ref01", "ref02", "ref03"],
   "chartcap": {"ref01": "ターミナル作業は GPT 6.2 Sol とほぼ同等、Opus 5.5 が上。", "ref02": "PC 操作は星印同士でだけ比較。", "ref03": "研究水準の数学はまだ差が大きい。"}},
 "s4": {"h": "表の読み方 — 脚注が試験紙を変える",
   "p": "OSWorld V2.1 の星印は「ネットなしの 82 問サブセット」で測った値。モデルが答えを検索できないようする設定で、星印のない Minimax・Kimi の点は各社の報告書の値。同じ表に 2 種類の試験紙が混在している。",
   "p2": "星印同士だけ並べると 12 月版 83.3 · 10 月版 74.9 · GPT 75.5 · Opus 87.2。ベンチマークの版も見る必要がある — 10 月版の公開時、Terminal-Bench 4.0 の点は 42.3 で、今回の 39.2 は 4.1 で測り直した値。",
   "p3": "もう一点、並列ツール呼び出しの利点は終了までの時間だが、具体的な秒数は図にしかない。動画は「図にしかないので今日は語らない」と線を引く。",
   "quote": ["スコア表は脚注から読む。どのハーネスで測ったか、星印は何か、ベンチマークの版は何か。", "05:44 解釈 1"]},
 "s5": {"h": "別名・並列呼び出し・PC 操作",
   "p": "並列ツール呼び出しは出力長をほぼ同じに保ちつつ、ツール結果を待つ往復を減らして終了時間を縮める。ファイル 3 つを順に呼べば往復 3 回、一度に呼べば待ちは 1 回。発表グラフの軸も「スコア対コスト」から「スコア対所要時間」へ変わった。",
   "p2": "価格表の公式モデル名は deepseek-flash と deepseek-v4-pro の 2 つ。deepseek-flash の裏では 12 月版が応答し、旧名 deepseek-v4-flash の要求も 12 月版が処理する。日付付きの名前がないため、同じコードがいつからか別のモデルへ向かう。自分の作業でも別途確認せよと動画は言う。",
   "p3": "PC 操作は 12 月版から対応し、10 月版と V4 Pro は「勧めない」と明記。モデルはアプリ画面を見てクリック位置と入力を決め、実際の操作はクライアントが行い結果を返す。DeepSeek Harness の内蔵プラグインは既定でオフ、Codex はメッセージ画面からコンピュータツール、Claude Code・Cursor は MCP サーバーが必要。"},
 "s6": {"h": "権限設計と 4 つの解釈",
   "p": "エージェントはユーザーが承認したアプリだけを操作する。MCP 接続では既定でアプリごとに尋ねる。無人実行では答える人がおらず、同意設定を許可に変えるとその接続の全アプリアクセス要求が自動承認される。動画は、ガイドも全要求の自動承認を意図する場合のみそう書いていること、承認前に利用規約が自動化を許すか確認することを強調する。",
   "p2": "後半は発表と解釈を分ける。DeepSeek は 12 月版がカーネル作成・フレームワーク設計などの自己学習能力を伸ばし、内部ベンチマークを 2 つ作ったとしているが、外部から検証できないため方向として読むべきと述べる。",
   "ul": ["スコア表は脚注から — ハーネス、星印、ベンチ版。",
        "スコアと一緒に所要時間も測り、読み取り系と書き込み系ツールを分ける。",
        "別名の裏のモデルは変わる — 定番の課題セットで再測定。",
        "無人操作の許容範囲は接続の全アプリ — 操作アプリの少ない専用環境で。"],
   "quote": ["あなたのパイプラインは、名前の裏のモデルが変わったことを見抜けるか？", "06:41 まとめ"]},
 "s7": {"h": "動画の解剖 — スライドと 12 チャプター",
   "p": "顔出しなし、暗いスライド・表・横棒グラフだけで 6 分 49 秒を保つ。左上に固定ヘッダー（「DeepSeek Flash / 이름은 그대로, 모델이 바뀌었다」）、スライドは 6 種：タイトルカード、キー値カード、大数字比較、横棒、脚注表、権限ダイアグラム。",
   "p2": "説明欄に 12 チャプターがあり、スライド切替とほぼ一致する。強みは主張と出典の分離、ベンチ脚注の読み込み、不都合な事実の開示。弱みは静止画面、高い情報密度、自動字幕の固有名詞誤認識（「GPT-4 の 61.5」、説明欄は GPT 6.2 Sol）、長い情報列挙型タイトル、説明欄に購読誘導がないこと。",
   "chap": [["00:00", "DeepSeek Flash：名前はそのまま、モデルが変わった"], ["00:25", "何が出たか"], ["00:53", "発表スコア：10 月版 → 12 月版"], ["01:22", "他モデルと並べる"], ["01:56", "表の読み方：星印一つで試験紙が変わる"], ["02:43", "並列ツール呼び出し：スコアより所要時間"], ["03:19", "同じ名前、違うモデル"], ["03:59", "コンピュータ操作"], ["04:37", "権限設計：承認アプリのみ、無人なら？"], ["05:14", "自己学習を助けるモデル？"], ["05:41", "私たちの解釈 4 つ"], ["06:23", "まとめ"]],
   "figs": [["thumb.jpg", "", "サムネイル — タイトルと同じ情報列挙カード"],
            ["grid_0.jpg", "00:00–01:30", "タイトルカード、用語ボックス、提供内容カード、39.2 → 61.1"],
            ["grid_1.jpg", "01:30–03:00", "競合棒グラフ、脚注付き OSWorld 表、表の読み方、並列呼び出し"],
            ["grid_2.jpg", "03:00–04:30", "別名の価格表、PC 操作の仕組み、スタック別対応"],
            ["grid_3.jpg", "04:30–06:00", "無人実行の同意警告、権限フロー、自己学習の方向"],
            ["grid_4.jpg", "06:00–06:49", "解釈 4 カード、スコア要約、問いかけの結び、フェードアウト"]],
   "note": "フレームは YouTube ストーリーボードのタイル（約 4.5 秒間隔、320×180）を時系列に並べたもの。高画質形式は PO トークン制限で未確認、字幕の「Claude 68.2」は説明欄に対応するモデル名がない。"},
 "script": {"h": "全文スクリプト", "p": "YouTube 自動字幕を整えた原韓国語テキスト。固有名詞の誤認識があるため本文と照合して読んでほしい。", "open": "スクリプトを開く"},
 "srcnote": "元動画とスクリプトは AI-Native Software Engineer のもの。数値と画面を引用したノートで、元 mp4 は配布しない。権利者の申し出があれば取り下げる。",
 "footer": ["元動画：AI-Native Software Engineer", "数値はナレーション・画面・発表文の引用。"],
},
}

SECTIONS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7"]


def esc(s):
    return html.escape(str(s), quote=True)


def table(rows, head=None, cls=""):
    out = [f'<div class="tablewrap"><table{(" class=" + chr(34) + cls + chr(34)) if cls else ""}>']
    if head:
        out.append('<thead><tr>' + "".join(f'<th>{esc(h)}</th>' for h in head) + '</tr></thead>')
    out.append('<tbody>')
    for r in rows:
        out.append('<tr>' + "".join(f'<td>{esc(c)}</td>' for c in r) + '</tr>')
    out.append('</tbody></table></div>')
    return "".join(out)


def page(lang, t):
    pre = "" if lang == "ko" else "../"
    w = []
    w.append('<!doctype html>')
    w.append(f'<html lang="{lang}" data-theme-default="dark">')
    w.append('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">')
    w.append(f'<title>{esc(t["title"])}</title>')
    w.append(f'<meta name="description" content="{esc(t["desc"])}">')
    w.append('<meta name="theme-color" content="#f6f5fa" media="(prefers-color-scheme: light)">')
    w.append('<meta name="theme-color" content="#0c0b14" media="(prefers-color-scheme: dark)">')
    w.append('<script>(function(){try{var s=localStorage.getItem("theme");if(s==="light"||s==="dark")document.documentElement.dataset.theme=s;}catch(e){}})();</script>')
    w.append(f'<link rel="stylesheet" href="{pre}styles.css">')
    for lg in ("ko", "en", "zh", "ja"):
        href = BASE + ("" if lg == "ko" else lg + "/")
        w.append(f'<link rel="alternate" hreflang="{lg}" href="{href}">')
    w.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}">')
    w.append('</head><body>')

    langs = [("ko", "", "KO"), ("en", "en/", "EN"), ("zh", "zh/", "中文"), ("ja", "ja/", "日本語")]
    links = "".join(f'<a{" class=\"on\"" if lg == lang else ""} href="{pre}{href}">{lbl}</a>' for lg, href, lbl in langs)
    theme_btn = ('<button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode">'
                 '<span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>')
    w.append(f'<div class="topbar"><div class="wrap"><span>{esc(t["kicker"])} / {DATE}</span>'
             f'<span class="right">{theme_btn}<span class="langs">{links}</span></span></div></div>')

    w.append('<header class="wrap"><div class="hero"><div>')
    w.append(f'<p class="kicker">{esc(t["kicker"])}</p>')
    w.append(f'<h1>{esc(t["h1a"])}<br>{esc(t["h1b"])}<br><em>{esc(t["h1e"])}</em></h1>')
    w.append(f'<p class="lede">{esc(t["lede"])}</p>')
    w.append('</div><dl class="hero-meta">')
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>{esc(CHANNEL)}<br>「{esc(t["title"])}」</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026.12.14 · 6:49</dd>')
    w.append(f'<dt>{esc(t["meta"]["sub"])}</dt><dd>{esc(t["subjects"])}</dd>')
    w.append('</dl></div></header>')

    w.append('<div class="wrap"><div class="shell"><aside class="toc">')
    w.append(f'<div class="toc-title">{esc(t["toc_title"])}</div>')
    for hid, label in t["toc"]:
        w.append(f'<a href="#{hid}">{esc(label)}</a>')
    w.append('</aside><main>')

    for i, key in enumerate(SECTIONS, 1):
        s = t[key]
        w.append(f'<section id="{key}"><h2><span class="num">{i:02d}</span>{esc(s["h"])}</h2>')
        if "p" in s:
            w.append(f'<p>{esc(s["p"])}</p>')
        if key == "s1":
            w.append('<div class="kpis">')
            for v, k in s["k"]:
                w.append(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>')
            w.append('</div>')
            w.append(f'<p class="small">{esc(s["note"])}</p>')
        if "rows" in s:
            w.append(table(s["rows"], cls="plain"))
        if "tr" in s:
            w.append(table(s["tr"], s["th"]))
        if "p2" in s:
            w.append(f'<p>{esc(s["p2"])}</p>')
        if "p3" in s:
            w.append(f'<p>{esc(s["p3"])}</p>')
        if "charts" in s:
            for cid in s["charts"]:
                cap = s.get("chartcap", {}).get(cid, "")
                w.append(f'<figure><img src="{pre}assets/svg/{lang}/{cid}.svg" alt="{esc(cap)}" width="1600" height="900">'
                         f'<figcaption><b>{esc(cid)}</b> {esc(cap)}</figcaption></figure>')
        if "ul" in s:
            w.append('<ul>' + "".join(f'<li>{esc(x)}</li>' for x in s["ul"]) + '</ul>')
        if "quote" in s:
            q, src = s["quote"]
            w.append(f'<div class="big-quote">{esc(q)}<footer>{esc(src)}</footer></div>')
        if "chap" in s:
            w.append(table(s["chap"], cls="plain"))
        if "figs" in s:
            for fn, ts, cap in s["figs"]:
                label = (f'<b>{esc(ts)}</b> ' if ts else '') + esc(cap)
                w.append(f'<figure><img src="{pre}assets/frames/{fn}" alt="{esc(cap)}">'
                         f'<figcaption>{label}</figcaption></figure>')
        if "note" in s and key != "s1":
            w.append(f'<p class="small">{esc(s["note"])}</p>')
        w.append('</section>')

    s = t["script"]
    w.append(f'<section id="script"><h2><span class="num">08</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p>'
             f'<details class="script"><summary>{esc(s["open"])}</summary><div id="scriptBody"></div></details>'
             f'<p class="small">{esc(t["srcnote"])}</p>'
             f'<p class="small"><a href="https://youtu.be/{VIDEO}" target="_blank" rel="noopener">youtu.be/{VIDEO}</a></p></section>')

    w.append('</main></div></div>')
    w.append('<footer><div class="wrap">')
    w.append(f'<div>{esc(t["footer"][0])}<br>영상 해부 · 정리 dogebi</div><div>{esc(t["footer"][1])}<br>{DATE}</div>')
    w.append('</div></footer>')
    w.append(f'<script>window.LANG="{lang}";</script>')
    w.append(f'<script src="{pre}transcript.js"></script>')
    w.append(f'<script src="{pre}theme.js" defer></script>')
    w.append('<script>')
    w.append('document.documentElement.style.scrollBehavior="auto";')
    w.append('const links=[...document.querySelectorAll("aside.toc a")];')
    w.append('const secs=links.map(a=>document.querySelector(a.getAttribute("href"))).filter(Boolean);')
    w.append("const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle(\"on\",a.getAttribute(\"href\")===\"#\"+e.target.id));}),{rootMargin:\"-15% 0px -70% 0px\"});")
    w.append('secs.forEach(s=>obs.observe(s));')
    w.append('const sb=document.getElementById("scriptBody");')
    w.append('if(sb&&window.TRANSCRIPT)sb.innerHTML=window.TRANSCRIPT.map(p=>"<p>"+p+"</p>").join("");')
    w.append('</script></body></html>')
    return "\n".join(w) + "\n"


def main():
    for lang, t in T.items():
        d = ROOT if lang == "ko" else ROOT / lang
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(lang, t), encoding="utf-8")
        print("wrote", d / "index.html")


if __name__ == "__main__":
    main()
