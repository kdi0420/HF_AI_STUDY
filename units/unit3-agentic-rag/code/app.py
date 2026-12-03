"""Alfred 완성본 — 코스 Space의 app.py를 내 데스크탑 Ollama로 (Unit 3 · 5번 Creating Your Gala Agent).

원문 Space(agents-course/Unit_3_Agentic_RAG)의 app.py와 같은 구조:
  retriever.py(손님 도구) + tools.py(웹 검색·날씨·Hub 통계) → CodeAgent 하나로 조립 → Gradio 채팅 화면.
바뀐 곳: HF 서버 모델(HfApiModel) → Ollama(LiteLLMModel), max_steps=8 추가.

(선택) 채팅 화면으로 써 보기 — code 폴더에서 venv 켠 상태로:
    pip install "smolagents[gradio]==1.26.0"
    python app.py
  → 터미널에 나오는 주소(보통 http://127.0.0.1:7860)를 브라우저로 열기. 끄기: 터미널에서 Ctrl + C
"""

from smolagents import CodeAgent, LiteLLMModel

# Import our custom tools from their modules
from retriever import load_guest_dataset
from tools import DuckDuckGoSearchTool, HubStatsTool, WeatherInfoTool

# 원문: model = HfApiModel()  → 내 데스크탑 Ollama
model = LiteLLMModel(
    model_id="ollama_chat/qwen3.5:9b",
    api_base="http://localhost:11434",
    num_ctx=16384,
    reasoning_effort="none",
)

search_tool = DuckDuckGoSearchTool()
weather_info_tool = WeatherInfoTool()
hub_stats_tool = HubStatsTool()
guest_info_tool = load_guest_dataset()

# Create Alfred with all the tools
alfred = CodeAgent(
    tools=[guest_info_tool, weather_info_tool, hub_stats_tool, search_tool],
    model=model,
    add_base_tools=True,  # Add any additional base tools
    planning_interval=3,  # Enable planning every 3 steps
    max_steps=8,  # 원문엔 없음 (기본 20)
)

if __name__ == "__main__":
    from smolagents import GradioUI  # gradio가 필요: pip install "smolagents[gradio]==1.26.0"

    GradioUI(alfred).launch()
