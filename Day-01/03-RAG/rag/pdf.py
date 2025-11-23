"""PDF 문서를 위한 RAG 체인 구현 모듈."""

import hashlib
import logging
import os
from pathlib import Path
from typing import Annotated, Any

from langchain_community.document_loaders import PDFPlumberLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag.base import RetrievalChain


logger = logging.getLogger(__name__)


class PDFRetrievalChain(RetrievalChain):
    """PDF 문서를 위한 RAG 체인 구현 클래스.

    PDFPlumber를 사용하여 PDF 파일을 로드하고, RecursiveCharacterTextSplitter를
    사용하여 문서를 분할합니다. 각 PDF 파일에 대해 고유한 캐시 디렉토리를 사용합니다.

    Attributes:
        source_uri: PDF 파일의 경로
    """

    def __init__(self, source_uri: Annotated[str, "Source URI"], **kwargs: Any) -> None:
        """PDFRetrievalChain 인스턴스를 초기화합니다.

        Args:
            source_uri: PDF 파일의 경로
            **kwargs: 부모 클래스에 전달할 추가 키워드 인자
        """
        super().__init__(**kwargs)
        self.source_uri = source_uri

        # PDF 파일 경로 기반으로 고유한 캐시 디렉토리 생성 (SHA-256 사용)
        file_hash = hashlib.sha256(source_uri.encode()).hexdigest()[:16]
        file_name = Path(source_uri).stem
        cache_suffix = f"{file_name}_{file_hash}"

        self.cache_dir = Path(f".cache/embeddings/{cache_suffix}")
        self.index_dir = Path(f".cache/faiss_index/{cache_suffix}")
        logger.info("PDF 캐시 설정: %s", file_name)

    def load_documents(self, source_uris: str | list[str]) -> list[Document]:
        """PDF 파일들을 로드합니다.

        각 PDF 파일의 존재 여부, 권한, 확장자를 확인하고 로드를 시도합니다.
        로드에 실패한 파일들은 로깅하고, 최소 하나 이상의 문서가 로드되어야 합니다.

        Args:
            source_uris: 로드할 PDF 파일 경로 또는 경로들의 리스트

        Returns:
            로드된 Document 객체들의 리스트

        Raises:
            ValueError: 모든 문서 로드가 실패한 경우
        """
        # 단일 문자열인 경우 리스트로 변환
        if isinstance(source_uris, str):
            source_uris = [source_uris]

        docs: list[Document] = []
        successful_files = 0
        failed_files: list[str] = []

        for source_uri in source_uris:
            try:
                # 파일 존재 및 권한 확인
                file_path = Path(source_uri)
                if not file_path.exists():
                    logger.warning("파일을 찾을 수 없음: %s", source_uri)
                    failed_files.append(source_uri)
                    continue

                if not file_path.is_file():
                    logger.warning("파일이 아님: %s", source_uri)
                    failed_files.append(source_uri)
                    continue

                if not os.access(source_uri, os.R_OK):
                    logger.warning("읽기 권한 없음: %s", source_uri)
                    failed_files.append(source_uri)
                    continue

                # PDF 파일 확장자 확인
                if not source_uri.lower().endswith(".pdf"):
                    logger.warning("PDF 파일이 아님: %s", source_uri)
                    failed_files.append(source_uri)
                    continue

                # PDF 로딩 시도
                logger.info("PDF 로드 중: %s", source_uri)
                loader = PDFPlumberLoader(source_uri)
                loaded_docs = loader.load()

                if not loaded_docs:
                    logger.warning("문서 내용 없음: %s", source_uri)
                    failed_files.append(source_uri)
                    continue

                docs.extend(loaded_docs)
                successful_files += 1
                logger.info("%d 페이지 로드 성공: %s", len(loaded_docs), source_uri)

            except Exception:
                logger.exception("PDF 로드 실패 %s", source_uri)
                failed_files.append(source_uri)
                continue

        # 결과 요약 로깅
        logger.info(
            "로드 요약: 성공 %d개, 실패 %d개", successful_files, len(failed_files)
        )
        if failed_files:
            logger.warning("실패한 파일들: %s", failed_files)

        if not docs:
            msg = "제공된 소스 URI로부터 문서를 성공적으로 로드하지 못했습니다"
            raise ValueError(msg)

        return docs

    def create_text_splitter(self) -> RecursiveCharacterTextSplitter:
        """텍스트 분할기를 생성합니다.

        RecursiveCharacterTextSplitter를 사용하여 문서를 적절한 크기의
        청크로 분할합니다.

        Returns:
            설정된 RecursiveCharacterTextSplitter 인스턴스
        """
        return RecursiveCharacterTextSplitter(
            chunk_size=1200,
            chunk_overlap=200,
            length_function=len,
            is_separator_regex=False,
        )
