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
| 3 | [Creating a RAG Tool for Guest Stories](https://huggingface.co/learn/agents-course/unit3/agentic-rag/invitees) | 손님 데이터셋 → `Document` → `BM25Retriever` → 도구로 감싸기 | [ ] |
| 4 | [Building and Integrating Tools for Your Agent](https://huggingface.co/learn/agents-course/unit3/agentic-rag/tools) | 웹 검색 · 날씨(가짜 데이터) · Hub 통계 도구 | [ ] |
| 5 | [Creating Your Gala Agent](https://huggingface.co/learn/agents-course/unit3/agentic-rag/agent) | 도구 4개를 한 에이전트로 조립, 여러 도구를 섞어 쓰는 질문, 대화 기억 | [ ] |
| 6 | [Conclusion](https://huggingface.co/learn/agents-course/unit3/agentic-rag/conclusion) | 유닛 3 한 페이지 요약 | [ ] |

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

### 3. Creating a RAG Tool for Guest Stories

- 내 말로:

### 4. Building and Integrating Tools

- 내 말로:

### 5. Creating Your Gala Agent

- 내 말로:

### 6. Conclusion

- 내 말로:

## 유닛 3 한 페이지 요약

<!-- 유닛 끝나고 "Agentic RAG로 뭘 만들었나"를 친구에게 3분 안에 설명한다고 생각하고 쓴다 -->
