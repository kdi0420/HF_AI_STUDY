# 현재 상태

> 세션 간 인계 문서. **매 세션 자동으로 로드된다.** AI는 의미 있는 진행이 있을 때마다 이 파일을 덮어써서 최신으로 유지한다.
> 사용자가 "이어서" / "계속"이라고만 하면 아래 "다음 할 일"의 첫 항목부터 진행한다.

- 마지막 업데이트: 2026-12-03 (**Unit 3 시작** — 폴더·복습표·개요 → **실습은 smolagents로 결정** → 1·2번 노트 → 3번 손님 RAG 도구 입문자 설명 + 노트 3번 + 실습 노트북 `guest_rag_tool_ollama.ipynb`·`retriever.py`(새 venv). main 반영 완료 → 4번 도구 섹션 입문자 설명 + 노트 4번 + 실습 노트북 `gala_tools_ollama.ipynb`·`tools.py`(원문 Hub 도구 `direction` 에러 고침) → 5번 갈라 에이전트 입문자 설명 + 노트 5번 + 실습 노트북 `gala_agent_ollama.ipynb`·`app.py`(새 패키지 markdownify) → planning 질문 답 → 6번 Conclusion + **유닛 3 한 페이지 요약 → Unit 3 완료**. 다음: Unit 4 시작 또는 데스크탑 실습)
- 작업 브랜치: 세션마다 작업 브랜치에서 하고 마무리 때 `main`에 반영. **데스크탑에서 실행할 파일은 만들자마자 main에 반영**(사용자 승인 하에)해야 `git pull`로 받아짐

## 지금 초점

- **Unit 3 (Agentic RAG) 완료** (2026-12-03 하루에 끝, 노트 끝 "유닛 3 한 페이지 요약" 있음. 사용자 소감: 이미 에이전트를 써서 감흥은 크지 않음): `units/unit3-agentic-rag/notes.md`. 목차: 1 Introduction → 2 Agentic RAG(복습, 건너뛰어도 됨) → 3 손님 RAG 도구(BM25) → 4 웹 검색·날씨(가짜)·Hub 통계 도구 → 5 갈라 에이전트 조립(+기억) → 6 Conclusion. 새 개념보다 **조립 유닛**, 코드는 프레임워크 3탭 → **실습은 smolagents로 함**(2026-12-03 사용자 결정, 데스크탑 Ollama로 바꿔서). 1~6번 끝(노트 1~5번 "내 말로" 비어 있음, 6번·요약은 사용자 말로). 손님 데이터셋은 **3명뿐** → BM25 기본 k=4라 항상 전원 반환(2.1 함정 ① 그대로)
- **Unit 2 (프레임워크) 완료** (2026-11-19 ~ 12-01, 노트 끝 "유닛 2 한 페이지 요약" 있음): `units/unit2-frameworks/`. 2.1 smolagents 0~8번 끝: 소개 → Why smolagents → CodeAgents(데스크탑 실습 완료) → ToolCallingAgents(실습 건너뜀) → Tools("내 말로" 정리, 실습 `tools_ollama.ipynb` 데스크탑 대기) → Retrieval Agents(실습 `retrieval_agents_ollama.ipynb` 데스크탑 대기) → **Multi-Agent Systems**(입문자 설명 + 노트 7번 + 실습 `multi_agent_systems_ollama.ipynb` main에 있음, 새 패키지 plotly·pandas) → **Vision Agents**(입문자 설명 + 노트 8번 + 실습 `vision_agents_ollama.ipynb` main에 있음, 3단계용 새 패키지 helium·selenium). 노트에 "2.1 중간 정리 — 내 말로"(0~4번) 있음
- **2.2 LlamaIndex 끝** (2026-11-26~12-01, **이론만**·실습 없음): 노트 9~14번 + Quiz 1·2 + Conclusion
- **2.3 LangGraph** (2026-12-01 시작): Introduction · What is LangGraph?(통제 vs 자유, 노드·엣지·상태, if-else와 차이) → 노트 15번·용어 6개 → Building Blocks(State·Node·Edge·StateGraph, 원문 코드 클라우드 확인) 노트 16번·용어 4개 → 메일 분류 Alfred 노트 17번·용어 4개 + **사용자가 "내 말로" 정리**(코드 사이사이에 LLM, Langfuse는 안 함) + **사용자가 실습 원함** → `code/first_langgraph_ollama.ipynb`(원문 `ChatOpenAI` → `ChatOllama`, 새 패키지 `langgraph`·`langchain-ollama`, 클라우드 가짜 Ollama 서버로 끝까지 실행 확인) → 문서 분석 Alfred(ReAct = assistant↔tools 루프, `add_messages`, `ToolNode`·`tools_condition`) 노트 18번·용어 4개 + 사용자 "내 말로"(2.1 ReAct를 그래프로 표현한 것 → 맞음 + 루프가 내 손에 있다는 점 보충), 실습은 안 만듦(원하면 만들기, VLM 필요) → **Quiz · Conclusion 완료**(2026-12-01, 오답 기록 없음) → 한 페이지 요약(사용자 말로 + 비교표)
- Unit 1 완료 (2026-11-16, 기초 인증서). Conclusion 원문·한 페이지 요약 다듬기는 아직
- 환경: 집 데스크탑 Ollama + `qwen3.5:9b`(100% GPU). Unit 2는 **새 venv** `units\unit2-frameworks\code\.venv` (requirements.txt는 smolagents부터, LlamaIndex·LangGraph는 그 섹션에서 추가). 2026-11-22 데스크탑에서 만들고 설치 완료

