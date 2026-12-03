# Unit 3 — Use Case for Agentic RAG

- 링크: [Unit 3 소개](https://huggingface.co/learn/agents-course/unit3/agentic-rag/introduction)
- 목표일: 11/29 ("1주 1유닛" 계산값, 친구와 확정 전) — 실제 시작 2026-12-03
- 이 유닛의 결과물: Alfred가 **갈라(gala, 성대한 파티) 진행자**가 되도록, 손님 정보 RAG 도구 + 웹 검색·날씨·Hub 통계 도구를 **한 에이전트에 모아** 질문에 답하게 만들기
- 특징: 새 개념보다 **지금까지 배운 것(도구·RAG·프레임워크)을 한 프로젝트로 조립**하는 유닛. 코드는 프레임워크 3개(smolagents · LlamaIndex · LangGraph) 탭으로 다 제공 → 하나만 골라 따라가면 됨
- 실습 여부: 미정 (시작할 때 결정). 원문은 HF Space 프로젝트 구조(`tools.py` · `retriever.py` · `app.py`)로 만듦

## 진도

목차는 코스 GitHub `_toctree.yml`과 각 페이지 원문으로 확인 (2026-12-03). **퀴즈 없음.**

| # | 섹션 | 끝나면 설명할 수 있어야 하는 것 | 완료 |
|---|---|---|---|
| 1 | [Introduction to Use Case for Agentic RAG](https://huggingface.co/learn/agents-course/unit3/agentic-rag/introduction) | 갈라 요구사항(르네상스 교양 · 정치·종교 피하기 · 손님 배경 알기 · 불꽃놀이용 날씨)과 그게 어떤 도구로 이어지나 | [ ] |
| 2 | [Agentic Retrieval Augmented Generation (RAG)](https://huggingface.co/learn/agents-course/unit3/agentic-rag/agentic-rag) | RAG vs Agentic RAG (원문: 이미 배웠으면 건너뛰어도 됨) | [ ] |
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

### 1. Introduction to Use Case for Agentic RAG

- 내 말로:

### 2. Agentic RAG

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
