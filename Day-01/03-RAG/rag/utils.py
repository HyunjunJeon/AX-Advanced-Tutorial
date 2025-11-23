"""RAG 체인에서 사용하는 유틸리티 함수들."""

from typing import Any

from langchain_core.documents import Document


def format_docs(docs: list[Document]) -> str:
    """Document 객체들을 XML 형식의 문자열로 포맷팅합니다.

    각 문서의 내용, 소스, 페이지 번호를 XML 태그로 감싸서 반환합니다.

    Args:
        docs: 포맷팅할 Document 객체들의 리스트

    Returns:
        XML 형식으로 포맷팅된 문서 문자열
    """
    formatted_docs = []
    for doc in docs:
        source = doc.metadata["source"]
        page = int(doc.metadata["page"]) + 1
        content = doc.page_content
        formatted_doc = (
            f"<document>"
            f"<content>{content}</content>"
            f"<source>{source}</source>"
            f"<page>{page}</page>"
            f"</document>"
        )
        formatted_docs.append(formatted_doc)
    return "\n".join(formatted_docs)


def format_searched_docs(docs: list[dict[str, Any]]) -> str:
    """검색된 문서들을 XML 형식의 문자열로 포맷팅합니다.

    웹 검색 등으로 가져온 문서들을 XML 태그로 감싸서 반환합니다.

    Args:
        docs: 'content'와 'url' 키를 가진 딕셔너리들의 리스트

    Returns:
        XML 형식으로 포맷팅된 문서 문자열
    """
    return "\n".join(
        [
            f"<document><content>{doc['content']}</content><source>{doc['url']}</source></document>"
            for doc in docs
        ]
    )


def format_task(tasks: list[str]) -> list[tuple[str, int]]:
    """작업 문자열 리스트를 (작업명, 시간) 튜플 리스트로 변환합니다.

    "작업명: N시간" 형식의 문자열들을 파싱하여 (작업명, 시간) 튜플로 변환합니다.

    Args:
        tasks: "작업명: N시간" 형식의 문자열 리스트

    Returns:
        (작업명, 시간) 튜플들의 리스트

    Example:
        >>> format_task(["청소하기: 2시간", "공부하기: 3시간"])
        [("청소하기", 2), ("공부하기", 3)]
    """
    task_time_pairs: list[tuple[str, int]] = []

    for item in tasks:
        # 콜론(:) 기준으로 문자열을 분리
        task, time_str = item.rsplit(":", 1)
        # '시간' 문자열을 제거하고 정수로 변환
        time = int(time_str.replace("시간", "").strip())
        # 할 일과 시간을 튜플로 만들어 리스트에 추가
        task_time_pairs.append((task, time))

    return task_time_pairs
