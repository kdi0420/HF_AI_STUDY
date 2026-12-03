# Unit 3 — Use Case for Agentic RAG

- 링크: [Unit 3 소개](https://huggingface.co/learn/agents-course/unit3/agentic-rag/introduction)
- 목표일: 11/29 ("1주 1유닛" 계산값, 친구와 확정 전) — 실제 시작 2026-12-03
- 이 유닛의 결과물: Alfred가 **갈라(gala, 성대한 파티) 진행자**가 되도록, 손님 정보 RAG 도구 + 웹 검색·날씨·Hub 통계 도구를 **한 에이전트에 모아** 질문에 답하게 만들기
- 특징: 새 개념보다 **지금까지 배운 것(도구·RAG·프레임워크)을 한 프로젝트로 조립**하는 유닛. 코드는 프레임워크 3개(smolagents · LlamaIndex · LangGraph) 탭으로 다 제공 → 하나만 골라 따라가면 됨
- 실습: **smolagents로 한다** (2026-12-03 사용자 결정). 원문은 HF Space 프로젝트 구조(`tools.py` · `retriever.py` · `app.py`)로 만들고 HF 서버 모델을 씀 → 데스크탑 Ollama로 바꿔서

## 진도

목차는 코스 GitHub `_toctree.yml`과 각 페이지 원문으로 확인 (2026-12-03). **퀴즈 없음.**

| # | 섹션 | 끝나면 설명할 수 있어야 하는 것 | 완료 |
|---|---|---|---|
| 1 | [Introduction to Use Case for Agentic RAG](https://huggingface.co/learn/agents-course/unit3/agentic-rag/introduction) | 갈라 요구사항(르네상스 교양 · 정치·종교 피하기 · 손님 배경 알기 · 불꽃놀이용 날씨)과 그게 어떤 도구로 이어지나 | [x] (2026-12-03 읽음) |
| 2 | [Agentic Retrieval Augmented Generation (RAG)](https://huggingface.co/learn/agents-course/unit3/agentic-rag/agentic-rag) | RAG vs Agentic RAG (원문: 이미 배웠으면 건너뛰어도 됨) | [x] (2026-12-03 읽음) |
| 3 | [Creating a RAG Tool for Guest Stories](https://huggingface.co/learn/agents-course/unit3/agentic-rag/invitees) | 손님 데이터셋 → `Document` → `BM25Retriever` → 도구로 감싸기 | [x] (2026-12-03 읽음, 실습 노트북 데스크탑 대기) |
| 4 | [Building and Integrating Tools for Your Agent](https://huggingface.co/learn/agents-course/unit3/agentic-rag/tools) | 웹 검색 · 날씨(가짜 데이터) · Hub 통계 도구 | [x] (2026-12-03 읽음, 실습 노트북 데스크탑 대기) |
| 5 | [Creating Your Gala Agent](https://huggingface.co/learn/agents-course/unit3/agentic-rag/agent) | 도구 4개를 한 에이전트로 조립, 여러 도구를 섞어 쓰는 질문, 대화 기억 | [x] (2026-12-03 읽음, 실습 노트북 데스크탑 대기) |
| 6 | [Conclusion](https://huggingface.co/learn/agents-course/unit3/agentic-rag/conclusion) | 유닛 3 한 페이지 요약 | [x] (2026-12-03, 원문은 AI가 코스 GitHub에서 확인) → **Unit 3 끝** |

## 시작 전 복습 (2026-12-03, Unit 1~2에서 Unit 3에 쓰이는 것만)

| 개념 | 한 줄 | Unit 3에서 어디에 |
|---|---|---|
| 에이전트 = LLM + 도구 + 루프 | Thought → Action → Observation 반복 (Unit 1) | Alfred 전체 |
| 도구(tool) | 이름 + 설명 + 입력 + 함수. 설명을 보고 LLM이 언제 쓸지 고름 (`@tool` / `Tool` 클래스) | 손님 검색 · 웹 검색 · 날씨 · Hub 통계 |
| RAG | 찾기 → 프롬프트에 붙이기 → 답 쓰기 ("오픈북 시험") | 손님 정보(모델이 모르는 내 데이터) |
| BM25 | 단어가 겹치는 정도로 찾는 키워드 검색 (임베딩 없음). 2.1 Retrieval에서 써 봄 | 손님 검색기 |
| Agentic RAG | 검색을 **도구 하나**로 두고, 언제·무엇을 검색할지는 에이전트가 정함. 없으면 다른 도구(웹)로 | 질문에 따라 손님 DB / 웹 / 날씨를 골라 씀 |
| 프레임워크 3개 | smolagents(자유) · LlamaIndex(내 데이터) · LangGraph(통제) | 원문 코드가 3탭 → 하나 골라 따라가기 |
| 기억(memory) | 모델은 기억이 없어 대화를 다시 보냄. smolagents는 `reset=False`로 이어 감 | 5번 Conversation Memory |

## 섹션별 노트

<!-- 각 섹션: "내 말로 정리" 3~5줄 + 예시. 모르는 건 ../../questions.md, 용어는 ../../glossary.md -->

### 1. Introduction to Use Case for Agentic RAG — 2026-12-03 읽음

- 이번 유닛 목표: 갈라(gala, 격식 있는 큰 파티)를 여는 Alfred가 **손님에 대한 질문에 답하는 도구**를 Agentic RAG로 만들기. 원문은 "실제(real-world) 활용 사례"라며 **내 일에도 적용해 보라**고 권함
- 프레임워크는 아무거나 골라도 됨(코드가 3탭) → 나는 **smolagents**
- 상황: 세기의 호화 파티(음식·댄서·DJ·음료·불꽃놀이). Alfred가 **혼자 전부 관리**하고, **파티 도중** 어떤 질문에도 답하고 돌발 상황도 처리해야 함 → 메뉴·손님·일정·날씨 등 정보 + 도구가 필요
- 갈라 필수 요구사항(hard requirements) → 뒤 섹션에서 만들 도구

| 요구사항 | 뜻 | 이어지는 도구 (섹션) |
|---|---|---|
| 르네상스 교양인: 스포츠·문화·과학 | 손님을 감탄시킬 만큼 아는 게 많아야 함 | 웹 검색 (4번) |
| 정치·종교는 피하기 | 믿음·이념 갈등 없는 즐거운 파티 | 도구가 아니라 **지켜야 할 규칙** |
| 손님 배경 알기 + 손님 얘기 나누기 | 좋은 주인은 손님의 관심사·하는 일을 알고 서로 소개함 | 손님 정보 RAG 도구 (3번) |
| 날씨 알기 | 실시간으로 확인해 불꽃놀이 타이밍 맞추기 | 날씨 도구 (4번) |

- 원문의 "**RAG training**"은 모델을 다시 학습(가중치 변경)시킨다는 뜻이 **아님** → 검색 도구를 쥐여 줘서 필요할 때 찾아보게 한다는 비유적 표현
- 원문 밖·관찰 (2026-12-03, 원문 3~5번 코드를 미리 확인): ① "정치·종교 피하기"를 지키게 하는 system prompt·코드는 원문에 **없음** ② 메뉴·일정 도구도 안 만듦 (만드는 건 손님 · 웹 검색 · 날씨 · Hub 통계 4개). Hub 통계 도구는 요구사항 표에 없지만 "AI 업계 손님과 대화하기"용으로 4번에서 추가됨
- 내 말로:

### 2. Agentic RAG — 2026-12-03 읽음 (복습 섹션)

- LLM의 지식 한계 두 가지: ① **관련 없음**(내 파티 손님처럼 학습 데이터에 없는 것) ② **최신 아님**(학습 시점에 멈춤)
- **RAG** = 내 데이터에서 관련 정보를 **찾아서(retrieve) LLM에게 넘겨 주는** 것 → 두 한계를 해결
- Alfred가 할 일 3개: ① 갈라 계획 돕기 ② 최신 뉴스·날씨 찾기 ③ 손님 정보를 **정리(structure)하고 검색** (정리 = 3번에서 데이터셋을 `Document`로 바꾸는 것)
- **Agentic RAG** = 검색을 에이전트의 **도구 중 하나**로 둠. 문서 위에서 **자동으로** 답하는 대신, Alfred가 **다른 도구나 흐름을 골라** 답할 수 있음

| | 그냥 RAG | Agentic RAG |
|---|---|---|
| 검색 | 질문이 오면 **항상 한 번** (정해진 순서) | 필요할 때만, 몇 번이든, 검색어도 에이전트가 정함 |
| 찾을 곳 | 내 문서 하나 | 손님 DB · 웹 · 날씨 · Hub 중 **골라서** |
| 못 찾으면 | 그 결과로 그냥 답함 | 검색어를 바꾸거나 다른 도구로 |
| 갈라 예시 "Tesla 박사와 무선 에너지 얘기하려면?" | 손님 DB만 찾고 끝 | 손님 DB(박사 정보) → 웹 검색(최신 연구) → 합쳐서 답 |

- 앞으로의 순서: 3번 손님 RAG 도구 → 4번 웹 검색·날씨·Hub 통계 도구 → 5번 전부 합쳐서 Agentic RAG 에이전트
- 원문 그림 2장은 2.2 LlamaIndex에서 쓴 것과 같음. 2.1 Retrieval Agents에서 이미 해 본 개념(검색을 도구로, BM25 · 웹 검색)
- 주의: 원문 끝 "agentic RAG **workflow**"는 그냥 "작업 흐름"이라는 일반적인 말. 2.2·2.3에서 배운 "workflow(사람이 순서를 정함) vs agent(LLM이 정함)"의 workflow가 **아님** → 오히려 순서는 에이전트가 정함
- 내 말로:

### 3. Creating a RAG Tool for Guest Stories — 2026-12-03 읽음

- 왜 RAG인가 (그냥 LLM이 못 하는 이유 3개): ① 손님 명단은 **내 파티 전용** → 학습 데이터에 없음 ② 손님 정보는 **자주 바뀜** ③ 이메일 같은 **정확한 세부 정보**가 필요 (지어내면 안 됨)
- 프로젝트 구조 (HF Space처럼 파일을 나눔 = 모듈식): `retriever.py`(검색 도구, 이번 섹션) · `tools.py`(다른 도구, 4번) · `app.py`(조립, 5번). 완성본: [코스 Space](https://huggingface.co/spaces/agents-course/Unit_3_Agentic_RAG)
- 데이터셋 [`agents-course/unit3-invitees`](https://huggingface.co/datasets/agents-course/unit3-invitees): 칸 4개(name · relation · description · email), **손님 3명뿐** (Ada Lovelace · Dr. Nikola Tesla · Marie Curie, 2026-12-03 Hub에서 확인). 원문 TIP: 실제라면 식단·선물 취향·피할 대화 주제 등을 더 넣을 수 있음
- 만드는 3단계 (smolagents 탭)

| 단계 | 코드 | 하는 일 |
|---|---|---|
| ① 데이터 준비 | `datasets.load_dataset(...)` → `Document(page_content=..., metadata={"name": ...})` | 손님 한 명 = 카드 한 장 (`Name:`/`Relation:`/`Description:`/`Email:` 4줄) |
| ② 검색 도구 | `class GuestInfoRetrieverTool(Tool)` + `BM25Retriever.from_documents(docs)` | `name`·`description` = 언제 쓸지, `inputs` = `query` 하나, `forward` = 검색해서 상위 3장을 글로 |
| ③ Alfred에게 | `CodeAgent(tools=[guest_info_tool], model=model)` → `alfred.run("Tell me about ... 'Lady Ada Lovelace'.")` | 예상 답: 수학자, 최초의 프로그래머, `ada.lovelace@example.com` |

- 프레임워크 3탭 차이 (설계는 같고 포장만 다름): smolagents = `Tool` 클래스 / LlamaIndex = 함수 + `FunctionTool.from_defaults` (docstring이 설명) / LangGraph = LangChain `Tool(name, func, description)` + 2.3에서 본 `assistant` ↔ `tools` 그래프 그대로
- Example Interaction: "대사와 얘기하는 저 신사분 누구지?" → Alfred가 DB를 찾아 "Tesla 박사, 대학 친구, 비둘기 얘기 좋아함". **코드 없이 그림으로만** 보여 준 대화
- Taking It Further (더 해 볼 것): ① 임베딩 검색기(sentence-transformers) ② 대화 기억 ③ 웹 검색과 합치기 ④ 여러 인덱스(검증된 출처 여러 곳) → ②③은 4·5번 섹션에서 실제로 함. TIP: 손님 관심사로 **대화 시작 문장**도 돌려주게 도구를 고쳐 보기, 끝나면 `retriever.py`에 넣기
- 원문 밖·확인 (2026-12-03 클라우드에서 원문 코드 실행): **손님 3명 < `BM25Retriever` 기본 `k=4`** → 무슨 말로 검색해도 3명 전부 돌아옴(순서만 바뀜). "No matching guest information found."는 절대 안 나옴. 2.1 Retrieval 함정 ①②(k가 문서 수보다 큼 · 대소문자·문장부호)가 그대로 있음. 데이터가 작아서 실제로는 잘 돌아감
- 실습 노트북: `code/guest_rag_tool_ollama.ipynb` + `code/retriever.py` + `code/requirements.txt` (2026-12-03 만듦, **새 venv**, 클라우드에서 가짜 모델·가짜 데이터로 모든 칸 실행 확인. 진짜 데이터셋 다운로드는 클라우드 네트워크가 막혀 데스크탑에서 확인). **코스만 따라가려면 0 → 5단계**, 6(Example Interaction 실제로 묻기)·7(BM25 함정)은 선택
- 내 말로:

### 4. Building and Integrating Tools — 2026-12-03 읽음

- 이번 섹션: Alfred에게 **웹**(최신 뉴스·세상 소식) + **날씨** + **HF Hub 모델 다운로드 통계** → 요즘 화제로 대화할 수 있게. 1번 요구사항과 연결: ① 르네상스 교양 → 웹 검색, ④ 불꽃놀이 → 날씨, (새로) AI 업계 손님 → Hub 통계

| 도구 | smolagents 코드 | 하는 일 | 주의 |
|---|---|---|---|
| 웹 검색 | `DuckDuckGoSearchTool()` (smolagents에 **이미 있는** 도구, 코드 속 이름 `web_search`) | DuckDuckGo 검색 결과 목록 | 원문 Expected output "The current President of France in Emmanuel Macron." 한 줄은 줄여 쓴 것 → 실제 도구는 **결과 목록**을 주고, 한 문장 답은 모델이 씀 |
| 날씨 | `class WeatherInfoTool(Tool)` | 3가지(비 15°C · 맑음 25°C · 바람 20°C) 중 **무작위** | **가짜(dummy)** API. 도시와 상관없고 부를 때마다 바뀜 → 5번 예시 답이 "will vary due to randomness". 진짜는 Unit 1처럼 OpenWeatherMap(키 필요) |
| Hub 통계 | `class HubStatsTool(Tool)` + `list_models(author=..., sort="downloads", limit=1)` | 그 author의 다운로드 1등 모델 | `try/except`로 에러를 **글로** 돌려줌 → 에이전트에게 관찰 |

- 조립: `CodeAgent(tools=[search_tool, weather_info_tool, hub_stats_tool], model=model)` → "What is Facebook and what's their most popular model?" → 원문 예상: Facebook 설명 + `facebook/esmfold_v1`. 질문 두 부분을 서로 다른 도구(웹 검색/모델 지식 + Hub 통계)로 풀고, 날씨는 안 씀 = **설명을 보고 골라 씀**
- 3탭 차이 (3번과 같음): smolagents `Tool` 클래스 / LlamaIndex 함수 + `FunctionTool` (웹 검색은 `DuckDuckGoSearchToolSpec`) / LangGraph LangChain `Tool` + 같은 `assistant` ↔ `tools` 그래프
- TIP: 특정 주제의 **최신 뉴스 도구**를 만들어 보기, 끝나면 도구들을 `tools.py`에 넣기
- 원문 밖·확인 (2026-12-03 클라우드에서 원문 코드 실행)
  - ⚠️ **원문 Hub 도구가 최신 `huggingface_hub`(2.5.0)에서 안 됨**: `list_models()`에 `direction` 인자가 없어짐 → `Error fetching models for facebook: ... unexpected keyword argument 'direction'`. `try/except` 때문에 빨간 오류 없이 **에러 글이 관찰로** 들어감 (모델은 고칠 수 없음). 고침: `direction=-1`만 빼기 (`sort="downloads"`가 이미 많은 순)
  - Hub 이름은 **대소문자 구분**: `facebook` ✅ / `Facebook` → "No models found", `Qwen` ✅ / `qwen` ✗ → 모델이 질문의 "Facebook"을 그대로 넣으면 못 찾음
  - facebook 1등 모델은 지금 `facebook/contriever` (원문 `esmfold_v1`과 다름, 다운로드 수는 계속 바뀜)
- 실습: `code/gala_tools_ollama.ipynb` + `code/tools.py`(4-B 고친 Hub 도구 + 선택 `LatestNewsTool`) (2026-12-03 만듦, 3번과 같은 venv·새 패키지 없음, 클라우드에서 가짜 모델로 모든 칸 실행 확인. 웹·뉴스 검색은 클라우드 네트워크가 막혀 가짜로 대신함). **코스만 따라가려면 0 → 6단계**, 7(뉴스 도구)은 선택
- 내 말로:

### 5. Creating Your Gala Agent — 2026-12-03 읽음

- 이번 섹션: 3·4번 도구(손님 · 웹 검색 · 날씨 · Hub 통계)를 **다시 짜지 않고** `tools.py` · `retriever.py`에서 **`import`** 해서 에이전트 하나로 조립 → 모듈식 구조의 쓸모
- 조립 코드 (smolagents 탭)

```python
from tools import DuckDuckGoSearchTool, WeatherInfoTool, HubStatsTool
from retriever import load_guest_dataset
alfred = CodeAgent(
    tools=[guest_info_tool, weather_info_tool, hub_stats_tool, search_tool], model=model,
    add_base_tools=True,   # 기본 도구 추가 (Unit 2에서 배움)
    planning_interval=3)   # 3 Step마다 계획 (Unit 2 Multi-Agent에서 배움)
```

- End-to-End 예시 4개 (질문 → 써야 할 도구)

| # | 질문 | 써야 할 도구 | 원문 예상 답 / 볼 점 |
|---|---|---|---|
| 1 | Lady Ada Lovelace에 대해 | 손님 | 수학자 · 최초의 프로그래머 · **이메일** (LangGraph 탭 답은 생몰년만 있고 이메일 없음 → 손님 도구 대신 모델 상식을 쓴 것으로 보임) |
| 2 | 파리 오늘 밤 날씨, 불꽃놀이 괜찮아? | 날씨 | 가짜 날씨라 실행마다 다름 (탭마다 맑음/비로 답이 다름) |
| 3 | 손님 중 Qwen 사람, 인기 모델은? | Hub 통계 | 원문 `Qwen2.5-VL-7B-Instruct` → 지금은 다름 (다운로드 수는 계속 바뀜) |
| 4 | Tesla 박사와 최신 무선 에너지 얘기 준비 | **손님 + 웹 검색** | 손님 정보(비둘기·대학 친구·특허) + 최신 발전 + **대화 시작 문장** → 이 유닛의 핵심 = Agentic RAG |

- 대화 기억 (Advanced Features): `alfred_with_memory.run("Tell me about Lady Ada Lovelace.")` → `run("What projects is she currently working on?", reset=False)` → **she**가 누군지 앞 대화로 앎. LlamaIndex = `Context(alfred)`를 `ctx=`로, LangGraph = 앞 `response["messages"]`에 새 질문을 붙여 다시 `invoke`
- 원문 질문 "세 프레임워크 모두 기억을 에이전트에 **붙박이로** 안 넣은 이유는?" (원문 답 없음, AI 정리): ① 기억 = 지난 대화를 매번 다시 보냄 → 길이·비용 ② 앱으로 배포하면 **여러 사용자가 같은 에이전트**를 씀 → 대화가 섞이면 안 됨 ③ 매번 깨끗하게 시작하는 게 예측·재현·테스트가 쉬움 ④ 기억을 어디에 얼마나 둘지 개발자가 고르게
  - 원문 LlamaIndex 설명 "within a run(한 실행 안에서)"은 헷갈리는 표현 → 실제로는 `Context`가 **여러 실행 사이**의 기억을 이어 줌 (2.2에서 본 것)
- 이 페이지 끝 Conclusion: Alfred가 할 수 있는 것 5가지 = 손님 정보 · 날씨 · AI 빌더와 모델 · 웹 최신 정보 · 대화 기억
- 원문 밖·확인 (2026-12-03 클라우드, smolagents 1.26)
  - `add_base_tools=True` → CodeAgent에 `web_search` · `visit_webpage`가 추가됨 (파이썬 실행 도구는 ToolCallingAgent에만). 내 `search_tool`과 이름(`web_search`)이 같아서 **기본 도구가 덮어씀** (같은 클래스라 차이 없음) → 최종 도구 6개: 손님 · 날씨 · Hub · `web_search` · `visit_webpage` · `final_answer`
  - 계획이 먼저 나오는 이유: 원래가 아니라 `planning_interval=3` 때문 (기본은 계획 없음). Step 1·4·7 앞에 도구를 안 부르는 계획 Step → `Initial plan` / 관찰을 보고 고친 `Updated plan`. 자세한 답은 `questions.md` (2026-12-03 사용자 질문)
  - `visit_webpage`는 `markdownify` 패키지가 필요 → `requirements.txt`에 추가
  - 기억 예시의 두 번째 질문은 **함정**: 손님 카드에 "요즘 프로젝트"는 없고, 역사 속 Ada Lovelace는 1852년 사망 → 솔직히 모른다고 하나, 지어내나가 볼거리 (원문은 예상 답을 안 보여 줌)
- 실습: `code/gala_agent_ollama.ipynb` + `code/app.py`(원문 Space `app.py`의 Ollama판, 선택: Gradio 채팅 화면) (2026-12-03 만듦, 같은 venv + **새 패키지 `markdownify`**, `num_ctx=16384`, 클라우드에서 가짜 모델로 모든 칸 + `import app` 확인). **코스만 따라가려면 0 → 7단계**, 8(기억 없이 비교)은 선택
- 내 말로:

### 6. Conclusion — 2026-12-03

- 원문 핵심: RAG + 에이전트 능력을 합치면 어시스턴트가 강력해지는 조건 4가지 = ① **구조화된 지식**(손님 정보) ② **실시간 정보**(웹 검색) ③ **분야 전용 도구**(날씨, Hub 통계) ④ **지난 대화 기억** → Alfred는 손님 질문·최신 정보·불꽃놀이 타이밍까지 처리
- 원문이 권하는 다음 단계: 내 용도에 맞는 전용 도구 / 임베딩 기반 RAG / 협업하는 멀티 에이전트 / 남이 쓸 수 있는 서비스로 배포
- 내 말로 (2026-12-03): 결국 지금까지 배운 내용을 바탕으로 AI 에이전트를 **실제로 만들어 보는** 역할. 이미 에이전트를 직접 쓰고 있어서 크게 감흥은 없었음

## 유닛 3 한 페이지 요약

<!-- 유닛 끝나고 "Agentic RAG로 뭘 만들었나"를 친구에게 3분 안에 설명한다고 생각하고 쓴다 -->

> 2026-12-03 작성. 사용자 말로 정리한 것 + AI가 표로 다듬음

**내 말로**: Unit 3은 새 개념보다 **지금까지 배운 것(Unit 1 루프 · Unit 2 도구·RAG·프레임워크)으로 에이전트를 실제로 하나 만들어 보는** 유닛. 이미 에이전트를 직접 쓰고 있어서 감흥은 크지 않았음

**한 줄**: 에이전트의 실력은 LLM이 아니라 **무엇을 연결해 주느냐**(내 데이터 · 최신 정보 · 전용 도구 · 기억)로 정해지고, 검색(RAG)도 그중 **도구 하나**로 두면 에이전트가 상황에 맞게 골라 쓴다

| 모델이 모르는 것 | 붙인 것 | 섹션 |
|---|---|---|
| 내 데이터 (파티 손님) | 손님 RAG 도구 (`Document` + BM25) | 3 |
| 최신 정보 (뉴스) | 웹 검색 | 4 |
| 바깥 시스템의 값 (날씨, Hub 통계) | 전용 도구 (API) | 4 |
| 앞 대화 | 기억 (`reset=False`) | 5 |

**핵심 생각 4개**
1. **Agentic RAG** = 검색이 TAO 루프 속 도구 하나. 예시 4(Tesla: 손님 수첩 + 웹 검색 + 대화 문장)가 그 모습 — 한 군데서 못 찾는 걸 여러 도구를 골라 합침
2. **데모 → 앱**: 파일을 나누고(`retriever.py` · `tools.py` · `app.py`) Space로 배포하는 구조. 그래서 기억도 붙박이가 아니라 선택 (여러 사용자가 같은 에이전트를 쓰니까)
3. **설계는 프레임워크와 무관**: 같은 Alfred를 3탭으로 다 만듦 → Unit 2 결론("함수 이름만 다르다")과 같음
4. **템플릿일 뿐, 실전은 그다음**: 손님 3명(검색이 사실상 "전부 보여 주기"), 가짜 날씨, 이미 깨진 Hub 코드(`direction`) → 진짜로 쓰려면 **데이터 양·검색 품질(임베딩)·도구 관리**가 본 일

**내가 앞으로 쓸 때** (AI 의견): 리서치 자동화 = 손님 데이터셋 자리에 **내 논문·메모**, 날씨 자리에 **학술 검색 API** → 구조는 Alfred 그대로
