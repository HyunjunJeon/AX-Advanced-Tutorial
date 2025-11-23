"""RAG 체인 구성을 위한 기본 클래스 모듈."""

from __future__ import annotations

import hashlib
import logging
from abc import ABC, abstractmethod
from operator import itemgetter
from pathlib import Path
from typing import TYPE_CHECKING, Any

from langchain_classic import hub
from langchain_classic.embeddings.cache import CacheBackedEmbeddings
from langchain_classic.storage import LocalFileStore
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI, OpenAIEmbeddings


if TYPE_CHECKING:
    from langchain_core.documents import Document
    from langchain_core.language_models import BaseChatModel
    from langchain_core.prompts import BasePromptTemplate
    from langchain_core.retrievers import BaseRetriever
    from langchain_core.runnables import Runnable
    from langchain_core.text_splitter import TextSplitter
    from langchain_core.vectorstores import VectorStore


logger = logging.getLogger(__name__)


class RetrievalChain(ABC):
    """RAG(Retrieval-Augmented Generation) 체인을 구성하기 위한 추상 베이스 클래스.

    이 클래스는 문서 로드, 임베딩 생성, 벡터 스토어 구축, 검색기 생성,
    그리고 최종 RAG 체인 구성을 위한 템플릿 메서드 패턴을 제공합니다.

    서브클래스는 반드시 `load_documents`와 `create_text_splitter` 메서드를
    구현해야 합니다.

    Attributes:
        source_uri: 문서 소스 URI
        k: 검색할 문서 수
        model_name: 사용할 LLM 모델 이름
        temperature: LLM 온도 파라미터
        prompt: 프롬프트 템플릿 이름
        embeddings: 임베딩 모델 이름
        cache_dir: 임베딩 캐시 디렉토리
        index_dir: FAISS 인덱스 디렉토리
    """

    def __init__(self) -> None:
        """RetrievalChain 인스턴스를 초기화합니다."""
        self.source_uri: str | list[str] | None = None
        self.k: int = 8
        self.model_name: str = "gpt-4.1-mini"
        self.temperature: float = 0
        self.prompt: str = "teddynote/rag-prompt"
        self.embeddings: str = "text-embedding-3-small"
        self.cache_dir: Path = Path(".cache/embeddings")
        self.index_dir: Path = Path(".cache/faiss_index")

    @abstractmethod
    def load_documents(self, source_uris: str | list[str]) -> list[Document]:
        """Loader를 사용하여 문서를 로드합니다.

        Args:
            source_uris: 로드할 문서의 소스 URI(들)

        Returns:
            로드된 Document 객체들의 리스트
        """

    @abstractmethod
    def create_text_splitter(self) -> TextSplitter:
        """Text splitter를 생성합니다.

        Returns:
            텍스트 분할을 위한 TextSplitter 인스턴스
        """

    def split_documents(
        self, docs: list[Document], text_splitter: TextSplitter
    ) -> list[Document]:
        """Text splitter를 사용하여 문서를 분할합니다.

        Args:
            docs: 분할할 Document 객체들의 리스트
            text_splitter: 사용할 TextSplitter 인스턴스

        Returns:
            분할된 Document 객체들의 리스트
        """
        return text_splitter.split_documents(docs)

    def create_embedding(self) -> CacheBackedEmbeddings | OpenAIEmbeddings:
        """캐시 기반 임베딩 모델을 생성합니다.

        캐시를 사용하여 동일한 텍스트에 대한 임베딩을 재사용함으로써
        API 호출을 줄이고 성능을 향상시킵니다.

        Returns:
            캐시 기반 임베딩 모델 또는 기본 OpenAI 임베딩 모델
        """
        try:
            # 캐시 디렉토리 생성
            self.cache_dir.mkdir(parents=True, exist_ok=True)

            # 기본 임베딩 모델 생성
            underlying_embeddings = OpenAIEmbeddings(model=self.embeddings)

            # 파일 기반 캐시 스토어 생성
            store = LocalFileStore(str(self.cache_dir))

            # 캐시 기반 임베딩 생성 (SHA-256 사용으로 보안 강화)
            return CacheBackedEmbeddings.from_bytes_store(
                underlying_embeddings,
                store,
                namespace=self.embeddings,
                key_encoder="sha256",
            )

        except Exception as e:
            logger.warning("캐시 기반 임베딩 생성 실패: %s. 기본 임베딩 사용", e)
            return OpenAIEmbeddings(model=self.embeddings)

    def create_vectorstore(self, split_docs: list[Document]) -> VectorStore:
        """문서로부터 FAISS 벡터 스토어를 생성합니다.

        캐싱을 지원하여 동일한 문서에 대해서는 기존 인덱스를 재사용합니다.
        문서 내용의 SHA-256 해시를 사용하여 변경 여부를 감지합니다.

        Args:
            split_docs: 벡터 스토어에 추가할 분할된 Document 객체들의 리스트

        Returns:
            생성된 FAISS VectorStore 인스턴스
        """
        try:
            # 인덱스 디렉토리 생성
            self.index_dir.mkdir(parents=True, exist_ok=True)

            # 문서 내용 기반 해시 계산 (SHA-256 사용)
            doc_contents = "\n".join([doc.page_content for doc in split_docs])
            doc_hash = hashlib.sha256(doc_contents.encode()).hexdigest()

            # 해시 파일 경로와 인덱스 파일 경로
            hash_file = self.index_dir / "doc_hash.txt"
            index_path = str(self.index_dir / "faiss_index")

            # 기존 인덱스가 있고 문서가 변경되지 않았는지 확인
            if (
                hash_file.exists()
                and Path(index_path + ".faiss").exists()
                and hash_file.read_text().strip() == doc_hash
            ):
                try:
                    # 기존 인덱스 로드 시도
                    vectorstore = FAISS.load_local(
                        index_path,
                        self.create_embedding(),
                        allow_dangerous_deserialization=True,
                    )
                    logger.info("기존 FAISS 인덱스를 캐시에서 로드했습니다.")
                    return vectorstore
                except Exception as e:
                    logger.warning(
                        "기존 인덱스 로드 실패: %s. 새 인덱스를 생성합니다.", e
                    )

            # 새로운 인덱스 생성
            vectorstore = FAISS.from_documents(
                documents=split_docs, embedding=self.create_embedding()
            )

            # 인덱스와 해시 저장 시도
            try:
                vectorstore.save_local(index_path)
                hash_file.write_text(doc_hash)
                logger.info("FAISS 인덱스를 캐시에 저장했습니다.")
            except Exception as e:
                logger.warning(
                    "인덱스 캐시 저장 실패: %s. 다음 실행시 캐시를 사용하지 않습니다.",
                    e,
                )

            return vectorstore

        except Exception:
            logger.exception(
                "벡터 스토어 생성 중 오류 발생. 캐싱 없이 재시도합니다."
            )
            return FAISS.from_documents(
                documents=split_docs, embedding=self.create_embedding()
            )

    def create_retriever(self, vectorstore: VectorStore) -> BaseRetriever:
        """벡터 스토어로부터 검색기를 생성합니다.

        코사인 유사도를 사용하여 검색을 수행하는 retriever를 생성합니다.

        Args:
            vectorstore: 검색을 수행할 VectorStore 인스턴스

        Returns:
            생성된 BaseRetriever 인스턴스
        """
        return vectorstore.as_retriever(
            search_type="similarity", search_kwargs={"k": self.k}
        )

    def create_model(self) -> BaseChatModel:
        """채팅 모델을 생성합니다.

        Returns:
            설정된 파라미터로 초기화된 ChatOpenAI 모델
        """
        return ChatOpenAI(model=self.model_name, temperature=self.temperature)

    def create_prompt(self) -> BasePromptTemplate:
        """프롬프트 템플릿을 가져옵니다.

        LangChain Hub에서 지정된 프롬프트 템플릿을 가져옵니다.

        Returns:
            로드된 프롬프트 템플릿
        """
        return hub.pull(self.prompt)

    def create_chain(self) -> RetrievalChain:
        """전체 RAG 체인을 구성합니다.

        문서 로드부터 벡터 스토어 생성, 검색기 설정,
        그리고 최종 체인 구성까지 전체 파이프라인을 실행합니다.

        Returns:
            체인이 구성된 자기 자신(self)을 반환하여 메서드 체이닝 지원
        """
        docs = self.load_documents(self.source_uri)  # type: ignore[arg-type]
        text_splitter = self.create_text_splitter()
        split_docs = self.split_documents(docs, text_splitter)
        self.vectorstore = self.create_vectorstore(split_docs)
        self.retriever = self.create_retriever(self.vectorstore)
        model = self.create_model()
        prompt = self.create_prompt()
        # RunnableSerializable는 Runnable의 서브타입
        chain: Any = (
            {"question": itemgetter("question"), "context": itemgetter("context")}
            | prompt
            | model
            | StrOutputParser()
        )
        self.chain: Runnable[dict[str, Any], str] = chain
        return self
