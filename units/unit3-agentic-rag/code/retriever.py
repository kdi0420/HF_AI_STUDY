"""손님 정보 검색 도구 (Unit 3 · 3번 Creating a RAG Tool for Guest Stories).

원문 TIP: "When you're done, implement your guest retriever tool in the retriever.py file."
→ 5번(갈라 에이전트 조립)에서 `from retriever import load_guest_dataset`로 가져다 쓴다.

원문(코스 페이지 smolagents 탭 + 코스 Space의 retriever.py)과 같고, 바뀐 곳은 두 군데:
- Document를 `langchain_core.documents`에서 가져옴 (원문 Space의 `langchain.docstore.document`는 지금 버전에선 별도 패키지가 필요)
- 검색 호출을 `.invoke()`로 (원문 Space의 `get_relevant_documents()`는 옛 방식)
"""

import datasets
from langchain_community.retrievers import BM25Retriever
from langchain_core.documents import Document
from smolagents import Tool


class GuestInfoRetrieverTool(Tool):
    # 에이전트가 읽는 도구 소개: 이름 · 설명 · 입력 · 출력 형식
    name = "guest_info_retriever"
    description = "Retrieves detailed information about gala guests based on their name or relation."
    inputs = {
        "query": {
            "type": "string",
            "description": "The name or relation of the guest you want information about.",
        }
    }
    output_type = "string"

    def __init__(self, docs):
        self.is_initialized = False
        # BM25 = 단어가 겹치는 정도로 점수를 매기는 키워드 검색 (임베딩 없음)
        self.retriever = BM25Retriever.from_documents(docs)

    def forward(self, query: str):
        results = self.retriever.invoke(query)
        if results:
            return "\n\n".join([doc.page_content for doc in results[:3]])
        else:
            return "No matching guest information found."


def load_guest_dataset():
    """HF Hub에서 손님 데이터셋을 받아 Document로 바꾸고, 검색 도구를 만들어 돌려준다."""
    guest_dataset = datasets.load_dataset("agents-course/unit3-invitees", split="train")

    docs = [
        Document(
            page_content="\n".join([
                f"Name: {guest['name']}",
                f"Relation: {guest['relation']}",
                f"Description: {guest['description']}",
                f"Email: {guest['email']}",
            ]),
            metadata={"name": guest["name"]},
        )
        for guest in guest_dataset
    ]

    return GuestInfoRetrieverTool(docs)