## 다음 할 일

- [ ] **Unit 4 시작** (최종 과제, GAIA 벤치마크 → 수료 인증서): `/new-unit` → 원문 목차는 코스 GitHub `_toctree.yml`. 사용자가 "새 것 위주"를 원하니 Unit 1~3과 겹치는 건 짧게
- [ ] **Unit 3 3번 실습** (노트북 main 반영 완료 2026-12-03): 데스크탑에서 **새 venv** 만들고 `units/unit3-agentic-rag/code/guest_rag_tool_ollama.ipynb` 실행(코스만: 0→5단계). 결과 붙여 주면 분석(4단계 검색어·답에 이메일 있나, 6단계 신사분 질문에 단정했나)
- [ ] **Unit 3 4번 실습**: `units/unit3-agentic-rag/code/gala_tools_ollama.ipynb` 데스크탑 실행(3번과 같은 venv, 새 패키지 없음, 코스만: 0→6단계). 결과 붙여 주면 분석(4-A `direction` 에러 나왔나, 5단계 `hub_stats`에 `Facebook`/`facebook` 중 뭘 넣었나·고쳐서 다시 불렀나)
- [ ] **Unit 3 5번 실습**: `units/unit3-agentic-rag/code/gala_agent_ollama.ipynb` 데스크탑 실행(같은 venv, `git pull` 뒤 `pip install -r requirements.txt` — **새 패키지 markdownify**, 코스만: 0→7단계, 6단계는 웹 검색이라 오래 걸림). 결과 붙여 주면 분석(1단계 손님 도구 vs 웹, 6단계 도구 순서·`Updated plan`·비둘기, 7단계 she 알아들었나·프로젝트를 지어냈나). (선택) `python app.py`로 Gradio 채팅(`pip install "smolagents[gradio]==1.26.0"` 필요)
- [ ] (선택) 문서 분석 Alfred 실습 — 원할 때만(VLM 필요: `qwen3.5:9b`가 vision인지 먼저 확인). 노트 9~16번 "내 말로:" 비어 있음(17·18번은 정리함)
- [ ] **2.3 실습**: `units/unit2-frameworks/code/first_langgraph_ollama.ipynb` 데스크탑 실행: `git pull` → venv 켜고 `pip install -r requirements.txt`(**새 패키지 `langgraph`·`langchain-ollama`**) → Jupyter. **코스만 따라가려면 0→1→2→3→4→5**, 6·7은 원문 밖·선택, 8(Langfuse)은 계정·키 필요해 선택. 결과 붙여 주면 분석(5-C 판정 LLM 답 원문, 진짜 메일이 스팸으로 잘못 갔는지 → 7단계)
- [ ] (선택) 2.1에 빠뜨린 원문 페이지: Quick Quiz 1(Why 다음) · Final Quiz · Conclusion (코스 `_toctree.yml`로 확인, 진도표에 없음)
- [ ] (사용자가 원할 때) Vision 실습 `units/unit2-frameworks/code/vision_agents_ollama.ipynb` 데스크탑 실행: `git pull` → venv 켜고 `pip install -r requirements.txt`(helium·selenium) → Jupyter. **코스만 따라가려면 0→1→2**, 0단계에서 `qwen3.5:9b`가 `vision`인지 확인(아니면 `qwen2.5vl:7b` 약 6GB 받을지 결정). 3단계(브라우저)는 선택·크롬 필요
- [ ] (사용자가 원할 때) Multi-Agent 실습 `units/unit2-frameworks/code/multi_agent_systems_ollama.ipynb` 데스크탑 실행: `git pull` → venv 켜고 `pip install -r requirements.txt`(plotly·pandas) → Jupyter. **코스만 따라가려면 0→1→2→3→4**(4단계는 웹 검색이라 10~20분, DuckDuckGo에 막히면 5단계 = 인터넷 없는 팀원), 5·6은 원문 밖·선택. 결과 붙여 주면 분석(팀장이 팀원을 몇 번·무슨 말로 불렀나, `Initial plan`, 검사 통과/실패, 6-B 토큰)
- [ ] (사용자가 원할 때) Retrieval 실습 `units/unit2-frameworks/code/retrieval_agents_ollama.ipynb` 데스크탑 실행: `git pull` → venv 켜고 `pip install -r requirements.txt`(새 패키지 3개) → Jupyter. **코스만 따라가려면 0→1→2→3(첫 칸)→5(첫 두 칸)만**, 나머지는 원문 밖·선택. 결과 붙여 주면 분석(2·5·6단계 🔎 검색어·`web_search` 횟수, 7단계는 `ollama pull nomic-embed-text` 약 270MB 받았을 때만)
- [ ] (사용자가 원할 때) Tools 실습 `units/unit2-frameworks/code/tools_ollama.ipynb` 데스크탑 실행 → 결과 붙여 주면 분석(5-B 없는 테마에 모델 반응, 7-B 입력창)
- [ ] (선택, 하고 싶을 때) Tools의 공유·가져오기 실습: Hub 도구 올리기·가져오기 / Space를 도구로 / MCP 서버 연결 — 노트 5번 "Sharing and Importing 실전 정리"에 준비물 있음. 말하면 노트북 만들기
- [ ] (선택) ToolCallingAgents 실습 `units/unit2-frameworks/code/tool_calling_agents_ollama.ipynb` (main에 있음, 사용자가 건너뛰기로 함)
- [ ] (사용자가 원하면) 노트 6번 Retrieval "내 말로:" 채우기
- [ ] Unit 2 노트 0번 "내 말로:" 채우기 (프레임워크가 필요한 때·6가지)
- [ ] Unit 1 마무리: [Conclusion](https://huggingface.co/learn/agents-course/unit1/conclusion) 원문 읽기 + 노트 끝 "한 페이지 요약"(AI 초안 있음)을 사용자와 같이 다듬기
- [ ] Todoist "Unit 1" 할 일 완료 처리 (사용자가 하거나 요청 시 AI가)
- [ ] 노트의 "내 말로:" 칸 채우기 (What is an Agent? · Messages · Tools · TAO · ReAct · Actions · Observe, 사용자 말로). Dummy Agent·smolagents는 기록함
- [ ] (선택) smolagents 노트북 8단계 Gradio 채팅 화면(`share=False`) · `reasoning_effort` 켜고 끈 속도 비교 · 6단계에 "Answer with both temperatures" 넣어 보기
- [ ] (선택) HF Space에 첫 에이전트 올리기: Space 안 모델은 크레딧 필요 → 크레딧 구매 or 생략 결정. 인증서와는 무관
- [ ] (필요할 때만) HF 토큰 발급(Settings → Access Tokens → **Read**). 데스크탑은 `.env`, 클라우드 세션은 `request_credential`
- [ ] (낮은 우선순위) Meta Llama 접근 신청 · 라이브 1 앞 15~20분 훑기 · `gemma4:12b`와 비교 · `ollama launch`로 로컬 코딩 에이전트 체험

## 사용자 결정 대기

- Unit 2~4 목표일(11/22 · 11/29 · 12/6)은 "1주 1유닛" 계산값 → 친구와 편하게 연락해서 확정 (AI가 챙길 일 아님)
- 이 레포를 친구와 공유할지 (공유하면 GitHub collaborator 초대)

## 데스크탑 메모

- 레포 위치: `문서\HF_AI_STUDY` = `$HOME\Documents\HF_AI_STUDY` (clone 완료). 쓸 때마다 `git pull`. 데스크탑에서는 실행만, 파일 수정은 AI에게. 평소 `main` 브랜치 (한 번 `claude/...` 브랜치로 checkout했을 수 있음 → 그렇다면 `git checkout main`)
- Unit 1 실습 venv: `units\unit1-intro-agents\code\.venv` (2026-11-16 만듦, `requirements.txt` 설치 완료: smolagents 1.26 + litellm + gradio + ddgs)
- Unit 0 실습 venv: `units\unit0-onboarding\code\.venv`
- **데스크탑에서 실행한 노트북**(`dummy_agent_ollama.ipynb`, `smolagents_first_agent.ipynb`)은 내 PC에 실행 결과가 저장돼 있음 → **클라우드에서 고치지 말고 새 파일로** 만들기. 그래도 `git pull`이 이 파일들 때문에 막히면 `git checkout -- <파일 경로>`(실행 결과만 버림) 후 `git pull`
- `dummy_agent_loop.ipynb`: 고친 7단계만 따로 떼어 낸 독립 실행판(내용은 노트북 7단계와 같음)
- Jupyter 끄기: `Esc` → `Ctrl + C` 두 번, 안 되면 PowerShell 창을 X로 닫아도 됨

## 최근 세션 (최신 3개, 전체는 SESSION-LOG.md)

- 2026-12-01: **2.2 끝 + 2.3 LangGraph 전체 → Unit 2 완료** (wrap-up 완료) — 2.2 Conclusion → What is LangGraph(통제 vs 자유, 노드·엣지·상태) 노트 15번 → Building Blocks(원문 코드 클라우드 실행) 노트 16번 → 메일 분류 Alfred + 사용자 요청 실습 노트북 `first_langgraph_ollama.ipynb`(ChatOllama, 가짜 Ollama 서버로 확인, 판정 함정·구조화 출력 선택 단계) main 반영 + 사용자 "내 말로"(코드 사이사이에 LLM) 노트 17번 → 문서 분석 Alfred(ReAct 루프를 그래프로, `add_messages`) + 사용자 "내 말로" 노트 18번 → 2.3 Quiz · Conclusion → 사용자 말로 유닛 2 정리 → 한 페이지 요약(프레임워크 3개 비교표). 용어 18개
- 2026-11-29: **2.2 LlamaIndex Agents · Workflows · Quiz 2 (이론만)** (wrap-up 완료) — 지금까지 핵심 개념 복습(Unit 1 루프 · 2.1 · RAG · 2.2 흐름) → Using Agents(3종류 · `Context` 기억 · `QueryEngineTool` · handoff vs 팀장-팀원) 노트 13번 → Workflows 입문자 상세 설명(식당 주방 비유, 타입 표시 = 배선, `|` 루프, `ctx.store` 칠판, `AgentWorkflow` 상태) + 클라우드에서 `llama-index-core` 0.14.26으로 동작 확인 → 노트 14번 · 용어 10개 → 사용자 Quick Quiz 2 완료
- 2026-11-26: **2.2 LlamaIndex 시작(이론만)** (wrap-up 완료) — Introduction 입문자 설명 → 노트 9번·용어 6개, 2.2·2.3 목차 확인 → RAG 복습 → 사용자 결정: **2.2는 이론만 간단히** → LlamaHub·Components·Tools 노트 10~12번 → Quick Quiz 1 완료 → 2.2 중간 정리
