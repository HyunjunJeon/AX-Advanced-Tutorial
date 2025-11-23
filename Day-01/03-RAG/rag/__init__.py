"""RAG (Retrieval-Augmented Generation) 패키지.

이 패키지는 문서 로딩, 벡터 스토어 생성, 검색 체인 구성을 위한
기본 클래스와 유틸리티 함수를 제공합니다.
"""

from rag.base import RetrievalChain
from rag.pdf import PDFRetrievalChain


__all__ = ["PDFRetrievalChain", "RetrievalChain"]
