# Unit 2 — Introduction to Agentic Frameworks

- 링크: [Unit 2 소개](https://huggingface.co/learn/agents-course/unit2/introduction)
- 목표일: 11/22 ("1주 1유닛" 계산값, 친구와 확정 전)
- 이 유닛의 결과물: 같은 종류의 에이전트를 **프레임워크 3개(smolagents · LlamaIndex · LangGraph)로** 만들어 보고, 언제 무엇을 쓸지 말할 수 있기
- 실습 환경: 집 데스크탑 Ollama(`qwen3.5:9b`) + 이 유닛의 `code/.venv` (새 venv)

## 진도

2.1 smolagents 목차는 원문 "Contents"와 대조함 (2026-11-19). **2.2 · 2.3의 세부 섹션은 기억 기반 → 원문 대조 필요**(그 섹션 시작할 때 확인). 퀴즈 위치: 사용자가 Retrieval Agents 뒤에 **Quiz 2**를 풂(2026-11-22, 정확한 위치·Quiz 1 위치는 미확인).

**2.2 · 2.3을 할 가치? (2026-11-22 사용자 질문 "결국 함수 이름만 다른 같은 것 아닌가?")** — 원문 확인: 인증서(완료 인증서 = Unit 1 + 과제 1개 + 최종 과제)에 2.2·2.3은 **필수 아님**, Unit 4 최종 과제도 프레임워크를 정하지 않음
- 2.2 LlamaIndex: 에이전트·도구 부분은 smolagents와 많이 겹침. 다른 점은 **내 데이터(문서) 붙이기**(Components·인덱스·LlamaHub)와 **Workflows**(이벤트 기반 순서 짜기). LlamaParse는 유료 → **AI 추천: 차이점 위주로 빠르게 훑기, 실습은 선택**
- 2.3 LangGraph: 이름만 다른 게 아니라 **설계 생각이 다름** — smolagents = 모델에게 맡기는 "자유(Freedom)", LangGraph = 흐름을 내가 그래프(노드·엣지·상태)로 정하는 "통제(Control)". 사람 확인 끼우기(human-in-the-loop), 상태 저장. 원문 목차: When to use · Building Blocks · 메일 분류 Alfred · 문서 분석 Alfred · Quiz → **AI 추천: 제대로 하기** (GPT·Gemini 교차 검증처럼 순서가 정해진 에이전트에 맞음)

| # | 섹션 | 끝나면 설명할 수 있어야 하는 것 | 완료 |
|---|---|---|---|
| 0 | [Introduction to Agentic Frameworks](https://huggingface.co/learn/agents-course/unit2/introduction) | 프레임워크가 필요한 때 / 필요 없는 때, 프레임워크가 챙겨 주는 6가지 | [x] (2026-11-19 읽음) |
| **2.1** | **smolagents** | | |
| 1 | [Introduction to smolagents](https://huggingface.co/learn/agents-course/unit2/smolagents/introduction) | 2.1에서 뭘 배우나 (Alfred 파티 준비 예시) | [x] (2026-11-19) |
| 2 | [Why Use smolagents](https://huggingface.co/learn/agents-course/unit2/smolagents/why_use_smolagents) | smolagents의 장점·한계, 다른 프레임워크와의 차이 | [x] (2026-11-19) |
| 3 | [CodeAgents](https://huggingface.co/learn/agents-course/unit2/smolagents/code_agents) | 코드로 행동하는 에이전트의 동작 과정 (Unit 1 실습과 연결) | [x] (2026-11-19 읽음, 11-22 복습·실습 완료) |
| 4 | [ToolCallingAgents](https://huggingface.co/learn/agents-course/unit2/smolagents/tool_calling_agents) | JSON 도구 호출 에이전트 vs CodeAgent | [x] (2026-11-22 읽음·내 말로 정리, 실습은 건너뜀) |
| 5 | [Tools](https://huggingface.co/learn/agents-course/unit2/smolagents/tools) | `@tool` vs `Tool` 클래스, Hub에서 도구 가져오기·공유 | [x] (2026-11-22 읽음·내 말로 정리, 실습 노트북은 데스크탑 대기) |
| 6 | [Retrieval Agents (Building Agentic RAG Systems)](https://huggingface.co/learn/agents-course/unit2/smolagents/retrieval_agents) | 검색(RAG)을 도구로 쓰는 에이전트 | [x] (2026-11-22 읽음, 실습 노트북은 데스크탑 대기, Quiz 2 전부 맞음) |
| 7 | [Multi-Agent Systems](https://huggingface.co/learn/agents-course/unit2/smolagents/multi_agent_systems) | 에이전트가 다른 에이전트를 부리는 구조 | [x] (2026-11-22 읽음·내 말로 정리, 실습 노트북은 데스크탑 대기) |
| 8 | [Vision and Browser agents](https://huggingface.co/learn/agents-course/unit2/smolagents/vision_agents) | 이미지를 보는 에이전트, 브라우저 조작 | [x] (2026-11-22 읽음·내 말로 정리, 실습 노트북은 데스크탑 대기) → **2.1 끝** |
| **2.2** | **LlamaIndex** (목차: 코스 GitHub `_toctree.yml`로 2026-11-26 확인) | | |
| 9 | [Introduction to LlamaIndex](https://huggingface.co/learn/agents-course/unit2/llama-index/introduction) | LlamaIndex의 구성 요소(components · tools · agents · workflows), smolagents와 다른 점 | [x] (2026-11-26 읽음) |
| 10 | ✅LlamaHub(2026-11-26) · [Introduction to LlamaHub](https://huggingface.co/learn/agents-course/unit2/llama-index/llama-hub) · ✅[Components](https://huggingface.co/learn/agents-course/unit2/llama-index/components)(2026-11-26) · ✅[Tools](https://huggingface.co/learn/agents-course/unit2/llama-index/tools)(2026-11-26) · ✅[Quick Quiz 1](https://huggingface.co/learn/agents-course/unit2/llama-index/quiz1)(2026-11-26) | 부품 설치(LlamaHub) → 내 문서로 검색 엔진 만들기 → 도구로 감싸기 | [x] (2026-11-26, 이론만, 노트 끝에 "2.2 중간 정리") |
| 10-2 | ✅[Agents](https://huggingface.co/learn/agents-course/unit2/llama-index/agents)(2026-11-29) · ✅[Workflows](https://huggingface.co/learn/agents-course/unit2/llama-index/workflows)(2026-11-29) · ✅[Quick Quiz 2](https://huggingface.co/learn/agents-course/unit2/llama-index/quiz2)(2026-11-29) · ✅[Conclusion](https://huggingface.co/learn/agents-course/unit2/llama-index/conclusion)(2026-12-01) | 에이전트 vs 워크플로우(사람이 짠 순서도) | [x] (Agents·Workflows·Quiz 2 2026-11-29, Conclusion 2026-12-01) → **2.2 끝** |
| **2.3** | **LangGraph** (목차: Introduction 페이지 "Module Overview"로 2026-12-01 확인) | | |
| 11 | ✅[Introduction to LangGraph](https://huggingface.co/learn/agents-course/unit2/langgraph/introduction) · ✅[What is LangGraph?](https://huggingface.co/learn/agents-course/unit2/langgraph/when_to_use_langgraph) | 언제 LangGraph를 쓰나 (통제 vs 자유), 노드·엣지·상태 | [x] (2026-12-01 읽음) |
| 12 | ✅[Building Blocks](https://huggingface.co/learn/agents-course/unit2/langgraph/building_blocks)(2026-12-01) · ✅[메일 분류 Alfred (First Graph)](https://huggingface.co/learn/agents-course/unit2/langgraph/first_graph)(2026-12-01 읽음, 실습 노트북 데스크탑 대기) · ✅[문서 분석 Alfred](https://huggingface.co/learn/agents-course/unit2/langgraph/document_analysis_agent)(2026-12-01 읽음) | 노드·엣지·상태(state)로 흐름을 그리기 | [x] (2026-12-01 읽음, 메일 분류 실습 노트북은 데스크탑 대기) |
| 13 | ✅[Quiz](https://huggingface.co/learn/agents-course/unit2/langgraph/quizz1)(2026-12-01) · ✅Conclusion(2026-12-01) | 틀린 문제 → `quiz.md`, 유닛 2 한 페이지 요약 | [x] (Quiz · Conclusion · 한 페이지 요약 2026-12-01) → **Unit 2 끝** |

## 섹션별 노트

<!-- 각 섹션: "내 말로 정리" 3~5줄 + 예시. 모르는 건 ../../questions.md, 용어는 ../../glossary.md -->

### 0. Introduction to Agentic Frameworks — 2026-11-19 읽음

- 로드맵: 2.1 **smolagents**(HF가 만든 가벼운 프레임워크) → 2.2 **LlamaIndex**(내 데이터를 붙인 에이전트를 실제 서비스까지) → 2.3 **LangGraph**(상태를 가진 흐름 설계)
- **프레임워크(agentic framework)** = 에이전트를 만들 때 매번 손으로 짜야 하는 부품(멈추기·파싱·루프·에러 처리 …)을 미리 만들어 둔 **조립 세트**. Unit 1에서 Dummy Agent(손으로 짬) → smolagents `CodeAgent`(몇 줄)로 이미 체험함
- **항상 필요하진 않다**: 정해진 순서대로만 가면 되는 일(**predefined workflow**, 예: "요약해 → 그걸 번역해" 같은 프롬프트 사슬)은 그냥 파이썬 코드로 충분 → 장점: **추상화(abstraction, 속을 감춰 주는 포장) 없이** 시스템 전체를 내가 이해·통제
- **필요해지는 때**: 흐름이 복잡해질 때 — LLM이 **함수(도구)를 부르거나**, **에이전트 여러 개**를 쓸 때 (Unit 1 Agency 스펙트럼의 ★★☆ 이상)
- 프레임워크가 챙겨 줘야 할 6가지 = **Unit 1 Dummy Agent에서 손으로 한 일 목록과 같음**

| 원문 기능 | 뜻 | Unit 1에서 직접 한 것 |
|---|---|---|
| LLM engine | 시스템을 돌리는 두뇌 모델 | Ollama `qwen3.5:9b`를 부르는 `chat()` 함수 |
| List of tools | 에이전트가 쓸 수 있는 도구 목록 | `get_weather`, `TOOLS` 사전 |
| Parser | LLM 글에서 도구 호출 부분을 꺼내는 것 | `stop=["Observation:"]`으로 멈추고 JSON 꺼내 `json.loads` |
| System prompt synced with parser | 프롬프트가 요구하는 형식 = 파서가 읽는 형식 | "```json 블록으로 Action" 규칙. 모델이 형식을 어기자 `substring not found` (7단계 실패) |
| Memory system | 지난 대화·행동·관찰 기억 | messages 리스트에 Thought/Action/Observation을 쌓아 매번 다시 보냄 (Input tokens 누적) |
| Error logging & retry | LLM 실수를 기록하고 다시 시도 | 손으로 만든 `FORMAT_HINT` 에러 관찰 / smolagents는 검색 에러를 관찰로 돌려줘 모델이 검색어 바꿔 재시도 |

- 내 말로 (2026-11-19): LLM은 결국 **다음 단어 맞추기를 엄청 잘하는 애**인데, 그것만으로는 실제로 쓰기 어려움 → 그걸 끼워 넣은 게 AI 에이전트. 이 단원은 LLM이 있다는 가정 하에, LLM을 **어떻게 일하게 만들지**(에이전트를 어떻게 만들지) 얘기하는 것. 6가지 = LLM 실행을 함수처럼 만들기 / 어떤 도구가 있는지 알려 주기 / LLM 글에서 도구 호출만 꺼내 실제로 부르기 / 특정 형식으로 말하라고 지시 / 이전 내용을 하나로 붙이기 / 에러 기록하고 다시 시도
  - 보충 ① **에이전트 ≠ 프레임워크**: 에이전트 = 완성된 시스템(집), 프레임워크 = 그걸 짓는 **조립 키트**(공구 + 규격 부품 + 조립 순서). "에이전트가 어떻게 움직이나"는 Unit 1, Unit 2는 "그걸 **매번 손으로 안 짜려고** 남이 만들어 둔 키트 3종 비교"
  - 보충 ② 파서는 **꺼내기만** 하고, 실제로 도구를 부르는 건 실행기(executor)·루프 쪽. 프레임워크는 둘 다 들어 있음
  - 보충 ③ "형식 지시(system prompt)"와 "꺼내기(parser)"는 **한 쌍** — 프롬프트가 시킨 모양을 파서가 읽음
  - 보충 ④ LLM은 우리가 만들진 않지만 **고르는 부품**(엔진 자리에 `qwen3.5` 대신 다른 모델을 끼워도 나머지는 그대로)
  - 보충 ⑤ 원문의 단서: 프레임워크가 **항상 필요하진 않음**. 순서가 정해진 단순한 일은 그냥 코드로
- 정의 (원문에는 한 문장 정의가 없음 → 일반적인 뜻, AI 정리): **LLM으로 에이전트를 만들고 돌릴 때 매번 필요한 공통 부품(모델 연결·도구 등록·파서·system prompt·메모리·에러 처리·TAO 루프)을 미리 구현해 둔 소프트웨어 틀(라이브러리)**
  - "framework" = 뼈대. 라이브러리는 내가 필요할 때 불러 쓰는 것, 프레임워크는 **틀이 내 코드를 불러 씀** — 나는 `@tool` 함수만 쓰고, smolagents 루프가 알맞은 때 그 함수를 부름

### 1. Introduction to smolagents — 2026-11-19 읽음

- smolagents = HF가 만든 **가벼운(lightweight)** 에이전트 프레임워크. "smol" = small을 귀엽게 쓴 인터넷 말투. 원문이 GitHub 저장소에 **star**(즐겨찾기·추천 표시)를 눌러 달라고 함 → 선택 사항
- 목표: smolagents로 에이전트 만드는 법 + **언제 smolagents가 맞고 언제 다른 걸 써야 하는지** 판단하기
- 이야기: Unit 1의 **Alfred**가 돌아옴. 웨인 가족이 집을 비운 사이 Wayne Manor에서 **파티를 준비** → 할 일마다 smolagents의 기능 하나씩
- 2.1 목차 7개 (Unit 1과 연결)

| # | 섹션 | 한 줄 | Unit 1과 연결 |
|---|---|---|---|
| 1 | Why Use smolagents | 장점·단점, 다른 프레임워크와 비교해 고르는 법 | 0번 "항상 필요한 건 아님"의 연장 |
| 2 | CodeAgents | smolagents의 **기본** 에이전트. 행동을 **파이썬 코드**로 씀 | 이미 써 봄 (`smolagents_first_agent.ipynb`, 도구 둘 한 번에 + `if` 비교) |
| 3 | ToolCallingAgents | 두 번째 종류. 행동을 **JSON 덩어리(blob)**로 쓰고, 시스템이 파싱해서 실행 | Dummy Agent의 JSON 방식을 프레임워크가 자동으로 |
| 4 | Tools | 도구 만드는 두 방법(`@tool` 데코레이터 / `Tool` 클래스), 기본 도구 상자, Hub에 공유·남의 도구 가져오기 | `@tool get_weather` 만들어 봄 |
| 5 | Retrieval Agents | **지식 창고(knowledge base)**를 검색해 답하는 에이전트. **벡터 저장소** + **RAG** + 실패 시 대비책(fallback) | 임베딩(용어집), 웹 검색 도구 |
| 6 | Multi-Agent Systems | 능력이 다른 에이전트 여러 개를 **지휘(orchestration)** (예: 웹 검색 담당 + 코드 실행 담당) | Agency 스펙트럼의 멀티 에이전트 ★★★ |
| 7 | Vision and Browser agents | **VLM**으로 이미지를 보는 에이전트 → 화면을 보며 웹을 돌아다니는 **브라우저 에이전트** | VLM(용어집) |

- 원문 Overview에 "code agents designed for software development tasks"라고 돼 있지만, CodeAgent는 **개발 일 전용이 아니라 행동을 코드로 쓰는 방식**(Unit 1에서 날씨 비교에도 씀). 코딩 일을 잘한다는 정도로 읽으면 됨
- RAG (Retrieval-Augmented Generation, 검색 증강 생성) = ① 질문과 관련된 자료를 **찾아서(retrieval)** ② 프롬프트에 **붙이고(augmented)** ③ 그걸 보고 **답을 씀(generation)**. 시험으로 치면 "오픈북". 모델이 원래 모르는 내 자료·최신 정보로도 답할 수 있음
  - 벡터 저장소(vector store) = 문서 조각들을 임베딩(의미 숫자 벡터)으로 바꿔 넣어 둔 창고 → 질문도 벡터로 바꿔 **뜻이 가까운 조각**을 꺼냄 (단어가 달라도 뜻이 비슷하면 찾음)
  - fallback = 플랜 B. 예: 지식 창고에 없으면 웹 검색으로
- 참고 자료 중 눈여겨볼 것: Anthropic의 [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — 원문은 "research paper"라고 했지만 논문이라기보다 **연구 블로그 글**. **workflow(순서를 코드가 정함) vs agent(순서를 LLM이 정함)** 구분과 "단순한 것부터 시작하라"는 조언 → 0번 섹션 "프레임워크가 항상 필요하진 않다"와 같은 얘기 · [smolagents 공식 문서](https://huggingface.co/docs/smolagents) · [좋은 에이전트 만들기 가이드](https://huggingface.co/docs/smolagents/tutorials/building_good_agents)
- 실습 메모: 코스 예제는 HF 서버 모델(`InferenceClientModel`)을 씀 → 크레딧이 없으니 Unit 1처럼 **데스크탑 Ollama**(`LiteLLMModel`)로 바꿔서 할 예정. 7번 Vision은 이미지를 받는 모델(VLM)이 필요 → `qwen3.5:9b`로 되는지 그때 확인(미확인)
- 내 말로:

### 2. Why Use smolagents — 2026-11-19 읽음

- smolagents = 단순하지만 강력한 에이전트 프레임워크. LLM에게 **agency**(검색·이미지 생성처럼 바깥 세계에 작용하는 능력)를 줌. 안에서 도는 건 Unit 1의 Thought → Action → Observation 그대로
- 장점 4가지

| 장점 | 뜻 | 내 경험·주의 |
|---|---|---|
| Simplicity | 코드·추상화를 최소로 → 이해·도입·확장이 쉬움 | 속이 얇아서 `agent.memory`, 로그로 안을 들여다보기 쉬움 |
| Flexible LLM Support | 어떤 LLM이든 연결 | HF 서버 대신 Ollama `qwen3.5:9b`로 바꿔 끼움 (`LiteLLMModel`) |
| Code-First | CodeAgent가 기본. 행동을 코드로 써서 **JSON 파싱이 필요 없음** → 도구 호출이 단순 | 주의: 글에서 코드 부분(`<code>`~`</code>`)은 여전히 **꺼냄**. 없어지는 건 "JSON → 함수 호출로 바꾸는" 번역 단계 |
| HF Hub Integration | Hub와 바로 연결, **Gradio Space를 도구로** 씀 | 남이 Space에 올린 앱(예: 이미지 생성)을 도구처럼 부를 수 있음 |

- 언제 쓰나: ① 가볍고 최소한의 해법이 필요할 때 ② 복잡한 설정 없이 **빨리 실험**할 때 ③ 앱 로직이 **단순(straightforward)**할 때. 반대로 흐름에 분기·상태가 많으면 LangGraph, 내 문서·데이터 연결이 중심이면 LlamaIndex 쪽이 맞을 수 있음(뒤에서 비교, 지금은 예고)
- Code vs JSON (원문 그림): 같은 일도 JSON은 도구 1번 = 행동 1번 → 바퀴가 많아지고 중간 값을 LLM이 기억해 옮겨야 함. 코드는 변수·반복문·`if`로 **한 행동에 여러 호출을 묶음**. Unit 1 실습에서 `get_weather` 둘을 한 코드에 부른 것이 그 예
- 에이전트 종류: smolagents 에이전트는 모두 **MultiStepAgent**(여러 단계 에이전트) = 부모 설계도(클래스). 한 단계(step) = 생각 1번 + 행동 1번(실행 포함), 이걸 끝날 때까지 반복 = TAO 루프
  - 자식 두 종류: **CodeAgent**(기본, 코드로 행동) · **ToolCallingAgent**(JSON으로 도구 호출)
  - 원문은 "One tool call"이라 썼지만 CodeAgent는 한 단계의 코드 안에서 도구를 **여러 번** 부를 수 있음(Unit 1: 1바퀴에 London·Paris). "행동 1번"으로 읽는 게 정확
  - 도구는 `@tool` 데코레이터(함수 위 한 줄) 또는 `Tool` 클래스로 정의
- 모델 연결: 조건(메시지 목록을 받아 답 메시지를 돌려주는 등, [기준](https://huggingface.co/docs/smolagents/main/en/reference/models))만 맞으면 어떤 모델이든. 미리 만든 연결 클래스 5개

| 클래스 | 모델이 도는 곳 | 메모 |
|---|---|---|
| `TransformersModel` | **내 PC**, `transformers` 라이브러리로 모델을 직접 불러옴 | 가중치 다운로드·GPU 메모리 필요 |
| `InferenceClientModel` | **HF 서버**(serverless) 또는 제휴 업체(inference providers) | 코스 기본값. 크레딧 필요 → Unit 1 Dummy Agent의 `InferenceClient`와 같은 길 |
| `LiteLLMModel` | LiteLLM(여러 회사 API를 같은 모양으로 맞춰 주는 **통역기**)이 가리키는 곳 | **우리가 쓰는 것**: `ollama_chat/qwen3.5:9b` → 데스크탑 Ollama |
| `OpenAIServerModel` | OpenAI 방식(API 모양)을 따르는 **아무 서버** | Ollama도 OpenAI 방식 주소(`localhost:11434/v1`)를 제공해서 이걸로도 연결 가능 |
| `AzureOpenAIServerModel` | Microsoft Azure 클라우드에 띄운 OpenAI 모델 | 회사용, 우리는 안 씀 |

  - 요점: **엔진만 바꿔 끼우고 나머지(도구·에이전트 코드)는 그대로** = 0번 섹션 보충 ④
- 참고: [smolagents 소개 블로그](https://huggingface.co/blog/smolagents) (코드 행동이 왜 좋은지)
- 내 말로:

### 3. Building Agents That Use Code (CodeAgents) — 2026-11-19 읽음, 2026-11-22 다시 훑음

- CodeAgent = smolagents의 **기본** 에이전트. 행동을 **파이썬 코드**로 씀. 라이브러리 핵심이 약 1,000줄 → 속을 들여다보기 쉬움
- 왜 코드인가 (근거 논문: [Executable Code Actions Elicit Better LLM Agents](https://huggingface.co/papers/2402.01030)): JSON은 시스템이 글을 **파싱해서** 어떤 도구를 부를지 알아내야 함. 코드는 그대로 실행

| 장점 | 뜻 | 예 |
|---|---|---|
| Composability (조합) | 행동을 이어 붙이고 재사용 | 도구 결과를 변수에 담아 다음 도구에 바로 넘김, `for`로 여러 번 |
| Object Management (객체 다루기) | 이미지·표 같은 복잡한 것도 변수로 들고 다님 | JSON은 글자만 → 이미지를 "전달"하기 어려움 |
| Generality (범용성) | 계산 가능한 일이면 뭐든 표현 | 도구가 없어도 `datetime`으로 시간 계산 |
| Natural for LLMs | 학습 데이터에 좋은 코드가 많음 | 모델이 JSON 규칙보다 파이썬을 더 잘 씀 |

- `CodeAgent.run()` 안에서 일어나는 일 (= Unit 1 Dummy Agent에서 손으로 짠 것)

| 원문 단계 | 뜻 | Unit 1 Dummy Agent에서는 |
|---|---|---|
| `SystemPromptStep` | system prompt를 기억(memory)에 저장 | messages 맨 앞 system 메시지 |
| `TaskStep` | 사용자 질문 저장 | user 메시지 |
| 2.1 `write_memory_to_messages()` | 기억(로그)을 LLM이 읽는 **chat messages 목록**으로 변환 | messages 리스트를 직접 만들어 보냄 |
| 2.2 `Model`에 보냄 → 답(completion) | LLM 호출 | `chat()` 함수 |
| 2.3 파싱 → 코드 조각 꺼냄 | 글에서 코드 블록만 | `stop=["Observation:"]` + JSON 꺼내기 |
| 2.4 실행 | 코드를 돌림 | `TOOLS[name](**args)` |
| 2.5 `ActionStep`에 기록 | 생각·코드·결과(관찰)를 기억에 추가 | Observation을 messages에 붙임 |
| `step_callbacks` | 단계마다 끝에 부르는 내 함수(선택) | 없었음. 예: 단계마다 로그 저장 |

  - 2.1~2.5를 `final_answer`가 나오거나 `max_steps`(기본 20)에 닿을 때까지 반복 = TAO 루프
- 예시 ① **플레이리스트**: `CodeAgent(tools=[DuckDuckGoSearchTool()], model=InferenceClientModel())`. 도구 이름은 `web_search` → 실행 로그에 `web_search(query=...)` 코드가 보임
- 예시 ② **메뉴**: `@tool suggest_menu(occasion)`. docstring에 **허용 값(casual/formal/superhero/custom)을 적어 두면** 모델이 없는 값을 지어내는(hallucination) 걸 줄임 → 도구 설명서 = 모델이 읽는 유일한 사용법
- 예시 ③ **준비 시간 계산**: 에이전트 코드는 smolagents의 **자체 파이썬 실행기**(`LocalPythonExecutor`)에서 돔. 허용 목록 밖 `import`는 막힘(sandbox 비슷한 안전장치) → `additional_authorized_imports=['datetime']`로 추가 허용
  - 확인(smolagents 1.26, 2026-11-19): 기본 허용 = `collections datetime itertools math queue random re stat statistics time unicodedata` → **`datetime`은 이미 기본 허용**이라 이 예제에선 사실 안 써도 됨. `import os`는 "Import of os is not allowed"로 막힘
  - 원문 코드 위쪽 `import numpy`, `import time`, `import datetime`은 **내 노트북**의 import일 뿐, 에이전트 코드의 허용 여부와 무관
  - 주의: 공식 문서도 로컬 실행기는 완전한 보안 장치가 아니라고 함 → 진짜 격리는 Docker·E2B 같은 원격 sandbox ([secure code execution](https://huggingface.co/docs/smolagents/tutorials/secure_code_execution))
- **Hub 공유**: `agent.push_to_hub('아이디/이름')` 올리기, `from_hub(..., trust_remote_code=True)` 내려받기. 올리면 Space로도 바로 써 볼 수 있음
  - 우리 규칙: Hub 쓰기·`trust_remote_code`(남의 코드를 내 PC에서 실행)는 **승인 받고** (`docs/ai-workflow.md`)
- **완성판 Alfred**: 도구를 만드는 세 가지 길이 한 에이전트에 다 들어 있음

| 종류 | 예 | 모양 |
|---|---|---|
| 기본 제공 도구 | `DuckDuckGoSearchTool` `VisitWebpageTool` `FinalAnswerTool` | 가져다 넣기만 |
| `@tool` 함수 | `suggest_menu`, `catering_service_tool` | 함수 + 타입 힌트 + docstring |
| `Tool` 클래스 | `SuperheroPartyThemeTool` | `name` · `description` · `inputs` · `output_type` + 실제 일은 `forward()` |

  - `max_steps=10`(최대 바퀴 수), `verbosity_level=2`(로그 자세히)
  - `final_answer` 도구는 CodeAgent가 **항상 자동으로** 넣음(1.26 확인) → 목록의 `FinalAnswerTool()`은 없어도 됨
  - `catering_service_tool`은 `query`를 안 씀 → 검색하는 척하는 **연습용 가짜 도구**
- **추적(tracing)**: 에이전트는 예측이 어렵고 속을 보기 어려움 → 실행 기록을 바깥에 남겨 나중에 분석. 비행기 **블랙박스**
  - **OpenTelemetry** = 실행 기록 형식의 공통 표준, `SmolagentsInstrumentor().instrument()` = smolagents에 기록 장치 달기, **Langfuse** = 그 기록을 받아 화면으로 보여 주는 서비스(클라우드)
  - 원문은 키를 `os.environ[...] = "sk-lf-..."`로 코드에 직접 씀 → 우리는 **`.env`에만** (비밀 규칙). 클라우드 대신 내 PC에서 보는 방법도 있음 ([inspect runs](https://huggingface.co/docs/smolagents/tutorials/inspect_runs))
  - 자세한 건 Bonus Unit 2 (에이전트 관찰·평가)
  - (2026-11-22 다시 정리) **필수 아님**: 코스 진도·인증서와 무관한 선택 실습. 하면 `agent.run()` 한 번 = trace 하나가 웹 화면에 남고, 바퀴·LLM 호출·도구 호출을 나무 모양으로 클릭해 볼 수 있음(노트북 3단계에서 손으로 본 memory를 화면으로 보는 것). 주의: Langfuse Cloud를 쓰면 프롬프트·검색 결과·답이 **외부 서버로 전송**됨 → Ollama로 다 내 PC에서 돌리는 의미가 줄어듦. 키 없이 내 PC에서만 보려면 Phoenix(로컬 서버) 같은 대안
- 실습 메모: 예제는 `InferenceClientModel`(HF 서버, 크레딧) → 데스크탑에선 `LiteLLMModel("ollama_chat/qwen3.5:9b")`로 바꿈. Langfuse·Hub 공유는 계정·키가 필요해 선택
- 실습 노트북: `code/code_agents_ollama.ipynb` (2026-11-19 만듦, 클라우드에서 가짜 모델로 전 칸 실행 확인 — 진짜 Ollama 결과는 데스크탑에서). 원문 예제 ①②③ + 완성판 Alfred, 덤으로 기억(memory) 들여다보기 · docstring 허용 값 지우기 실험 · `import` 막힘 확인 · `step_callbacks`
  - 확인(1.26): 기억 속 관찰은 `tool-response` 역할로 저장되고, 모델에게 보내기 직전에 `user`로 바뀜(`tool_role_conversions`). 행동 기록 `tool-call`은 `assistant`로
- 실습 결과 (2026-11-22, 데스크탑 `qwen3.5:9b`, `max_steps=6`)
  - **예제 ① 플레이리스트**: 1~5바퀴 전부 `web_search`(검색어만 조금씩 바꿈) → 6바퀴에 `final_answer`. 사용자가 "이상하다"고 느낀 점을 같이 확인함
    - 6바퀴 답은 **모델이 스스로** 낸 것(강제 종료였다면 `Reached max steps` 에러가 남). 모델은 남은 바퀴 수를 모름(1.26 확인: 남은 바퀴는 planning을 켰을 때만 알려 줌) → 딱 6에서 끝난 건 우연에 가까움
    - 검색 결과가 5번 다 거의 같음(`late nights in the wayne manor` 유튜브가 매번 1등). 원인: 웨인 저택은 **가상의 장소**라 "파티 음악 추천"이 딱 맞게 나오는 페이지가 없음 + Spotify 결과는 곡 목록 없이 "Sign up..."뿐 + 이 예제엔 `visit_webpage`가 없어 **페이지를 열어 볼 수 없음** → 더 찾을 게 없어서 같은 검색을 맴돔
    - "겹치는 걸 고른 건가?" → **반쯤 맞음**. 코드로 교집합을 계산한 게 아니라, 6바퀴 때 messages에 쌓인 검색 결과 5개를 **모델이 한꺼번에 읽고 요약**. 답 1번(5번 다 나온 것)·2번(1·5번)·3번(4번)은 검색 결과에서 왔고, 4번 "재즈·80년대 뉴웨이브" 등은 **검색 결과에 없는 모델의 일반 지식**
    - 화면의 Input tokens는 **누적값**(1.26 `monitoring.py` 확인). 바퀴별로 빼 보면 2,204 → 3,377 → 4,731 → 5,739 → 6,810 → 7,732로 매번 검색 결과만큼 커짐. `num_ctx=8192`에 거의 닿음 → 한 바퀴 더 갔으면 넘쳤을 것
    - 모델의 생각(Thought)은 기본 로그(`verbosity_level=1`)에선 안 보임(DEBUG 단계). `agent.memory.steps[i].model_output`으로 확인 가능
    - `Provider List: https://docs.litellm.ai/...` 줄은 LiteLLM이 찍는 안내문, 결과와 무관
  - 5단계 다시 설명 들음(2026-11-22): 5-A 에이전트 코드는 별도 실행기에서 돌고 허용 목록 밖 `import`는 막힘(출입 카드 비유) / 5-B 필요한 모듈만 골라 허락 / 5-C 도구 없이 코드로 계산 + `step_callbacks`로 바퀴마다 보고받기. 콜백 속 토큰은 그 바퀴 값, 회색 줄은 누적값
  - 3~6단계도 데스크탑에서 끝까지 실행함(2026-11-22, 사용자 보고). 3단계 이후 결과는 따로 붙여 주지 않아 기록 없음 → 노트북 0~6단계 실습 완료
- 내 말로 (2026-11-22): 결국 **직접 코드를 쓸 수 있는 에이전트**를 만든 것. 처음엔 에이전트가 어떻게 굴러가는지(기억을 messages로 바꿔 모델에게 보내고 → 코드 실행 → 기록) 봤고, 플레이리스트에서 **이미 만들어져 있는 도구**를 가져다 쓰는 법, 메뉴에서 **도구를 직접 만들어** 쓰는 법, 준비 시간 계산에서 `import`와 **보안**(허용 목록) 문제를 다룸. 그리고 에이전트를 **Hub에 올려 공유**하는 법, 외부 프로그램(Langfuse)으로 **실행 기록(trace)을 보는 법**까지. Langfuse는 이번엔 안 해 봄. 유난히 어려웠던 섹션
  - AI 보충: 완성판 Alfred에서 도구 만드는 세 가지 길(기본 제공 · `@tool` 함수 · `Tool` 클래스)이 한 에이전트에 다 들어 있다는 것, 준비 시간 예제의 핵심은 "도구가 0개인데도 코드로 계산"(Generality)이라는 것

### 4. Tool Calling Agents — 2026-11-22 읽음

- ToolCallingAgent = smolagents의 두 번째 에이전트. 행동을 **JSON 구조**(도구 이름 + 인자)로 냄. 모델 회사(OpenAI·Anthropic 등) API에 들어 있는 **tool calling 기능**을 그대로 씀 → 업계 표준 방식
- 같은 일, 다른 모양 (Alfred: 출장 요리 + 파티 테마 검색)
  - CodeAgent: `for query in [...]: print(web_search(...))` — 반복문 하나로 두 번
  - ToolCallingAgent: `[{"name": "web_search", "arguments": ...}, {"name": "web_search", ...}]` — 호출 2개를 목록으로. 시스템이 이 JSON을 읽어 실행
  - (1.26 확인) 실제 인자는 `{"query": "..."}` 사전 모양. 원문 예시는 글자만 쓴 간단 버전
- 동작 과정은 CodeAgent와 **똑같은 TAO 루프**(3번 섹션 표). 다른 건 **행동의 모양**뿐: 코드 대신 JSON → 시스템이 파싱해 도구 실행
- smolagents가 CodeAgent를 기본으로 미는 이유: [전반적으로 성능이 더 좋음](https://huggingface.co/papers/2402.01030) (3번 섹션 근거 논문). ToolCallingAgent는 **변수 처리·복잡한 도구 호출이 필요 없는 단순한 시스템**에 효과적
- 예제: `ToolCallingAgent(tools=[WebSearchTool()], model=InferenceClientModel())` — `CodeAgent`에서 **클래스 이름만** 바뀜
  - 로그: `Executing parsed code:` 대신 `Calling tool: 'web_search' with arguments: {'query': ...}`
- 확인(smolagents 1.26 소스, 2026-11-22)
  - 모델에게 도구 목록을 글이 아니라 API의 `tools` 칸으로 따로 보내고, 모델은 답을 `tool_calls` 칸에 돌려줌. 그 칸이 비어 오면 그때만 글에서 JSON을 찾아 꺼냄(`parse_tool_calls`) → Unit 1 Dummy Agent처럼 손으로 오려 내는 일이 대부분 없어짐
  - `tool_choice="required"`: 매 바퀴 **반드시 도구를 불러야** 함. 최종 답도 `final_answer` 도구 호출(`{'answer': ...}`)로 냄. `final_answer`는 다른 도구와 같은 바퀴에 섞으면 에러
  - 한 바퀴에 도구 호출이 여러 개 오면 **동시에(병렬)** 실행 (`max_tool_threads`)
  - `WebSearchTool` = 기본 제공 웹 검색(기본 엔진 DuckDuckGo, `bing`도 가능). 이름 `web_search`는 `DuckDuckGoSearchTool`과 같음
- 실습 노트북: `code/tool_calling_agents_ollama.ipynb` (2026-11-22 만듦, 클라우드에서 가짜 모델로 2~4단계 실행 확인 — 진짜 Ollama 결과는 데스크탑에서). 원문 예제 + `tool_calls` 들여다보기 + **같은 계산 문제를 CodeAgent vs ToolCallingAgent로 비교**. 사용자 결정(2026-11-22): 내용이 간단해서 **실습은 안 함**(선택으로 남겨 둠)
- 내 말로 (2026-11-22): 툴 콜링 에이전트는 해야 되는 툴(도구 호출)을 파이썬 코드가 아니라 **JSON 블록 형태**로 만들어 줌. 내용이 간단함 (CodeAgent와 행동 모양만 다르고 나머지는 같아서)

#### 2.1 중간 정리 — 내 말로 (2026-11-22, 0~4번)

- 결국 **조립 키트**, 그러니까 AI 에이전트의 **프레임워크**에 대해 다루는 내용. 첫 번째로 HF가 만든 프레임워크 **smolagents**를 함
- 처음엔 smolagents의 **장점**에 대해 얘기함
- **CodeAgent**는 기본 에이전트. 행동을 **파이썬 코드로 직접** 써 주는 에이전트 → 이걸 바탕으로 CodeAgent를 알아봄
- **ToolCallingAgent**는 해야 되는 도구 호출을 파이썬 코드가 아니라 **JSON 블록** 형태로 만들어 줌
- AI 보충: CodeAgent가 코드로 "만드는" 건 **도구 자체가 아니라 도구를 부르는 행동**. 도구는 우리가 만들거나(`@tool`, `Tool` 클래스) 기본 제공 도구를 가져다 넣음 → 모델은 그 도구를 코드 안에서 `web_search(...)`처럼 **부름**. 두 에이전트 모두 도구는 같고, **부르는 방식**만 코드 vs JSON
  - 내 말로 (보충 듣고): 아, **도구를 부르는 행동**을 코드로 만들어 주는 거구나. 동적 도구 생성(`questions.md`에서 물어본 것)처럼 도구를 에이전트가 직접 만들 수도 있지만, 3·4번에선 **도구는 주어져 있다고 가정**하고 **어떻게 부르는지**만 본 것 → 맞음. 도구를 어떻게 **만드는지**는 다음 5번 Tools에서

### 5. Tools — 2026-11-22 읽음

- 3·4번은 "주어진 도구를 **어떻게 부르나**", 5번은 "도구를 **어떻게 만드나**"
- smolagents에서 도구 = **LLM이 부를 수 있는 함수**. LLM은 함수 속 코드를 못 보고 **사용 설명서(interface description) 4칸**만 봄: ① 이름 ② 설명 ③ 입력(종류·설명) ④ 출력 종류 — Unit 1 Tools 섹션과 같은 얘기
- 만드는 법 2가지

| | `@tool` 데코레이터 | `Tool` 클래스 상속 |
|---|---|---|
| 언제 | **간단한 도구** (원문 추천) | 더 복잡한 도구 |
| 설명서 4칸 | 함수 이름 · docstring · 타입 힌트 + `Args:` · `-> 타입`에서 **자동으로** 뽑음 | `name` · `description` · `inputs` · `output_type`을 **직접** 적음 |
| 실제 일 | 함수 본문 | `forward()` 메서드 |
| 원문 예제 | `catering_service_tool` (별점 최고 업체) | `SuperheroPartyThemeTool` (테마 → 파티 아이디어) |

- 기본 도구 상자: `PythonInterpreterTool` `FinalAnswerTool` `UserInputTool` `DuckDuckGoSearchTool` `GoogleSearchTool` `VisitWebpageTool`
- 남의 도구 가져오기·내 도구 공유: `push_to_hub()`(올리기) · `load_tool(..., trust_remote_code=True)`(Hub에서) · `Tool.from_space()`(Gradio Space를 도구로, `gradio_client`) · `Tool.from_langchain()`(LangChain 도구, SerpAPI 키) · `ToolCollection.from_mcp()`(MCP 서버의 도구 묶음, `smolagents[mcp]`)
  - 원문은 토큰·API 키를 코드에 직접 씀(`token="<...>"`, `os.environ['SERPAPI_API_KEY'] = '...'`) → 우리는 **`.env`에만**
- 확인(smolagents 1.26, 2026-11-22)
  - `@tool`은 `Args:` 설명이 빠지면 `DocstringParsingException`, 타입 힌트가 빠지면 `TypeHintParsingException` → **도구를 만드는 순간** 에러
  - `Tool` 클래스는 `forward`의 인자 이름이 `inputs` 키와 다르면 만들 때 에러
  - 같은 도구를 두 방법으로 만들면 모델이 보는 설명서(`to_code_prompt()`)가 **글자 하나 안 다르고 똑같음**. `@tool` 결과도 `Tool`의 한 종류 → `@tool`은 클래스를 자동으로 만들어 주는 지름길
  - `add_base_tools=True`: CodeAgent = `web_search`(DuckDuckGo) · `visit_webpage`, ToolCallingAgent는 여기에 `python_interpreter`를 더 넣음(코드로 행동하지 않으니 계산 도구가 필요). `final_answer`는 언제나 자동
  - `DuckDuckGoSearchTool`과 `GoogleSearchTool`은 **둘 다 이름이 `web_search`** → 원문처럼 같이 넣으면 `ValueError`(이름 중복). 같이 쓰려면 하나의 `.name`을 바꿔야 함. Google 쪽은 SerpAPI/Serper 키도 필요
  - `UserInputTool`(`user_input`) = 에이전트가 **사람에게** 묻고 답을 관찰로 받는 도구 (`input()`을 부름)
- **Sharing and Importing 실전 정리** (2026-11-22 사용자 질문: "실전에선 이걸 많이 쓸 것 같은데 뭘 해야 하나?")
  - 큰 그림: **내보내기 1개**(`push_to_hub`) + **가져오기 4개**(Hub 도구 · Space · LangChain · MCP). 어디서 가져오든 결과는 같은 `Tool` → `tools=[...]`에 넣기만. 스마트폰 앱스토어에서 앱 받기와 비슷
  - 확인(1.26): `push_to_hub`는 HF **Space**를 하나 만들어 `tool.py`(도구 코드) · `app.py`(Gradio 화면) · `requirements.txt`를 올림 → 올린 도구는 웹에서 바로 써 볼 수 있음. `load_tool`은 그 Space의 `tool.py`를 내려받아 **내 PC에서 실행** → 그래서 `trust_remote_code=True`가 필요
  - `from_space`는 반대로 코드를 안 받고, 남의 Space(그쪽 서버)에 **요청만** 보내고 결과를 받음(`gradio_client`) → 내 PC 안전 걱정은 적지만, 내 입력이 그 서버로 감 + 무료 GPU 사용량 제한
  - 실전에서 가장 중요한 건 **MCP**: 지금 Claude 앱에 연결된 Todoist·Google Calendar 연결도 MCP. 서버 하나를 연결하면 도구 여러 개(할 일 추가·조회 …)가 한꺼번에 들어옴. 한 번 만든 MCP 서버는 Claude·smolagents 등 여러 앱에서 같이 씀
  - 사용자 결정: **지금은 안 함**. 남의 도구가 필요하거나 직접 해 보고 싶은 게 생기면 그때 (필요할 것: HF 토큰 — 가져오기는 Read, 올리기는 Write / 방법별 추가 설치 / `trust_remote_code`·Hub 올리기는 승인 절차)
- 실습 노트북: `code/tools_ollama.ipynb` (2026-11-22 만듦, 클라우드에서 가짜 모델로 2~7단계 실행 확인 — 진짜 Ollama 결과는 데스크탑에서). 설명서 4칸 꺼내 보기 · 모델 없이 도구 직접 부르기 · 설명서 빠뜨리면 에러 · 목록에 없는 테마 · 두 방법 비교 · 기본 도구 상자 · 에이전트가 나에게 질문. 8단계(Hub·Space·LangChain·MCP)는 읽기만. **데스크탑 실행은 아직**(사용자가 나중에 해 보기로)
- 내 말로 (2026-11-22): Tools도 크게 별게 없음, 사실 우리가 했던 내용들. 도구는 결국 **LLM이 에이전트 시스템에서 부르는 함수**인데, LLM은 이 도구가 **안에서 어떻게 돌아가는지 모름**. 그래서 LLM이 이해하기 쉽게 **interface description**으로 잘 설명해야 함 → name · description · input type · output type이 잘 정의돼야 하고, 그래서 LLM이 도구를 이해하고 **필요하면 꺼내 씀**. 만드는 법은 `Tool` 클래스로 직접 정의하는 방법, 아니면 `@tool`을 붙이는 방법(우리가 제일 많이 쓰는 형태). 어느 쪽이든 LLM 입장에선 **두 개를 크게 구분 못 함** → 결국 **설명을 잘 해 줘야** 함. 그리고 기본 도구들을 간단히 보고, 마지막에 sharing and importing tools까지
  - AI 보충: "Tool 클래스 안에 서브 클래스를 정의"보다는 **`Tool` 클래스를 물려받아(상속) 내 클래스(서브클래스)를 만든다**가 정확. 설계도 `Tool`을 물려받고 4칸 + `forward()`만 채움. "LLM이 둘을 구분 못 한다"는 노트북 6단계(`to_code_prompt()` 결과가 똑같음)로 확인한 그대로

### 6. Building Agentic RAG Systems (Retrieval Agents) — 2026-11-22 읽음

- RAG = ① 찾기(Retrieval) ② 붙이기(Augmented) ③ 답 쓰기(Generation). 1번 노트의 "오픈북 시험"
- **보통 RAG vs Agentic RAG**

| | 보통 RAG | Agentic RAG |
|---|---|---|
| 검색 횟수 | **한 번**, 순서가 코드로 정해짐 (workflow) | 에이전트가 정함, **여러 번** 가능 |
| 검색어 | 사용자 질문 **그대로** | 에이전트가 **직접 만들고 고침** |
| 결과가 모자라면 | 그대로 답 | 결과를 **따져 보고**(critique) 다시 찾음 |
| 한계 | 질문과 글자·뜻이 직접 닮은 것만 찾음 → 관련 있는 정보를 놓침 | 느리고 모델 호출이 많아짐 (원문엔 없음, AI 보충) |

- 원문 예제 ① **웹 검색**: `CodeAgent` + `DuckDuckGoSearchTool` → "럭셔리 슈퍼히어로 파티 아이디어(꾸미기·공연·음식)" 검색. 원문 4단계 중 "Stores for Future Reference(나중을 위해 저장)"는 과장 — 에이전트 기억(`agent.memory`)은 **실행 한 번 안에서만**, 다음 `run()`은 기본 `reset=True`라 지워짐. 이어 쓰려면 `reset=False` (확인: smolagents 1.26 `run()` 인자)
- 원문 예제 ② **내 지식 창고**: 문서(`Document` = 글 + 꼬리표 `metadata`) → `RecursiveCharacterTextSplitter`로 **조각(chunk)** (`chunk_size=500`, `chunk_overlap=50`, 자르는 자리 순서 문단→줄→문장→단어→글자) → `BM25Retriever`(상위 `k=5`) → `Tool` 클래스로 감싸 `party_planning_retriever` 도구 → `CodeAgent`
- 확인 (2026-11-22, 클라우드에서 직접 실행: smolagents 1.26 · langchain-community 0.4.2 · rank_bm25 0.2.2)
  - **BM25는 뜻 검색이 아니라 키워드(단어 맞추기) 검색**. 원문 도구 설명엔 "semantic search"라고 써 있지만 틀린 말. 뜻 검색은 임베딩(벡터 DB)
  - 원문 데이터는 조각이 **5개**인데 `k=5` → 무엇을 검색해도 **5개 전부** 돌려줌(`spaceship`도). 검색이 아니라 "전부 보여 주기". 글도 전부 500자 미만이라 splitter도 **안 자름**
  - 기본 단어 쪼개기가 `text.split()`(띄어쓰기만) → `catering,`(쉼표) ≠ `catering`, `For` ≠ `for` → **`catering`으로 검색해도 점수 전부 0**. 소문자 + 영어·숫자만 뽑는 `preprocess_func`로 고치면 Catering이 1등
  - 고쳐도 `food`(본문에 없는 단어), `decoration`(본문엔 `Decorate`, `Decoration`은 metadata에만) → 0점. BM25는 **본문만, 글자 그대로** 봄 → 검색어를 바꿔 다시 찾는 게(Query Reformulation) 에이전트가 할 일
  - 원문의 `from langchain_community.docstore.document import Document`는 `langchain_core.documents.Document`와 같은 물건. `langchain-community`는 가져올 때 "더 이상 관리 안 함(sunset)" 경고가 뜸 → 지금은 무시해도 됨
  - `chunk_overlap`은 경계의 "덩어리"(문장·단어)를 통째로 다음 조각에 다시 붙임 → 원문처럼 `"."`로 문장 단위로 자르면 문장이 overlap보다 길어서 **겹침이 거의 안 생김**. 단어 단위로 자르면 잘 보임
- 고급 전략 7가지: ① Query Reformulation(검색어 다듬기) ② Query Decomposition(여러 걸 묻는 질문을 검색 여러 개로) ③ Query Expansion(같은 뜻 여러 말로 다 검색) ④ Reranking(넉넉히 찾고 **Cross-Encoder**로 다시 줄 세우기) ⑤ Multi-Step Retrieval(앞 결과를 보고 다음 검색) ⑥ Source Integration(웹 + 내 문서) ⑦ Result Validation(관련·정확한지 따져 보고 넣기)
- 잘 만들려면: 질문 종류에 맞게 **도구 고르기** · 기억으로 **같은 검색 반복 피하기** · **fallback**(1차 검색 실패 시 플랜 B) · **검증 단계**
- 더 보기: [Agentic RAG cookbook](https://huggingface.co/learn/cookbook/agent_rag) (Query reformulation · self-query)
- **코스 기준 핵심만** (2026-11-22, 노트가 원문보다 커졌다는 사용자 지적 뒤 정리): 위 "확인" 묶음(BM25 함정·overlap·임베딩)은 **원문 밖·선택**. 원문에서 가져갈 건 ① 보통 RAG vs Agentic RAG ② 예제 ① 웹 검색 도구 ③ 예제 ② 문서를 잘라 검색기에 넣고, **검색기를 `Tool`로 감싸** 에이전트에게 주기 ④ 고급 전략 7가지는 이름·한 줄 뜻만. 조각 자르기 = "긴 글을 작게 나눠야 찾기 쉬움", BM25 = "질문에 맞는 조각을 골라 주는 검색 방법" 정도면 충분
- 대화에서 정리 (2026-11-22): 사용자 질문 "결국 계산기를 도구로 주듯 **검색기를 도구로 감싸** 에이전트에게 준 것?" → 맞음. 에이전트 입장에선 둘 다 "글 넣으면 글 나오는 함수". "RAG는 검색만?" → 아님, **찾기 + 그걸 보고 LLM이 답 쓰기**까지가 RAG. RAG는 에이전트의 종류가 아니라 **답하는 방식(패턴)**, 내 자료·최신 정보로 답해야 할 때 씀. 에이전트 없이도 가능(검색 한 번 → 답, 순서 고정) / Agentic RAG = 찾기를 도구로 에이전트에게 맡겨 언제·몇 번·무슨 검색어로 찾을지 에이전트가 정함. 다른 도구(계산기 등)와 같이 줄 수도 있음
- 실습 노트북: `code/retrieval_agents_ollama.ipynb` (2026-11-22 만듦, 클라우드에서 가짜 모델로 모델 없는 칸·에이전트 흐름 실행 확인, 웹 검색 칸은 클라우드 네트워크가 막혀 확인 못 함). 웹 검색 RAG · 문서 자르기와 overlap · BM25 함정 2개 직접 확인 · 도구로 감싸 검색어 관찰(🔎) · `reset=False` 기억 · 도구 2개 고르기 · (선택) Ollama 임베딩으로 뜻 검색(`ollama pull nomic-embed-text`, 약 270MB). **새 패키지 3개** → 데스크탑에서 `pip install -r requirements.txt` 필요. **코스만 따라가려면 0 → 1 → 2 → 3(첫 칸) → 5(첫 두 칸)만** 실행 = 원문 예제 ①②. 나머지 칸은 원문 밖·선택
- 내 말로:

### 7. Multi-Agent Systems — 2026-11-22 읽음

- 한 문장: 에이전트 하나에게 다 시키지 말고 **팀장(manager / orchestrator)** 이 **팀원(managed agent)** 에게 일을 나눠 맡김. 팀원은 자기 도구로 일하고 **보고서(글)만** 돌려줌
- 원문 예: 팀장 + 코드 실행 + 웹 검색 팀원(`DuckDuckGoSearchTool`·`VisitWebpageTool`) / Multi-Agent RAG = 웹 팀원 + 검색(Retriever) 팀원 + 그림 생성 팀원
- 좋은 점 2가지 (원문): ① 각자 **자기 일에만 집중** → 더 잘함 ② **기억이 나뉨** → 한 번에 모델이 읽는 입력 토큰이 줄어 빠르고 쌈. 에이전트 하나로 웹페이지를 계속 읽으면 "context window is quickly filling up"
- 원문 과제: Alfred가 사라진 배트모빌 대신 배트맨 영화 촬영지에 남은 차를 찾기 → 촬영지 + 슈퍼카 공장을 찾아 Gotham(뉴욕 좌표)까지 **화물기** 시간 계산 → 시간별 색깔 세계 지도. (원문 이야기는 "boat"인데 도구·질문은 cargo plane — 원문이 섞어 씀)
- 원문 흐름: ① 에이전트 하나(`max_steps=20`) → 표 ② `planning_interval=4` + "전문 분석가" 프롬프트 → 더 짧은 보고서 ③ **팀으로 나눔**: `web_agent`(Qwen2.5-Coder-32B, `name`·`description`) + 팀장(DeepSeek-R1, `managed_agents=[web_agent]`, plotly 허락, `planning_interval=5`, `final_answer_checks`=GPT-4o가 지도 그림 채점) → `manager_agent.visualize()`로 팀 구조 나무 그림 → 지도는 `manager_agent.python_executor.state["fig"]`
- 새 기능 정리

| 기능 | 뜻 |
|---|---|
| `name` · `description` | 팀원 필수 2칸. 팀장이 부를 이름 + 뭘 잘하는지 소개글 = 도구 설명서와 같은 역할 |
| `managed_agents=[...]` | 여기에 넣으면 팀장. 팀장 눈엔 팀원도 **도구 하나** (`팀원(task=..., additional_args=...) -> str`) |
| `planning_interval=N` | N Step마다 계획 Step(아는 것 정리 + 할 일 목록)을 끼워 넣음 |
| `final_answer_checks=[함수]` | `final_answer` 전에 검사. 실패하면 에러가 기억에 남고 **다시 시도** |
| `visualize()` | 팀장·팀원·도구 관계를 나무 모양으로 출력 |
| `python_executor.state` | CodeAgent가 코드로 만든 변수가 남아 있는 곳 (예: `fig`) |

- **원문 코드 그대로 하면 막히는 곳** (2026-11-22, 클라우드에서 smolagents 1.26 + 가짜 모델로 확인 → 노트북에 고쳐 넣음)
  - `additional_authorized_imports=["plotly"]`로는 `import plotly.express`가 **막힘** → `"plotly.*"` 필요. `px.colors.sequential.Magma`는 `_plotly_utils`도 막혀서 `"_plotly_utils.*"`도
  - 1.26은 검사 함수를 `check(final_answer, memory, agent=에이전트)`로 부름 → 원문 `check_reasoning_and_plot(final_answer, agent_memory)`는 **매번 TypeError로 검사 실패** → 답을 못 내고 맴돎. `agent=None` 칸을 넣어야 함
  - `VisitWebpageTool` 기본 `max_output_length=40000`자(≈1만 토큰) > 우리 `num_ctx=8192` → 4,000자로 줄임
  - 원문 팀장 질문 속 plotly 예시는 그대로 돌리면 에러(`carshare` 표엔 `name` 열이 없고 `size=100`도 안 됨) → "이런 모양으로 그려라" 예시일 뿐
  - PNG 저장(`write_image`, `kaleido`)은 크롬이 따로 필요 → `write_html`로 대신. 원문 비용(Together AI · GPT-4o 채점 · Serper 키) → Ollama · 코드 검사 · DuckDuckGo로 무료
- 원문 밖·선택 (소스로 확인한 속사정)
  - 팀장 시스템 프롬프트에 팀원이 **파이썬 함수**로 소개됨 + *"Since this team member is a **real human**, be as detailed and verbose as necessary"* → 팀장에게 "팀원은 사람이니 자세히 시켜라"라고 말함
  - 팀원은 일을 받을 때 "너는 팀장이 시킨 일을 하는 `이름`이야" + 보고서 양식(`### 1. 짧은 결과` / `### 2. 아주 자세한 결과` / `### 3. 덧붙일 내용`)을 같이 받음. 결과는 `Here is the final answer from your managed agent '이름':`으로 포장돼 팀장의 **관찰**로 들어감. 팀원의 중간 과정은 팀장 기억에 없음
  - 팀원은 불릴 때마다 기억을 **새로** 시작 (`run()` 기본 `reset=True`)
  - `name`·`description` 없는 팀원 → `All managed agents need both a name and a description!`
- 원문 밖·선택 — 팀원 여러 명을 **동시에(병렬)** 돌릴 수 있나? (2026-11-22 사용자 질문, 1.26 소스 확인)
  - `CodeAgent` 팀장: **아니요, 차례대로**. 팀장 코드가 한 줄씩 실행돼서 `web_agent(...)`가 끝나야 다음 줄로 감. 그동안 팀장은 **기다릴 뿐**(같이 돌지 않음)
  - `ToolCallingAgent` 팀장: **예**. 모델이 한 번에 도구 호출 여러 개를 내면("A에게 이것, B에게 저것") 스레드로 **동시에** 실행(`max_tool_threads`로 개수 조절). 팀원도 도구 취급이라 같이 병렬
  - 내 데스크탑(GPU 1개, 10GB): 동시 요청을 Ollama가 실제로 같이 처리하는지는 `OLLAMA_NUM_PARALLEL` 설정에 달림(아니면 줄 세워 차례로). 같은 모델이면 한 번만 올리고 요청끼리 나눠 씀 → 전체 처리량은 늘지만 각자는 조금 느려지고, 요청마다 입력창(KV 캐시) 메모리가 더 듦. **다른 모델 둘**(예: 큰 팀장 + 작은 팀원)은 10GB에 같이 안 올라가면 번갈아 내렸다 올려서 오히려 느림
- 언제 나누나 (원문 밖, AI 보충): ✅ 하위 일이 글을 많이 읽을 때(검색) · 일마다 다른 도구·모델이 맞을 때 / ❌ 작고 단순한 일 — 팀원 호출만큼 모델 호출이 늘어 오히려 느림
- 더 보기: [smolagents Multi-Agent 예제](https://huggingface.co/docs/smolagents/main/en/examples/multiagents) · [What is Agentic RAG?](https://weaviate.io/blog/what-is-agentic-rag) · [Multi-Agent RAG cookbook](https://huggingface.co/learn/cookbook/multiagent_rag_system)
- 실습 노트북: `code/multi_agent_systems_ollama.ipynb` (2026-11-22 만듦, 클라우드에서 가짜 모델로 전 단계 실행 확인 — 진짜 Ollama·웹 검색 결과는 데스크탑에서). **코스만 따라가려면 0 → 1 → 2 → 3 → 4** = 원문 도구 · 원문 팀(`web_agent` + `manager_agent`, `visualize`) · 원문 과제 → 지도. 5(인터넷 없는 팀원 `search_places`, 웹이 막힐 때) · 6(팀장이 보는 글, 기억 나뉨 토큰)은 원문 밖·선택. **새 패키지 2개**(`plotly`, `pandas`) → 데스크탑에서 `pip install -r requirements.txt` 필요
- 내 말로 (2026-11-22): 멀티 에이전트라고 크게 부르지만 사실 **역할을 나눈 것**. 팀장(manager / orchestrator)에게 주어진 툴 중 하나가 **새로운 에이전트**인 셈 → 팀장은 "이런 기능이 있는 애를 불러야겠구나, 그 애한테는 이렇게 일을 시켜야겠구나" 하고 팀원에게 일을 시키고, 팀원은 받아서 함. **툴 콜링과 구조적으로 똑같음**. 장점: ① 에이전트마다 **다른 툴**을 줘도 됨(웹 검색은 팀원에게만, 팀장엔 없어도 됨) ② 모든 내용을 기억할 필요 없이 주요 내용만 → 팀장은 팀원이 어느 사이트에서 어떻게 찾았는지 몰라도 되고 **보고서 하나만** 받으면 됨 → 토큰 절약 + 일 분담. 결국 툴이 코드·JSON 함수를 넘어 **에이전트일 수도 있다**는 내용
  - AI 보충: 부르는 모양은 도구와 똑같지만(CodeAgent 팀장은 코드에 `web_agent(task="...")`), 속이 다름 — 보통 도구는 정해진 입력(타입 있는 인자) → 정해진 계산 한 번 / 팀원은 **글로 된 일감**을 받아 **자기 루프(생각→행동→관찰)를 여러 바퀴** 돌고, 자기 모델·도구로 일하고, 결과는 늘 **보고서 글**. "안에 에이전트 하나가 통째로 들어 있는 도구". 장점 ③ 팀마다 **다른 모델**도 가능(원문: 팀장 DeepSeek-R1, 팀원 Qwen-Coder). 단점: 팀원 한 번 부를 때마다 모델 호출이 여러 번 늘어 작은 일엔 오히려 느림. 팀원 기억은 부를 때마다 새로 시작(`reset=True`)

### 8. Vision Agents with smolagents — 2026-11-22 읽음

- 한 문장: 글만 읽던 에이전트에게 **눈**을 달아 줌 = **VLM**(Vision-Language Model, 그림 + 글을 같이 읽는 모델). 웹 브라우징·문서 이해처럼 **화면·그림을 봐야 하는 일**에 필요. 원문 경고: GPT-4o 같은 **센 VLM**으로 시험한 예제
- 상황: Alfred가 파티 손님 신원 확인 — "원더우먼이라는데 조커가 변장한 것 아냐?"
- 그림을 주는 방법 2가지

| | ① 처음에 주기 | ② 일하는 중에 넣기 (동적) |
|---|---|---|
| 언제 | 그림이 이미 있을 때 (예전 파티 사진첩) | 사진첩에 없어서 **웹을 돌아다니며** 찾아야 할 때 |
| 코드 | `agent.run(질문, images=images)` | `step_callbacks=[save_screenshot]` → 매 Step 끝에 브라우저 화면을 찍어 넣음 |
| 기억 어디에 | `TaskStep`의 `task_images` (질문과 같이) | 각 `ActionStep`의 `observations_images` |
| 원문 예 | 조커 사진 2장 → 의상·분장 설명 + "조커다" | 원더우먼 이미지 검색 + 위키백과 → 외모 설명 |

- 에이전트 기억 = ReAct 기록장 (`MultiStepAgent`): `SystemPromptStep`(규칙서) → `TaskStep`(질문 + 처음 준 것) → `ActionStep`(Step마다: 코드, 결과, **스크린샷**)
- ① 원문 코드: 위키백과 그림을 `requests` + `User-Agent`로 받아 `PIL.Image`로 → `CodeAgent(tools=[])` 도구 **없이** `run(..., images=images)`. 그림은 모델 입력에 질문과 같이 들어가서 **모델이 직접** 봄
- ② 새 부품: **Selenium**(파이썬으로 진짜 브라우저 조종, `driver`) · **Helium**(Selenium을 쉽게: `go_to` `click` `scroll_down`) · 브라우저 도구 3개(`search_item_ctrl_f` Ctrl+F 찾기 · `go_back` 뒤로 · `close_popups` 팝업 닫기) · **`step_callbacks`**(Step이 끝날 때마다 불러 달라고 걸어 두는 함수) · `helium_instructions`(질문 끝에 붙이는 브라우저 사용 설명서) · `additional_authorized_imports=["helium"]`
  - `save_screenshot`: 1초 기다림 → **2 Step보다 오래된 스크린샷 지우기**(입력창 아끼기) → 지금 화면을 이번 Step의 `observations_images`에 → 관찰 글에 지금 URL 붙이기
- **원문 코드 그대로 하면 막히는 곳** (2026-11-22, smolagents 1.26 소스 + 가짜 Ollama 서버·가짜 브라우저로 확인 → 노트북에 고쳐 넣음)
  - ⚠️ `LiteLLMModel`은 모델 이름이 `ollama`로 시작하면 기본으로 `flatten_messages_as_text=True`(메시지를 글로만 납작하게) → 그림을 주면 `Cannot use images with flatten_messages_as_text=True`. **`flatten_messages_as_text=False`** 를 넣으면 그림이 Ollama까지 base64로 전달됨
  - 원문 본문 `save_screenshot`: `agent.logs`는 1.26에 없음(→ `agent.memory.steps`) + 변수 이름 오타 2개(옛 스크린샷이 안 지워짐). smolagents 안 `vision_web_browser.py`(원문이 링크한 Python 파일)에 고친 버전이 있음
  - 본문엔 `helium_instructions` 정의, 크롬 띄우기(`helium.start_chrome`), `agent.python_executor("from helium import *")`가 빠짐 → 전부 그 Python 파일에 있음 (`from smolagents.vision_web_browser import helium_instructions`로 가져올 수 있음)
  - `"smolagents[all]"`은 무거운 패키지를 잔뜩 받음 → `helium`, `selenium`만이면 됨
- 대화에서 정리 (2026-11-22, 사용자 질문 "매 Step 스크린샷은 왜? 웹크롤 하면서 사진 찍어 인풋으로 받는 것?"): 거의 맞음. 단 스크린샷은 모델이 부르는 **도구가 아니라** 프레임워크가 매 Step 끝에 **자동으로**(콜백) 찍어 다음 입력에 넣는 것. 이유: `go_to`·`click` 같은 브라우저 행동은 돌려주는 글이 거의 없어서, 화면 그림이 **관찰(Observation)** 역할을 함 (안 찍으면 클릭하고도 화면을 모름). HTML 통째로는 너무 길고, 버튼·팝업은 그림이 쉬움. 도구 대신 콜백인 이유: 모델이 깜빡해도 **매번 무조건** 찍히고, 오래된 그림 정리(2 Step 전 것 삭제)도 콜백이 함. 1부는 그림을 처음에 한 번, 2부는 **행동할 때마다 결과 화면을 관찰로** 받는 것. 용어: "웹 크롤링"(많은 페이지 자동 수집)보다 **브라우저 자동화 / 웹 브라우징 에이전트**(사람처럼 한 화면씩 보며 조작)
- 원문 밖·선택: 그림도 토큰으로 바뀌어 입력창을 차지 → 우리 `num_ctx=8192`라 그림을 `thumbnail((768, 768))`로 줄임. `qwen3.5:9b`가 그림을 보는지는 **미확인** → 노트북 0단계가 Ollama `/api/show`의 `capabilities`에 `vision`이 있는지 확인 (없으면 `qwen2.5vl:7b` 약 6GB)
- 더 보기: [We just gave sight to smolagents](https://huggingface.co/blog/smolagents-can-see) · [Web Browser Automation with Agents](https://huggingface.co/docs/smolagents/examples/web_browser) · [vision_web_browser.py](https://github.com/huggingface/smolagents/blob/main/src/smolagents/vision_web_browser.py)
- 실습 노트북: `code/vision_agents_ollama.ipynb` (2026-11-22 만듦, 클라우드에서 가짜 Ollama 서버 + 가짜 브라우저로 전 단계 실행 확인 — 그림이 모델 요청에 실리는 것, 스크린샷이 최근 2장만 남는 것까지. 진짜 모델·크롬 결과는 데스크탑에서). **코스만 따라가려면 0 → 1 → 2**(모델 "눈" 시험 · 원문 1부 조커). 3(원문 2부 브라우저)은 **선택**: 크롬 + `helium`·`selenium`, 크롬 창이 실제로 뜨고 오래 걸림
- 내 말로 (2026-11-22): 비전 에이전트도 기존 것과 크게 다를 게 없이 그냥 **에이전트인데 인풋으로 비전(그림)도 받을 수 있는 것**. 처음부터 내가 그림을 줄 수도 있고, 중간중간 수시로 그림을 인풋으로 받게 할 수도 있음 → 수시로 받는다는 건 **매 Step 끝나고 스크린샷을 찍게 해서** 그걸 바탕으로 다음을 하는 것
  - AI 보충: 맞음. 조건은 모델이 **VLM**(그림을 읽는 모델)이어야 한다는 것 하나. 매 Step 스크린샷은 원문 브라우저 예제의 방법이고, 원리는 "Step 기억의 `observations_images`에 그림을 넣으면 다음 Step에 모델이 본다" → 스크린샷 말고 다른 그림(예: 도구가 만든 그래프)도 같은 자리에 넣을 수 있음

#### 2.1 smolagents 전체 정리 (2026-11-22, 0~8번 끝)

> 각 섹션의 "내 말로"를 모아 한 줄씩. 고치고 싶은 줄은 말하면 바꿈

| # | 섹션 | 한 줄 (내 말로 기준) |
|---|---|---|
| 0 | 프레임워크 소개 | LLM은 다음 단어 맞추기 선수 → 에이전트로 만들려면 도구·기억·루프를 챙겨 주는 **조립 키트(프레임워크)** 가 필요 |
| 1~2 | smolagents 소개·장점 | HF가 만든 가볍고 단순한 프레임워크, 코드로 행동하는 게 기본 |
| 3 | CodeAgents | 도구를 **부르는 행동**을 파이썬 코드로 직접 쓰는 에이전트 |
| 4 | ToolCallingAgents | 같은 도구 호출을 코드 대신 **JSON 블록**으로 |
| 5 | Tools | 도구 = LLM이 부르는 함수. LLM은 속을 모르니 **설명서(이름·설명·입력·출력)를 잘 써야** 함. `@tool` 또는 `Tool` 상속 |
| 6 | Retrieval Agents | **검색기를 도구로 감싸** 에이전트에게 줌 = Agentic RAG (언제·몇 번·무슨 말로 찾을지 에이전트가 정함) |
| 7 | Multi-Agent | **툴 자리에 에이전트**를 넣은 것 = 역할 분배. 팀장은 보고서만 받음 → 토큰 절약·일 분담 |
| 8 | Vision Agents | 에이전트인데 **그림도 입력**으로. 처음에 주거나, 매 Step 스크린샷을 관찰로 |

- 꿰는 한 줄: smolagents의 모든 섹션은 **생각 → 행동 → 관찰 루프**(Unit 1)의 부품을 바꾸는 이야기 — 행동을 어떻게 쓰나(3·4), 도구를 어떻게 만드나(5), 도구 자리에 검색기(6)·에이전트(7)를 넣으면, 관찰에 그림을 넣으면(8)
- 실습: 3번만 데스크탑에서 실행 완료. 5·6·7·8 노트북은 main에 있고 데스크탑 대기(선택)

### 9. Introduction to LlamaIndex — 2026-11-26 읽음

> 원문: [Introduction to LlamaIndex](https://huggingface.co/learn/agents-course/unit2/llama-index/introduction). 코드 없는 소개 섹션 → **실습 없음**

- 한 줄 정의(원문): LlamaIndex = **"내 데이터 위에서" 도는 LLM 에이전트**를 **index(색인)** 와 **workflow(작업 순서도)** 로 만드는 종합 도구 상자
  - index = 책 뒤 "찾아보기"처럼, 문서를 미리 정리해 둬서 빨리 찾게 만든 것. 6번 Retrieval에서 BM25 검색기를 만든 게 작은 index
- 코스가 다루는 4부분

| 원문 | 뜻 | smolagents에선 |
|---|---|---|
| Components (부품) | 프롬프트·모델·데이터베이스 같은 기본 블록. 다른 도구·라이브러리와 연결해 줌 | 모델 클래스(`LiteLLMModel`)는 있었지만 검색기·문서 쪼개기는 LangChain에서 빌려 옴 |
| Tools (도구) | 검색·계산·외부 서비스 같은 특정 능력 | 같음 (`@tool`, `Tool`) |
| Agents (에이전트) | 도구를 쓰고 스스로 결정하는 부품 | 같음 (`CodeAgent` 등) |
| Workflows (워크플로우) | 단계를 순서대로 엮은 과정. **에이전트 없이도** 에이전트 같은 동작을 짤 수 있음 | **없음** — smolagents는 순서를 전부 LLM이 정함 |

- 원문이 꼽은 장점 4개
  - **Workflow 시스템**: event-driven(사건 기반: 한 단계가 끝나며 "이벤트"를 내보내면, 그걸 기다리던 다음 단계가 실행) + async-first(비동기 우선: 기다리는 동안 다른 일) 문법으로 결정 흐름을 단계별로 정리
  - **LlamaParse**: LlamaIndex 전용 문서 해석기(PDF 표·레이아웃 등). 연결은 매끄럽지만 **유료**
  - **준비된 부품이 많음**: 오래된 라이브러리라 LLM·retriever(검색기)·index 등 검증된 부품이 많음
  - **LlamaHub**: 부품·에이전트·도구 수백 개 목록 (HF Hub의 "도구 공유"와 비슷한 역할)
- 다음 섹션: LlamaHub에서 필요한 부품(integration) 찾아 설치 → 이후 Alfred 예제로 응용
- 원문 밖·짧게: LlamaIndex는 원래 **RAG(문서 검색 + 답 쓰기) 전문 라이브러리**(옛 이름 GPT Index)로 시작했고 에이전트 기능은 나중에 붙음 → 그래서 "over your data", index가 이름에 들어감. 우리 Ollama는 LlamaHub의 Ollama 부품으로 연결할 예정(그 섹션에서 확인)
- 내 말로:

### 10. Introduction to LlamaHub — 2026-11-26 읽음 (2.2는 이론만)

> 원문: [Introduction to LlamaHub](https://huggingface.co/learn/agents-course/unit2/llama-index/llama-hub). 실습 없음 (2.2는 노트북·Ollama 없이 이론만 보기로 함)

- LlamaHub = LlamaIndex에서 쓸 수 있는 **integration(연결 부품)·에이전트·도구 수백 개의 목록** ([llamahub.ai](https://llamahub.ai/))
- 설치 이름 규칙: `pip install llama-index-{부품 종류}-{회사·프레임워크 이름}` → import 경로도 똑같이 따라감
  - 예: `llama-index-llms-huggingface-api` → `from llama_index.llms.huggingface_api import HuggingFaceInferenceAPI`
  - 예: `llama-index-embeddings-huggingface` (임베딩 부품)
- 원문 코드: `.env`에서 `HF_TOKEN` 읽기 → `HuggingFaceInferenceAPI(model_name="Qwen/Qwen2.5-Coder-32B-Instruct", ...)` → `llm.complete("Hello, how are you?")`. 에이전트가 아니라 **LLM을 한 번 부르는 것**뿐 (Unit 1 Dummy Agent의 첫 호출과 같은 단계)
- smolagents와 다른 점: smolagents는 모델 연결 클래스가 **패키지 하나에 다 들어 있음**(`InferenceClientModel`, `LiteLLMModel`). LlamaIndex는 **본체 + 부품마다 작은 패키지를 따로** 설치 → 필요한 것만 받지만 이름을 찾아야 함 (그래서 LlamaHub가 있음)

| 하는 일 | smolagents | LlamaIndex |
|---|---|---|
| HF 서버 모델 연결 | `InferenceClientModel` | `HuggingFaceInferenceAPI` (`llama-index-llms-huggingface-api`) |
| 그냥 한 번 묻기 | `model(messages)` | `llm.complete("...")` |

- 원문 밖·짧게: Ollama용 부품은 `llama-index-llms-ollama` → `from llama_index.llms.ollama import Ollama` (이름 규칙 그대로)
- 내 말로:

### 11. What are Components in LlamaIndex? — 2026-11-26 읽음 (이론만)

> 원문: [What are Components in LlamaIndex?](https://huggingface.co/learn/agents-course/unit2/llama-index/components). 실습 없음

- 핵심: 수많은 부품 중 **`QueryEngine`** 하나에 집중 → 에이전트의 **RAG 도구**로 쓸 수 있어서
- RAG 5단계(원문) ↔ 원문 코드 ↔ 2.1의 6번 Retrieval에서 한 것

| 단계 | 뜻 | LlamaIndex 부품 | 2.1의 6번에서는 |
|---|---|---|---|
| 1 Loading | 파일·PDF·웹·DB에서 데이터 가져오기 | `SimpleDirectoryReader` → `Document` (복잡한 건 LlamaParse·LlamaHub 로더) | 파이썬 리스트로 글 5개 직접 씀 |
| 2 Indexing | 찾기 쉬운 구조 만들기 = 보통 **임베딩** | `IngestionPipeline` = `SentenceSplitter`(문장 경계로 자르기 → `Node`) + `HuggingFaceEmbedding`(조각 → 의미 벡터) | LangChain 텍스트 분할기 + **BM25(키워드)** |
| 3 Storing | 다시 임베딩하지 않게 저장 | `ChromaVectorStore`(폴더 `./alfred_chroma_db`에 저장) → `VectorStoreIndex.from_vector_store` | 저장 안 함, 매번 새로 |
| 4 Querying | 찾고 답하기 | `index.as_query_engine(llm=...)` → `.query("...")` | `Tool`로 감싼 검색기 |
| 5 Evaluation | 답이 얼마나 좋은지 재기 | `FaithfulnessEvaluator` 등 | 없음 |

- `Document` = 불러온 문서 한 개 / `Node` = 그 문서의 조각(어느 문서에서 왔는지 기억함)
- 저장할 때와 찾을 때 **같은 임베딩 모델**(`BAAI/bge-small-en-v1.5`)을 써야 함 → 질문과 조각을 같은 "의미 공간"에 놓아야 비교 가능
- index를 쓰는 3가지 모양

| 메서드 | 돌려주는 것 | 비유 |
|---|---|---|
| `as_retriever` | 관련 조각 목록 + 점수(`NodeWithScore`) | 사서가 **책만** 찾아 줌 (2.1의 6번 검색 도구가 이것) |
| `as_query_engine` | **글로 쓴 답** 하나 | 사서가 찾아 읽고 **답까지** 써 줌 (R+A+G 전부) |
| `as_chat_engine` | 대화 기억을 가진 답 | 같은 사서와 이어서 대화 |

- 답 만드는 방식(`ResponseSynthesizer`, `response_mode`)
  - `refine`: 조각 하나씩 읽으며 답을 고쳐 나감 → 조각마다 LLM 1번(정확, 느림)
  - `compact`(기본): 조각을 먼저 합쳐 넣음 → LLM 호출이 적음
  - `tree_summarize`: 조각별 요약 → 요약들을 다시 요약(나무 모양)
- 평가(Evaluation): **LLM이 채점관**(LLM-as-a-judge)
  - `FaithfulnessEvaluator`: 답이 찾은 자료에 **근거**하나 (지어낸 것 = 환각 없나)
  - `AnswerRelevancyEvaluator`: 답이 **질문에 맞나**
  - `CorrectnessEvaluator`: 답이 **맞나**
- 관찰(Observability): LlamaTrace(Arize Phoenix)로 단계별 기록 → smolagents 때 본 Langfuse·OpenTelemetry와 같은 역할. ⚠️ 원문은 API 키를 코드에 적지만 우리 규칙은 `.env`
- 원문 밖·짧게: `await pipeline.arun(...)`은 소개에서 본 **async**(비동기). Jupyter에선 그대로 되지만 `.py` 파일에선 `asyncio.run(...)`으로 감싸야 함 / `chunk_size=25`(토큰)는 시연용이라 아주 작음
- smolagents와 다른 점: 2.1에선 검색기·분할기를 LangChain에서 빌려 와 **도구로 직접 감쌌음**. LlamaIndex는 불러오기~저장~답 쓰기~평가가 **전부 본체 부품**이고, `QueryEngine`은 **답까지 써서** 돌려줌 → 다음 섹션(Tools)에서 이걸 도구로 감쌈
- 내 말로:

### 12. Using Tools in LlamaIndex — 2026-11-26 읽음 (이론만)

> 원문: [Using Tools in LlamaIndex](https://huggingface.co/learn/agents-course/unit2/llama-index/tools). 실습 없음

- 출발점(원문): 도구는 **이름·설명이 분명해야** 성능이 좋음 (Unit 1 Tools, 2.1의 5번 "설명서를 잘 써야"와 같은 말)
- 도구 4종류 ↔ smolagents

| LlamaIndex | 하는 일 | smolagents에선 |
|---|---|---|
| `FunctionTool` | 파이썬 함수 → 도구. 함수 모양(입력·docstring)을 자동으로 읽음, `name`·`description`은 덮어쓸 수 있음 | `@tool` (5번) |
| `QueryEngineTool` | 11번의 `QueryEngine` → 도구 = **Agentic RAG** | `Tool`을 상속해 검색기를 직접 감쌈 (6번) |
| `ToolSpec` | 한 서비스용 **도구 묶음**(예: `GmailToolSpec` → 메일 검색·초안·보내기…). `to_tool_list()`로 도구 리스트로 풀기. **MCP**도 `McpToolSpec`으로 | `ToolCollection` (Hub 컬렉션·MCP 서버) (5번) |
| Utility Tools | 다른 도구가 **데이터를 너무 많이** 돌려줄 때 정리 | 이런 기본 부품 없음 (7번에서 `VisitWebpageTool` 40000자 > `num_ctx` 문제를 글자 수 자르기로 해결) |

- `tool.call("New York")`: 에이전트 없이 도구를 **직접 불러 시험** (smolagents도 도구를 함수처럼 바로 부를 수 있었음)
- "에이전트도 query engine 위에 만들어지니 **다른 에이전트도 도구로** 쓸 수 있다" → 2.1 7번 Multi-Agent의 "툴 자리에 에이전트"와 같은 생각
- Utility Tools 두 개
  - `OnDemandToolLoader`: 데이터 로더(`BaseReader`, 예: 위키 읽기)를 도구로. 도구 **한 번 호출 안에서** 불러오기 → index 만들기 → 질문해서 **관련 부분만** 돌려줌
  - `LoadAndSearchToolSpec`: 아무 도구나 받아서 **두 도구로 쪼갬** — ① load 도구: 원래 도구를 부르고 결과를 LLM에 주지 않고 **index에 넣음** ② search 도구: 질문으로 그 index에서 **필요한 조각만** 찾음
  - 공통 아이디어: 큰 결과를 통째로 LLM에 주지 말고 **그 자리에서 작은 RAG**를 만들어 필요한 것만 → 입력창 넘침·토큰 낭비 방지
- 원문 밖·짧게: `QueryEngineTool` 예시는 `import chromadb`가 빠짐 / MCP 예시의 `get_agent`·`Context`는 다음 섹션(Agents)에서 나오는 것 / Gmail 도구는 구글 계정 인증이 따로 필요
- 한 줄: 도구 만드는 법은 smolagents와 거의 같고(함수 → 도구, 묶음, MCP), **새로운 건 `QueryEngineTool`(RAG가 바로 도구)과 Utility Tools(큰 결과를 RAG로 줄이기)**
- 내 말로:

#### 2.2 중간 정리 (2026-11-26, 9~12번 + Quick Quiz 1 완료)

| # | 섹션 | 한 줄 |
|---|---|---|
| 9 | Introduction | LlamaIndex = **"내 데이터 위에서"** 도는 에이전트용 도구 상자(원래 RAG 전문). 4부분: Components · Tools · Agents · **Workflows**(smolagents에 없음) |
| 10 | LlamaHub | 부품 가게. 이름 규칙 `llama-index-{종류}-{이름}` → import도 같은 모양. 본체 + 부품을 따로 설치 |
| 11 | Components | RAG를 부품으로 조립: 불러오기(`Document`) → 자르기(`Node`) → 임베딩 → 저장(Chroma) → `VectorStoreIndex` → **`QueryEngine`(답까지 씀)** → 평가(LLM 채점) |
| 12 | Tools | `FunctionTool`(=`@tool`) · **`QueryEngineTool`(RAG를 한 줄로 도구로)** · `ToolSpec`(도구 묶음, MCP) · **Utility Tools**(큰 결과를 그 자리에서 RAG로 줄임) |

- 꿰는 한 줄: 2.2 지금까지는 **RAG를 부품으로 만들고(11) → 그걸 도구로 감싸는(12)** 이야기. smolagents에선 손으로 하던 일이 LlamaIndex에선 준비된 부품
- smolagents와 같은 것: 모델 연결 · 도구 = 설명서가 중요 · 도구 묶음·MCP · 에이전트도 도구로
- smolagents와 다른 것: 부품을 따로 설치(LlamaHub) · RAG 부품이 본체에 다 있음 · `QueryEngine`이 답까지 씀 · 큰 결과를 RAG로 줄이는 도구 · (아직 안 본) Workflows
- 남은 2.2: ~~Agents → Workflows → Quiz 2~~(2026-11-29 완료) → **Conclusion**

| # | 섹션 (2026-11-29 추가) | 한 줄 |
|---|---|---|
| 13 | Agents | 3종류(`FunctionAgent` = 도구 호출 API / `ReActAgent` = 글로 쓰는 ReAct / Custom). 기본은 기억 없음 → `Context` 상자로 기억. RAG 에이전트 = `QueryEngineTool`. 멀티 에이전트는 **handoff(전화 돌려주기)** |
| 14 | Workflows | **쪽지(Event)를 주고받는 담당자(Step)들의 순서도**. 타입 표시가 배선, `\|`로 갈림길·반복, `Context`가 공유 칠판. `AgentWorkflow` = 다음 담당을 LLM이 handoff로 정하는 자동 Workflow |

- 2.2 전체를 꿰는 한 줄: RAG 부품(11) → 도구(12) → 에이전트(13) → **순서도로 묶기(14)**. 14번 Workflow가 2.3 LangGraph(노드 ≈ Step, 엣지 ≈ Event 연결, 상태 ≈ Context)로 이어짐

### 13. Using Agents in LlamaIndex — 2026-11-29 읽음 (이론만)

> 원문: [Using Agents in LlamaIndex](https://huggingface.co/learn/agents-course/unit2/llama-index/agents). 실습 없음

- 에이전트 3종류(원문) ↔ 지금까지 배운 것

| LlamaIndex | 하는 일 | 이미 본 것 |
|---|---|---|
| `FunctionAgent` (Function Calling Agent) | 모델의 **도구 호출 기능(API)** 으로 도구를 부름. 프롬프트로 형식을 가르칠 필요 없음 | smolagents `ToolCallingAgent` (4번) |
| `ReActAgent` | `Thought: / Action: / Observation:` 을 **글로** 쓰게 하고 그 글을 읽어서 도구 실행. 채팅·글 완성만 되면 **아무 LLM**이나 됨, 말이 길지만 이유가 보임 | Unit 1 Dummy Agent(글을 파싱해서 도구 실행) · ReAct |
| Advanced Custom Agents (`BaseWorkflowAgent`) | 더 복잡한 방식을 직접 짜는 에이전트 | (원문도 링크만) |

- 만들기: `AgentWorkflow.from_tools_or_functions([도구들], llm=llm)` → 모델이 도구 호출 API를 지원하면 FunctionAgent, 아니면 ReAct 방식을 **자동으로** 고름. 그냥 함수를 넣어도 `FunctionTool`로 감싸 줌
- **기본은 stateless(기억 없음)**: `run()`마다 새로 시작 → 기억하려면 `ctx = Context(agent)`를 만들어 `run(..., ctx=ctx)`로 계속 넘김 (예: "My name is Bob" → "What was my name?")
  - smolagents에선 `agent.run(..., reset=False)`로 앞 기억을 이어 씀 → 같은 일, 방법만 다름. LlamaIndex는 기억을 **에이전트 밖의 상자(Context)** 에 둬서, 상자를 바꾸면 대화를 따로 여러 개 돌릴 수 있음
- `await agent.run(...)`: LlamaIndex 에이전트는 **async**(9번·11번에서 본 비동기). Jupyter에선 그대로, `.py`에선 `asyncio.run(...)`
- **Agentic RAG**: 12번의 `QueryEngineTool`(이름·설명 필수)을 에이전트에 줌 → 에이전트가 **검색할지, 몇 번 할지, 다른 도구를 쓸지** 스스로 정함 (그냥 RAG는 질문마다 무조건 한 번 검색 → 답). 2.1의 6번과 같은 생각
  - `return_direct=False`: 도구 결과를 에이전트가 한 번 더 보고 답을 씀. `True`면 도구 결과가 **그대로 최종 답**
- **Multi-agent**: `AgentWorkflow(agents=[...], root_agent="calculator")` — 각 에이전트에 `name`·`description`, 처음엔 `root_agent`가 받음, **말하는 에이전트는 한 번에 하나**, 필요하면 다른 에이전트에게 **handoff(넘기기)**
  - smolagents 7번과 다른 점: smolagents = **팀장이 팀원을 도구처럼 부르고 보고서를 받아** 팀장이 마무리 / LlamaIndex handoff = **전화 돌려주기**처럼 대화 주도권이 넘어가서 넘겨받은 에이전트가 직접 답
  - 원문: LlamaIndex도 "에이전트를 다른 에이전트의 **도구로**" 쓸 수 있음 → 이건 smolagents 방식
  - 목적은 같음: 에이전트마다 **맡은 범위를 좁혀서** 정확도를 올림

| 하는 일 | smolagents | LlamaIndex |
|---|---|---|
| 에이전트 만들기 | `CodeAgent(tools=..., model=...)` | `AgentWorkflow.from_tools_or_functions(...)` / `FunctionAgent` / `ReActAgent` |
| 실행 | `agent.run("...")` | `await agent.run("...")` (async) |
| 앞 대화 기억 | `run(..., reset=False)` | `Context(agent)`를 `ctx=`로 넘김 |
| RAG 도구 | `Tool` 상속으로 검색기를 직접 감쌈 | `QueryEngineTool.from_defaults(...)` |
| 여러 에이전트 | 팀장 + `managed_agents` (보고서 받기) | `AgentWorkflow(agents=..., root_agent=...)` (handoff) 또는 에이전트를 도구로 |
| 코드로 행동 | `CodeAgent`가 기본 | 원문 3종류엔 없음 (함수 호출 또는 ReAct 글) |

- 원문 밖·짧게: `QueryEngineTool`의 `name="name"`, `description="a specific description"`은 자리 표시용 → 실제로는 무엇을 찾는 도구인지 구체적으로 써야 함(12번 "설명서") / 계산기 에이전트에 `tools=[add, subtract]`처럼 함수를 바로 넣어도 됨
- 한 줄: 에이전트 부분은 smolagents와 거의 같고, **새로운 건 기억을 Context 상자로 따로 들고 다니기 · async · handoff 방식 멀티 에이전트**
- 내 말로:

### 14. Creating Agentic Workflows in LlamaIndex — 2026-11-29 읽음 (이론만)

> 원문: [Creating agentic workflows in LlamaIndex](https://huggingface.co/learn/agents-course/unit2/llama-index/workflows). 실습 없음. 코드 동작은 클라우드에서 `llama-index-core` 0.14.26으로 확인(2026-11-29)

- Workflow = 코드를 **Step(단계)** 으로 나누고, Step끼리 **Event(쪽지)** 를 주고받으며 이어지는 구조
  - 비유: 식당 주방. 주문서(`StartEvent`)가 들어오면 손질 담당이 받고 → "손질 끝" 쪽지 → 조리 담당이 받고 → 완성 접시(`StopEvent`)가 나감. 담당자는 **자기 종류의 쪽지만** 받음
- 원문 장점 5개: 단계별로 정리된 코드 · 이벤트 기반 흐름 · 단계 사이 **타입 안전**(쪽지 양식이 정해짐) · 상태 관리 기본 제공 · 단순~복잡한 에이전트 상호작용 지원
- 핵심 위치: **에이전트의 자율성과 흐름 통제 사이 균형** — 큰 순서는 사람이 정하고, 필요한 Step 안에서만 LLM·에이전트를 씀

| | 순서를 누가 정하나 | 예 |
|---|---|---|
| 에이전트 (smolagents · 13번) | LLM이 매번 | "알아서 찾아보고 계산해" |
| Workflow | **사람이 미리** (Step 안에서 LLM을 써도 됨) | "검색 → 답 쓰기 → 검사, 실패하면 다시 검색" |

- 기본 문법
  - `class 이름(Workflow)` + 메서드에 `@step`
  - **타입 표시가 배선**: `ev: A` = "A 쪽지를 받으면 실행", `-> B` = "B 쪽지를 내놓음". 보통 파이썬에선 타입 표시는 메모일 뿐인데, LlamaIndex는 이걸 **읽어서 Step을 연결**함
  - `StartEvent` = 시작 쪽지. `w.run(query="...")`처럼 넣은 값이 `ev.query`로 들어감 (원문 밖·확인함) / `StopEvent(result=...)` = 끝 쪽지, `result`가 `run()`의 결과
  - 내 쪽지 만들기: `class ProcessingEvent(Event): intermediate_result: str` → 칸 이름·종류가 정해진 양식. 숫자를 넣으면 에러(확인함)
  - `Workflow(timeout=10, verbose=False)`: `timeout` = 몇 초 넘으면 중단(기본 45초, 확인함), `verbose=True` = 어느 Step이 어떤 쪽지로 시작·끝났는지 출력
  - 잘못 연결하면 **실행 전에** 에러 (예: `StopEvent`를 내는 Step이 없으면 `WorkflowConfigurationError`, 확인함)
- 반복·갈림길: `|` = "또는"
  - 갈림길: `-> ProcessingEvent | LoopEvent` → 상황에 따라 다른 쪽지를 내면 다른 Step이 받음
  - 반복: `ev: StartEvent | LoopEvent` + `-> ... | LoopEvent` → 자기가 낸 쪽지를 자기가 다시 받음 = 루프 (원문 예: 50% 확률로 "Bad thing happened" → 다시 step_one)
  - 원문은 join(합류: 여러 쪽지를 다 모은 뒤 실행)도 된다고만 말함, 예시 없음
- 그리기: `draw_all_possible_flows(w, "flow.html")` (`llama-index-utils-workflow`) → 가능한 모든 흐름을 HTML 그림으로
- 상태(State): Step에 `ctx: Context` 칸 추가 → `await ctx.store.set("키", 값)` / `await ctx.store.get("키")` → **모든 Step이 같이 보는 공유 칠판**. 쪽지는 바로 다음 Step에만 가지만 칠판은 어디서든 봄
  - 13번에서 대화 기억을 담던 그 `Context`와 같은 것 (에이전트도 사실 Workflow 위에서 돎)
- `AgentWorkflow` = Workflow를 직접 짜는 대신 **에이전트 여러 개를 handoff로 엮은 Workflow를 자동으로** 만들어 줌 (13번에서 본 것)
  - 질문은 먼저 `root_agent`에게 → 각 에이전트는 ① 자기 도구로 처리 ② 더 맞는 에이전트에게 넘기기 ③ 사용자에게 답
  - 원문 예: 곱셈 담당이 root인데 "5 더하기 3?" → 덧셈 담당에게 넘김
  - import는 `llama_index.core.agent.workflow`에서
- 에이전트 도구가 상태를 바꾸기: `initial_state={"num_fn_calls": 0}` → `ctx.store`의 `"state"` 키에 저장. 도구 함수 첫 칸에 `ctx: Context`를 두면 거기서 읽고 고침
  - `ctx` 칸은 LLM이 보는 도구 설명서에서 **빠짐**(LLM은 `a`, `b`만 봄, 확인함) → 프레임워크가 알아서 넣어 줌
  - `state_prompt="Current state: {state}. User message: {msg}"` → 사용자 메시지마다 현재 상태를 앞에 붙여 LLM에게 보여 줌
  - 실행 뒤 `await ctx.store.get("state")`로 꺼내 봄 (원문 예에선 덧셈 한 번 → 1이 나올 것)
- 원문 밖·짧게: RAG를 Workflow로 짜면 `StartEvent(질문)` → 검색 Step → `RetrievedEvent(조각)` → 답 쓰기 Step → `StopEvent(답)`, "쓸 만한 조각이 없으면 검색어 바꿔 다시"를 루프로 / GPT·Gemini 교차 검증도 "둘에게 묻기 → 비교 → 다르면 다시"라 Workflow 모양 (2.3 LangGraph와 같은 생각)
- 한 줄: Workflow = **쪽지(Event)를 주고받는 담당자(Step)들의 순서도**. 타입 표시가 배선이고, `|`로 갈림길·반복, `Context`가 공유 칠판
- 내 말로:
- **2.2 Conclusion** (2026-12-01): 축하 + "LlamaIndex 기초와 나만의 에이전트 Workflow를 만들 수 있고, 관심 있는 일에 맞는 검색 엔진을 만들 수 있다" → 다음은 LangGraph. 새 내용 없음 → **2.2 끝**

### 15. Introduction to LangGraph · What is LangGraph? — 2026-12-01 읽음

> 원문: [Introduction](https://huggingface.co/learn/agents-course/unit2/langgraph/introduction) · [What is LangGraph, and when to use it?](https://huggingface.co/learn/agents-course/unit2/langgraph/when_to_use_langgraph). 두 페이지 모두 코드 없음

- LangGraph = LangChain 회사가 만든, **LLM이 들어간 앱의 흐름(control flow)을 관리**하는 프레임워크. 원문: "에이전트의 흐름을 내가 통제하게 해 주는, 실제 서비스(production)용 프레임워크"
- 2.3 목차: What is LangGraph → Building Blocks → 메일 분류 Alfred → 문서 분석 Alfred → Quiz
- ⚠️ 원문 경고: 이 섹션 예제는 **강한 LLM/VLM이 필요**, 저자들은 GPT-4o API로 돌림(LangGraph와 호환이 제일 좋아서) → 로컬 `qwen3.5:9b`로 하면 그대로 안 될 수 있음
- 더 깊게는 무료 [LangChain Academy "Introduction to LangGraph"](https://academy.langchain.com/courses/intro-to-langgraph) (원문이 추천, 선택)

**LangGraph vs LangChain**
- LangChain = 모델·검색·도구 호출을 **같은 방식으로 부르게 해 주는 부품 모음**(표준 인터페이스)
- LangGraph = 그 부품들을 **어떤 순서로 돌릴지** 짜는 틀. LangChain 부품을 써도 되고 안 써도 됨. 따로 설치하는 별개 패키지지만, 인터넷 자료는 대부분 둘을 같이 씀

**언제 쓰나: 통제(Control) vs 자유(Freedom)**

| | 자유 쪽 | 통제 쪽 |
|---|---|---|
| 대표 | smolagents `CodeAgent` (한 번에 도구 여러 개, 도구를 직접 만들기도) | **LangGraph** |
| 장점 | 예상 못 한 문제도 창의적으로 처리 | 동작이 **예측 가능**, 안전장치(guardrail)를 유지 |
| 단점 | 예측·통제가 어려움 (JSON 에이전트보다도) | 미리 안 그린 길로는 못 감 |

- 원문 한 줄 기준: **"사람이 각 행동의 결과를 보고 다음에 뭘 할지 흐름을 미리 설계할 수 있으면 → LangGraph"**
- LangGraph가 강한 경우 (원문 5개): 흐름을 명시적으로 통제해야 하는 여러 단계 추론 · 단계 사이에 **상태를 저장**해야 하는 앱 · **정해진 로직(if)과 AI를 섞는** 시스템 · **사람이 중간에 끼어드는(human-in-the-loop)** 흐름 · 여러 부품이 같이 도는 복잡한 구조
- 원문 예: 문서에 대해 답하는 비서. LLM은 글을 제일 잘 읽으니 표·차트는 먼저 글로 바꿔야 하고, **문서 종류에 따라 바꾸는 방법이 다름** → 갈림길. 한쪽 길은 도구 호출이 없어서 에이전트가 아님, 다른 쪽(엑셀 `xls`)은 pandas로 바꿔 다루는 코드가 필요 (그림은 못 봄, 세부 갈래 미확인)
  - 이 갈림길은 **결정적**(파일 종류로 정해짐). 갈림길을 **LLM 출력으로 정하면 비결정적**이 됨
- 저자 의견: "LangGraph가 지금 가장 실서비스에 맞는 에이전트 프레임워크"

**어떻게 동작하나: 방향 그래프(directed graph)**
- **노드(Node)** = 처리 한 단계 (LLM 부르기, 도구 쓰기, 결정하기)
- **엣지(Edge)** = 단계 사이에 **갈 수 있는 길**(화살표)
- **상태(State)** = 내가 모양을 정하는 데이터. 노드에서 노드로 넘어가며 유지되고, **다음 노드를 고를 때 상태를 보고 고름**
- 자세한 건 다음 페이지 Building Blocks

**그냥 파이썬 if-else로 짜면 안 되나?**
- 원문: "기술적으로는 맞다" — LangGraph 없이도 같은 앱을 만들 수 있음
- 그래도 복잡해지면 편한 기본 기능: 상태 관리 · **그림으로 보기**(visualization) · 실행 기록(logging, traces) · **사람 확인 끼우기**(human-in-the-loop) 등

**14번 LlamaIndex Workflow와 비교** (AI 정리·짧게, 문법은 다음 페이지에서 확인)

| LlamaIndex Workflow | LangGraph | 공통 생각 |
|---|---|---|
| Step (`@step`) | 노드 | 한 단계 = 함수 하나 |
| Event 타입으로 자동 연결 | 엣지(직접 그음) | 다음에 어디로 가나 |
| `ctx.store` 공유 칠판 | State | 단계들이 같이 보는 데이터 |

- 원문 밖·미리보기 (클라우드에서 `langgraph` 1.2.24로 확인, 2026-12-01): 문서 비서 갈림길을 LLM 없이 가짜 노드로 그리면 `StateGraph(State)` → `add_node` 3개(`to_text` · `pandas_code` · `answer`) → `add_conditional_edges(START, route, {"excel": ..., "other": ...})`로 갈림길 → `add_edge`로 둘 다 `answer` → `END` → `compile()` → `invoke({"file": "sales.xls"})`. 노드 함수는 **상태를 받아 바꿀 칸만 돌려줌**. `get_graph().draw_mermaid()`로 그림 글자 출력. 자세한 문법은 Building Blocks에서
- 한 줄: LangGraph = **흐름을 사람이 그래프(노드·엣지·상태)로 그려 두고, LLM은 그 칸 안에서만 일하게 하는** 프레임워크. 자유보다 통제
- 내 말로:

### 16. Building Blocks of LangGraph — 2026-12-01 읽음

> 원문: [Building Blocks of LangGraph](https://huggingface.co/learn/agents-course/unit2/langgraph/building_blocks). 원문 코드는 클라우드에서 `langgraph` 1.2.24로 그대로 돌려 봄(2026-12-01)

- 앱은 **entrypoint(시작점)** 에서 출발 → 실행 상황에 따라 이 함수, 저 함수로 가다가 **END**에 닿으면 끝
- 부품 4개

| 부품 | 원문 | 코드 | 비유 |
|---|---|---|---|
| **State** | 앱을 흐르는 모든 정보. 가장 중심 개념. **내가 정의** → 결정에 필요한 데이터가 다 들어 있게 칸을 잘 짜야 함 | `class State(TypedDict): graph_state: str` | 공유 기록지의 **양식** |
| **Node** | 파이썬 함수. 상태를 받고 → 일을 하고 → **상태의 바뀐 부분만** 돌려줌 | `def node_1(state): return {"graph_state": ... + " I am"}` | 기록지를 받아 한 줄 쓰는 담당자 |
| **Edge** | 노드를 잇는 길. **Direct**(항상 A→B) / **Conditional**(현재 상태를 보고 다음 노드 고름) | `add_edge` / `add_conditional_edges` + 길 고르는 함수 | 화살표 / 갈림목 표지판 |
| **StateGraph** | 전체 흐름을 담는 **그릇** | `builder = StateGraph(State)` → `add_node` · `add_edge` → `compile()` | 노선도 판 |

- 노드 안에 들어갈 수 있는 것: LLM 호출 · 도구 호출 · 조건 판단 · 사람 입력
- `START` · `END`는 LangGraph가 미리 만들어 둔 특수 노드 (`from langgraph.graph import StateGraph, START, END`)
- 원문 예제 흐름: `START → node_1(" I am" 붙임) → decide_mood(50:50 동전) → node_2(" happy!") 또는 node_3(" sad!") → END`
  - `graph.invoke({"graph_state": "Hi, this is Lance."})` → `'Hi, this is Lance. I am sad!'` 또는 `... happy!` (두 번 돌려 둘 다 나옴, 확인함)
  - `decide_mood`는 **노드가 아니라 엣지에 붙은 함수**: 상태를 보고 **다음 노드 이름(글자)** 을 돌려줌. 원문은 실제로는 상태를 안 보고 `random`으로 정함(그래서 비결정적)
  - `-> Literal["node_2", "node_3"]` = "이 함수는 이 두 글자 중 하나만 돌려준다"는 타입 표시 → LangGraph가 이걸 읽고 **갈 수 있는 길을 앎**
- 순서: **틀 만들기**(`StateGraph(State)`) → **노드 등록**(`add_node("이름", 함수)`) → **길 긋기**(`add_edge`, `add_conditional_edges`) → **완성**(`compile()`) → **실행**(`invoke({처음 상태})`) / 그림은 `graph.get_graph().draw_mermaid_png()`
- 14번 LlamaIndex Workflow와 비교: Step ↔ 노드, **타입 표시로 자동 연결 ↔ `add_edge`로 직접 긋기**, `ctx.store` ↔ State(노드에 매번 통째로 들어옴), `StopEvent` ↔ `END`
- 원문 밖·확인함(짧게)
  - 노드가 안 돌려준 칸은 **그대로 유지**됨 (`{"a": "changed"}`만 돌려줘도 `b`는 남음)
  - `Literal`을 빼도 실행은 되지만 **그림이 틀림**(node_1 → END로만 그려지고 node_2·3이 떨어져 나옴) → 그림용으로 꼭 붙이기
  - 갈림 함수가 없는 노드 이름을 돌려주면 에러 없이 경고만 찍고 그냥 끝남 → 이름 오타 주의
  - `draw_mermaid_png()`는 기본으로 인터넷(mermaid.ink)에 그림을 맡겨 그림 → 인터넷 필요
- 다음: 메일 분류 Alfred (메일 받기 → 스팸 분류 → 진짜면 답장 초안)
- 한 줄: **State(양식)를 정하고, Node(함수)를 등록하고, Edge(길)를 그은 뒤 compile → invoke**
- 내 말로:

### 17. Building Your First LangGraph — 메일 분류 Alfred — 2026-12-01 읽음

> 원문: [Building Your First LangGraph](https://huggingface.co/learn/agents-course/unit2/langgraph/first_graph). 실습: `code/first_langgraph_ollama.ipynb` (원문 `ChatOpenAI` → `ChatOllama` 한 줄만 바꿈, 클라우드에서 가짜 Ollama 서버로 끝까지 실행 확인, 데스크탑 대기)

- 할 일 4개: 메일 읽기 → 스팸/진짜 분류 → 진짜면 답장 초안 → 주인(Mr. Wayne = 코드에선 Mr. Hugg)에게 알림(`print`만)
- 원문: **도구가 없으니 엄밀히는 에이전트가 아님** → 목적은 에이전트보다 LangGraph 사용법 익히기 (LLM이 판단하는 Workflow)
- 흐름: `START → read_email → classify_email ─spam→ handle_spam → END` / `─legitimate→ draft_response → notify_mr_hugg → END`
- **State `EmailState` 6칸**: `email`(보낸 사람·제목·본문) · `email_category` · `spam_reason` · `is_spam` · `email_draft` · `messages`(LLM과 주고받은 글 기록). `Optional` = 처음엔 `None`이다가 노드가 채움. 팁: 필요한 건 다 담되 부풀리지 말 것
- **노드 5개**: LLM을 부르는 건 `classify_email`(판정)·`draft_response`(초안) 2개뿐, 나머지 3개는 `print`만 하고 `{}` 돌려줌
  - `classify_email`의 결과 뽑기는 **글자 찾기**: 답에 `"spam"`이 있고 `"not spam"`이 없으면 스팸, `"reason:"` 뒤가 이유, 카테고리 단어 중 처음 나오는 것. 원문 주석도 "실제 앱이면 더 튼튼하게"
  - LLM은 LangChain `HumanMessage` + `model.invoke(messages)` → `.content`
- **갈림**: `route_email`이 `is_spam`을 보고 **이름표**(`"spam"`/`"legitimate"`)를 돌려줌 → `add_conditional_edges("classify_email", route_email, {"spam": "handle_spam", "legitimate": "draft_response"})`의 **사전(path map)** 이 이름표 → 노드로 바꿈. 이름표는 사전 열쇠 중 하나여야 함 (16번은 노드 이름을 바로 돌려주고 `Literal`로 갈 곳을 알림)
- `END`가 두 군데 = 끝나는 곳이 여러 개여도 됨 (terminal states)
- 실행: `compiled_graph.invoke({"email": ..., 나머지 None, "messages": []})` → 마지막 기록지 전체가 돌아옴
- **Langfuse** (원문 6단계): observability 도구. `invoke(..., config={"callbacks": [langfuse_handler]})` 한 칸 더하면 노드 순서·프롬프트·시간이 웹에 기록됨. 계정·키 필요 → 노트북에선 선택, 키는 `.env`. 원문 Langfuse 칸의 `"draft_response": None`은 `"email_draft"` 오타
- 핵심 정리(원문): State 관리 · LLM 부르는 노드 · 조건부 갈림 · `END`로 끝 표시
- 원문 밖·확인함(짧게)
  - 글자 찾기 함정: `"no signs of spam"` · `"not a spam email"` · `"Is it spam? No."` → 전부 **스팸으로 판정**됨 → 고치는 법: `model.with_structured_output(SpamCheck)`(pydantic 양식) = LLM이 JSON 양식으로만 답 → `is_spam`을 바로 받음. **판정 노드만 바꿔 끼우면** 나머지 그래프는 그대로
  - `ChatOllama(..., reasoning=False)` → Ollama에 `think: false`로 전달, `with_structured_output` → Ollama `format`에 JSON 양식으로 전달 (가짜 서버 요청 기록으로 확인)
  - `graph.stream(..., stream_mode="updates")` = 노드가 끝날 때마다 바꾼 칸을 보여 줌 → 계정 없는 간이 실행 기록
  - `draw_mermaid_png()`는 mermaid.ink 인터넷 필요 → 안 되면 `draw_mermaid()` 글자 그림
- 다음 섹션 예고(원문): 사람 개입(human-in-the-loop)과 여러 조건에 따른 더 복잡한 갈림
- 한 줄: **흐름은 사람이 그래프로, 판단(판정·초안)은 LLM이.** 노드 하나만 갈아 끼우기 쉬운 게 그래프의 장점
- 내 말로 (2026-12-01): 메일이 들어오면 Alfred가 읽고, 스팸이면 버리고 아니면 답장 초안까지 써 주는 Workflow를 LangGraph로 만든 것. 먼저 가방(State)에 뭘 들고 다닐지 6칸(메일, 카테고리, 스팸 여부, 스팸 이유, 답장 초안, LLM과 주고받은 messages)을 정하고, 노드를 붙이고 그 중간에 LLM을 끼워 넣고, 스팸/아님으로 보낼 라우팅 로직을 정한 뒤 StateGraph로 엣지를 그렸다. Langfuse는 무슨 느낌인지 알 것 같아서 안 함. 한마디로 **코드를 짜고, 그 코드 사이사이에 LLM을 넣어 쓴 것** — 흐름은 코드, if-else로 하기 힘든 부분(분류·답장)은 LLM
  - AI 보충: ① `read_email`은 LLM 없이 `print`만, 메일을 실제로 "읽고 판단"하는 건 `classify_email`의 LLM ② `route_email`은 스스로 판단하지 않고 LLM이 채운 `is_spam` 칸만 봄 ③ LLM은 "거의 안 쓴" 게 아니라 **코드로 하기 어려운 두 일(자유로운 글을 보고 스팸 판단, 답장 쓰기)** 을 맡음. 오히려 원문의 약한 곳은 LLM 답에서 결과를 뽑는 **글자 찾기(if 코드)** 쪽 (노트북 7단계) ④ `messages`는 나중에 확인하려는 대화 기록, Langfuse는 그 기록(노드 순서·프롬프트·답·시간)을 웹으로 보는 것

### 18. Document Analysis Graph — 문서 분석 Alfred — 2026-12-01 읽음

> 원문: [Document Analysis Graph](https://huggingface.co/learn/agents-course/unit2/langgraph/document_analysis_agent). 원문 그림 2장은 못 봄(클라우드에서 이미지 주소 막힘). 그래프 동작은 클라우드에서 `langgraph` 1.2.24 + 가짜 LLM으로 확인(2026-12-01)

- 이야기: Wayne이 두고 간 **훈련·식단 메모 사진** → Alfred가 읽고 내일 메뉴·장보기 목록 만들기
- 할 수 있는 일 5개: 이미지 문서 처리 · **VLM으로 글자 뽑기** · 필요하면 계산(평범한 도구 예시) · 내용 분석·요약 · 문서 관련 지시 수행
- **17번과 가장 큰 차이: 이번엔 진짜 에이전트** — 도구가 있고, **도구를 쓸지·언제 끝낼지 LLM이 정함**(17번은 길을 코드가 정하고 도구 없음)

**State `AgentState` — 새 개념: 칸에 "합치는 규칙" 붙이기**
- `input_file: Optional[str]` = 이미지 파일 경로 / `messages: Annotated[list[AnyMessage], add_messages]`
- `Annotated[종류, 규칙]` = 칸 종류에 **덧붙이는 규칙**을 다는 문법. `add_messages` = 노드가 돌려준 메시지를 **덮어쓰지 말고 뒤에 붙여라**
  - 확인함: 규칙 없으면 `["첫 번째"]` + 노드가 `["두 번째"]` 돌려줌 → `["두 번째"]`(덮어씀) / `add_messages` 있으면 → `["첫 번째", "두 번째"]`(붙임)
  - 17번은 `state.get("messages", []) + [...]`로 **손으로** 붙였음 → 이번엔 규칙이 알아서
  - `AnyMessage` = LangChain 메시지 아무 종류(Human · AI · System · Tool)
- 원문 정리 4번 "이전 대화를 계속 앎"이 이 `add_messages` 덕분

**도구 2개**
- `extract_text(img_path)`: 이미지 파일 → **base64**(그림 파일을 글자로 바꾼 것) → `HumanMessage`에 글("글자만 뽑아, 설명 없이") + 그림(`image_url`, `data:image/png;base64,...`)을 같이 넣어 **VLM(`gpt-4o`)에게** → 뽑힌 글 돌려줌. 에러가 나면 `try/except`로 잡아 `""` 돌려줌(원문: "집사는 에러를 우아하게")
  - = **도구 안에서 또 다른 LLM(VLM)을 부르는 도구**. 2.1 8번 Vision에서 그림을 넣던 방식과 같은 생각
- `divide(a, b)`: 나누기 (평범한 도구 예시)
- `llm.bind_tools(tools, parallel_tool_calls=False)` = LLM에게 **도구 설명서를 붙여 줌**(함수 이름·docstring·인자 타입으로 자동 생성) + 한 번에 도구 하나만 부르게
  - 확인함: `ChatOllama.bind_tools`에는 `parallel_tool_calls` 칸이 따로 없음(Ollama로 바꾸면 빼야 할 수 있음, 미검증)

**노드 2개**
- `assistant`: system 메시지("너는 Wayne과 Batman을 모시는 집사 Alfred, 이 도구들로 문서 분석·계산 가능, 지금 열린 이미지는 {input_file}") + 지금까지 messages → `llm_with_tools.invoke` → 답을 messages에 **붙임**
  - 도구 설명을 system 메시지에 **글로 한 번 더** 적어 줌(`bind_tools`가 이미 주지만 원문은 중복으로 넣음) · **파일 경로를 system 메시지로 알려 줘야** LLM이 `extract_text(img_path=...)`에 넣을 수 있음
- `tools` = `ToolNode(tools)`: LangGraph가 **미리 만들어 둔 노드**. 마지막 AI 메시지의 도구 호출을 실제로 실행 → 결과를 `ToolMessage`로 붙임

**엣지 = ReAct 루프를 그래프로 그림**
- `START → assistant` → `tools_condition`(미리 만든 갈림 함수) → 마지막 AI 메시지에 **도구 호출이 있으면 `tools`**, 없으면 `END` → `tools → assistant`(다시 돌아감 = **루프**)
- 확인함: `tools_condition`은 `"tools"` 또는 `"__end__"`를 돌려줌 / `get_graph(xray=True)` 그림에 `tools` 칸 안 도구 이름도 보임
- ReAct = Reason(생각) → Act(도구) → Observe(결과 보기) → 반복. Unit 1의 Thought-Action-Observation, 2.1 `ToolCallingAgent`가 안에서 하던 걸 **눈에 보이는 그래프 2칸 + 화살표 3개로** 그린 것

**실행 예**
- 계산: `Divide 6790 by 5` → AI가 `divide(a=6790, b=5)` 호출 → Tool `1358.0` → AI "결과는 1358.0" (확인함: 가짜 LLM으로 똑같은 4개 메시지, `pretty_print()` 모양 동일. LLM은 2번 불림)
- 문서: "메모대로라면 저녁 메뉴 장보기 목록은?" + `input_file="Batman_training_and_meals.png"` → `extract_text` 호출 → 뽑힌 글 → 장보기 목록(풀 먹인 소 등심, 유기농 시금치, 피키요 고추, 감자, 피시 오일)

**원문 핵심 정리 4개**: 문서 일에 맞는 **분명한 도구** · 도구 호출 사이 맥락을 잡는 **튼튼한 State** · **도구 실패 대비(에러 처리)** · 이전 대화 기억(`add_messages`)

- 원문 밖·확인함(짧게): `ToolNode` 기본값은 **인자를 잘못 준 에러**(`a="abc"`)만 메시지로 바꿔 LLM에게 돌려주고, **도구 안에서 난 에러**(`divide(1, 0)`)는 그래프를 멈춤 → 그래서 `extract_text`처럼 도구 안에서 `try/except`가 필요
- 17번 vs 18번

| | 17 메일 분류 | 18 문서 분석 |
|---|---|---|
| 에이전트? | ❌ (도구 없음) | ✅ (도구 + LLM이 루프 결정) |
| 길을 정하는 것 | 내가 만든 `route_email` | 미리 만든 `tools_condition` (LLM이 도구를 불렀나) |
| 노드 | 5개, 일렬 + 갈림 | 2개, **루프** |
| messages 붙이기 | 손으로 `+` | `add_messages` 규칙 |

- 한 줄: **ReAct 에이전트 = `assistant` ↔ `tools` 두 칸 루프**. LangGraph에선 smolagents가 숨겨 두던 루프를 내가 직접 그린다
- 내 말로 (2026-12-01): 2.1에서 배운 걸 LangGraph로 다시 한 것. 에이전트가 직접 도구를 골라 일하고 END까지 가는 것, 즉 ReAct(Thought-Action-Observation) 사이클의 반복을 **그래프로 표현**해 본 것
  - AI 보충: 맞음, 이 페이지 내용 자체는 그게 전부(원문도 "LangGraph로 만든 간단한 에이전트"). 더 깊은 의미는 **루프가 라이브러리 안에 숨어 있지 않고 내 그래프 위에 있다**는 것 → ① 루프 중간에 칸을 끼울 수 있음(예: 도구 실행 전 사람 승인, 도구 결과 검사) ② ReAct 루프를 큰 Workflow의 **한 부분**으로 넣을 수 있음(예: 메일 분류는 정해진 길, 어려운 메일만 에이전트 루프로) = 자유를 줄 곳만 골라 주기 ③ State에 메시지 말고 다른 칸(`input_file`)도 같이 들고 다님 (①②는 원문 밖, 원문은 "사람 개입은 다음에"라고만 함) / 작은 차이: 이번 루프는 2.1 `CodeAgent`가 아니라 **`ToolCallingAgent`(JSON 도구 호출)** 쪽과 같음

## 유닛 2 한 페이지 요약

<!-- 유닛 끝나고 "프레임워크 3개를 언제 무엇을 쓰나"를 친구에게 3분 안에 설명한다고 생각하고 쓴다 -->

> 2026-12-01 작성. 사용자 말로 정리한 것 + AI가 표로 다듬음

**내 말로**: 유닛 2는 결국 **AI 에이전트를 만드는 3가지 다른 방법**을 본 것. 첫 번째 smolagents에서는 AI가 어떻게 움직이는지 ReAct 사이클, TAO 같은 걸 바탕으로 봤고, 다른 한편으로는 **워크플로우를 사람이 직접 만들 수도** 있었다. 워크플로우를 만들어서 AI의 움직임·흐름을 우리가 조절할 수 있다는 것까지 했다. 두 번째(LlamaIndex)는 상대적으로 덜 중요했고, 세 번째가 LangGraph

**공통 바탕 (Unit 1)**: 에이전트 = LLM + 도구 + 루프(Thought → Action → Observation 반복). 프레임워크 3개 모두 이 위에 있음. 다른 건 **"흐름을 누가 정하나"**

| | 2.1 smolagents | 2.2 LlamaIndex | 2.3 LangGraph |
|---|---|---|---|
| 한 줄 | LLM에게 맡기는 **자유** | **내 데이터(문서) 붙이기** + Workflow | 흐름을 그래프로 그리는 **통제** |
| 루프 | 라이브러리 안에 숨어 있음 (`agent.run()`) | 에이전트는 숨어 있음 / Workflow는 Step·Event로 직접 | `assistant` ↔ `tools`를 **내 그래프 위에** 그림 |
| 대표 기능 | `CodeAgent`(코드로 행동), 도구, RAG, 팀장-팀원, Vision | RAG 부품(인덱스·QueryEngine·LlamaHub), handoff, **Workflow**(쪽지 주고받는 담당자) | State · Node · Edge, 갈림(`add_conditional_edges`), `add_messages`, human-in-the-loop |
| 이럴 때 | 열린 문제, 빨리 만들어 보기 ("알아서 조사해 줘") | 내 문서가 많고 검색이 중심일 때 | 순서가 정해진 일, 사람 확인·실서비스 ("분류 → 초안 → 승인") |
| 내가 한 것 | 데스크탑 실습(CodeAgent), 노트북 여러 개 | 이론만 (실습 없음) | 원문 코드 클라우드 확인 + 메일 분류 노트북 |

**핵심 생각 3개**
1. **자유 vs 통제**: 에이전트(LLM이 순서를 정함) ↔ 워크플로우(사람이 순서를 정함). 2.2 Workflow와 2.3 LangGraph는 "사람이 순서도를 그리고 LLM은 그 칸 안에서 일한다"는 같은 생각
2. **둘을 섞을 수 있다**: 큰 흐름은 사람이 그리고, 자유가 필요한 칸에만 에이전트 루프를 넣기 (LangGraph에선 ReAct 루프도 그래프 일부)
3. **결국 코드 + LLM**: 메일 분류처럼 "코드 사이사이에 LLM" — 코드는 흐름·순서, LLM은 코드로 어려운 판단·글쓰기

**내가 앞으로 쓸 때**: 리서치 자동화처럼 열린 일 → smolagents 쪽 / GPT·Gemini 교차 검증처럼 "둘에게 묻기 → 비교 → 다르면 다시"가 정해진 일 → LangGraph 쪽 (AI 의견)

