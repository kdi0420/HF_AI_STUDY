"""Alfred의 도구들 (Unit 3 · 4번 Building and Integrating Tools for Your Agent).

원문 TIP: "When you're done, implement your custom tools in the tools.py file."
→ 5번(갈라 에이전트 조립)에서 `from tools import DuckDuckGoSearchTool, WeatherInfoTool, HubStatsTool`로 가져다 쓴다.

원문(코스 페이지 smolagents 탭 + 코스 Space의 tools.py)과 같고, 바뀐 곳:
- HubStatsTool: `list_models(..., direction=-1)`에서 `direction`을 뺌.
  최신 huggingface_hub(2026-12-03 클라우드 확인: 2.5.0)에는 `direction` 인자가 없어서 원문 그대로면
  "Error fetching models ... unexpected keyword argument 'direction'"이 나온다.
  `sort="downloads"`만으로 다운로드 많은 순(내림차순)으로 나온다.
- LatestNewsTool: 원문 TIP("특정 주제의 최신 뉴스 도구를 만들어 보라")을 해 본 것. 원문 밖·선택.
"""

import random

from huggingface_hub import list_models
from smolagents import DuckDuckGoSearchTool, Tool  # DuckDuckGoSearchTool은 5번에서 여기서 가져가도록 다시 내보냄

__all__ = ["DuckDuckGoSearchTool", "WeatherInfoTool", "HubStatsTool", "LatestNewsTool"]


class WeatherInfoTool(Tool):
    # 진짜 날씨 API가 아니라 3가지 중 하나를 무작위로 고르는 "가짜" 날씨 (원문 그대로)
    name = "weather_info"
    description = "Fetches dummy weather information for a given location."
    inputs = {
        "location": {
            "type": "string",
            "description": "The location to get weather information for.",
        }
    }
    output_type = "string"

    def forward(self, location: str):
        # Dummy weather data
        weather_conditions = [
            {"condition": "Rainy", "temp_c": 15},
            {"condition": "Clear", "temp_c": 25},
            {"condition": "Windy", "temp_c": 20},
        ]
        # Randomly select a weather condition
        data = random.choice(weather_conditions)
        return f"Weather in {location}: {data['condition']}, {data['temp_c']}°C"


class HubStatsTool(Tool):
    # HF Hub에서 어떤 회사·사람(author)의 모델 중 다운로드가 가장 많은 것 하나를 찾아 줌
    name = "hub_stats"
    description = "Fetches the most downloaded model from a specific author on the Hugging Face Hub."
    inputs = {
        "author": {
            "type": "string",
            "description": "The username of the model author/organization to find models from.",
        }
    }
    output_type = "string"

    def forward(self, author: str):
        try:
            # List models from the specified author, sorted by downloads
            # (원문의 direction=-1은 최신 huggingface_hub에 없어서 뺌. sort="downloads"가 이미 많은 순)
            models = list(list_models(author=author, sort="downloads", limit=1))

            if models:
                model = models[0]
                return f"The most downloaded model by {author} is {model.id} with {model.downloads:,} downloads."
            else:
                return f"No models found for author {author}."
        except Exception as e:
            return f"Error fetching models for {author}: {str(e)}"


class LatestNewsTool(Tool):
    # (원문 밖·선택) 원문 TIP 연습: DuckDuckGo "뉴스" 검색으로 주제별 최신 기사 3개
    name = "latest_news"
    description = "Fetches the latest news headlines about a specific topic."
    inputs = {
        "topic": {
            "type": "string",
            "description": "The topic to get the latest news about.",
        }
    }
    output_type = "string"

    def forward(self, topic: str):
        from ddgs import DDGS  # smolagents의 DuckDuckGoSearchTool도 쓰는 같은 검색 패키지

        try:
            results = DDGS().news(topic, max_results=3)
        except Exception as e:
            return f"Error fetching news about {topic}: {str(e)}"
        if not results:
            return f"No news found about {topic}."
        return "\n\n".join(
            f"[{r.get('date', '')}] {r.get('title', '')} ({r.get('source', '')})\n{r.get('body', '')}"
            for r in results
        )
