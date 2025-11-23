# Day-02: Advanced RAG Preprocessing & Vector Databases

**Samsung SDS 2025 LangGraph Advanced Tutorial - Day 02**

이 디렉토리는 RAG(Retrieval-Augmented Generation) 시스템 구축을 위한 **전처리(Preprocessing)**, **벡터 데이터베이스(Vector DB)**, **고급 검색 전략(Advanced Retrieval)**에 대한 체계적인 학습 자료를 제공합니다.

## 목차

- [프로젝트 개요](#프로젝트-개요)
- [학습 목표](#학습-목표)
- [디렉토리 구조](#디렉토리-구조)
- [노트북 실행 순서](#노트북-실행-순서)
- [핵심 개념](#핵심-개념)
- [실습 데이터](#실습-데이터)
- [환경 설정](#환경-설정)
- [주요 아키텍처 패턴](#주요-아키텍처-패턴)
- [Troubleshooting](#troubleshooting)

---

## 프로젝트 개요

Day-02는 **17개의 Jupyter 노트북**으로 구성되어 있으며, RAG 시스템 구축의 전체 파이프라인을 다룹니다:

1. **문서 전처리** (01_XX 시리즈): 5가지 파서 비교, 청킹 전략, 메타데이터 처리
2. **벡터 데이터베이스** (02_XX 시리즈): Qdrant 통합, 하이브리드 검색, 한국어 Sparse 임베딩
3. **고급 RAG** (03_XX, 04_XX, 05_XX): Adaptive RAG, Agentic 평가, 멀티모달 처리

**난이도**: 중급 ~ 고급
**예상 학습 시간**: 8-12시간
**전제 조건**: Python 3.11, LangChain/LangGraph 1.0+ 기초 지식

---

## 학습 목표

### Phase 1: 문서 전처리 마스터하기 (01_XX)
- ✅ 5가지 문서 파서 비교: PyMuPDF4LLM, Upstage, LlamaParse, Docling, PaddleOCR
- ✅ Semantic Chunking vs Fixed-size Chunking
- ✅ 메타데이터 설계 및 필터링 전략
- ✅ 테이블 데이터 추출 및 구조화

### Phase 2: 벡터 DB 및 검색 최적화 (02_XX)
- ✅ Qdrant Named Vectors로 Dense + Sparse 하이브리드 검색
- ✅ 한국어 특화: Kiwi 형태소 분석기 + BM25
- ✅ Reranker 통합 (TEI - Text Embeddings Inference)
- ✅ 커스텀 Retriever 구현 (MultiQuery, Ensemble, RRF)
- ✅ 검색 벤치마킹 및 성능 최적화

### Phase 3: 고급 RAG 패턴 (03_XX, 04_XX, 05_XX)
- ✅ Adaptive RAG: 질문 복잡도 기반 라우팅
- ✅ Agentic RAG: Self-Correction, Grading
- ✅ Multimodal RAG: 이미지, HWP, PPT 처리
- ✅ RAGAS 기반 RAG 평가

---

## 디렉토리 구조

```
Day-02/
├── 01_XX_preprocessing_*.ipynb     # 전처리 노트북 (5개)
├── 02_XX_vectordb_*.ipynb          # 벡터DB 노트북 (7개)
├── 03_adaptive_multiturn_rag.ipynb # Adaptive RAG
├── 04_agentic_rag_evaluation.ipynb # Agentic RAG 평가
├── 05_XX_multimodal_*.ipynb        # 멀티모달 RAG (3개)
├── law/                            # 실습용 PDF: 근로기준법 3개
├── stock/                          # 실습용 PDF: 주식 리포트 2개
├── chunks/                         # 청킹 결과 저장소 (자동 생성)
├── images/                         # 파싱된 이미지 저장소 (자동 생성)
├── outputs/                        # 기타 출력 파일
├── readme/                         # 참고 문서 (Kiwi, OCR)
├── tei_url.txt                     # TEI 서버 엔드포인트
└── .env                            # API 키 설정 (복사 필요)
```

---

## 노트북 실행 순서

### 🚀 Quick Start (핵심만 빠르게)

최소한의 노트북으로 전체 흐름을 이해하려면:

```bash
01_01_preprocessing_load_parse.ipynb      # 문서 파싱 비교
01_02_preprocessing_chunking.ipynb        # 청킹 전략
02_02_vectordb_qdrant.ipynb               # Qdrant 기본
02_04_sparse_korean_embedding.ipynb       # 한국어 BM25 + Kiwi
03_adaptive_multiturn_rag.ipynb           # Adaptive RAG 완성본
```

### 📚 Full Learning Path (체계적 학습)

#### Phase 1: 전처리 (Preprocessing)

| 순서 | 노트북 | 주요 학습 내용 | 소요 시간 |
|------|--------|----------------|-----------|
| 1 | `01_01_preprocessing_load_parse.ipynb` | 5가지 파서 비교 (PyMuPDF, Upstage, LlamaParse, Docling, PaddleOCR) | 60분 |
| 2 | `01_02_preprocessing_chunking.ipynb` | Chonkie 라이브러리로 Semantic/Token/Sentence Chunking | 45분 |
| 3 | `01_03_preprocessing_metadata.ipynb` | 메타데이터 설계 및 필터링 전략 | 30분 |
| 4 | `01_04_preprocessing_tabular_data.ipynb` | 테이블 추출 및 구조화 | 30분 |
| 5 | `01_05_preprocessing_practice.ipynb` | 실습 종합 | 30분 |

**Phase 1 체크포인트**: `chunks/` 디렉토리에 파싱 결과가 저장되어 있어야 함

#### Phase 2: 벡터 데이터베이스

| 순서 | 노트북 | 주요 학습 내용 | 소요 시간 |
|------|--------|----------------|-----------|
| 6 | `02_01_vectordb_searching_strategy.ipynb` | kNN, Threshold, Filter, Hybrid 검색 패턴 | 40분 |
| 7 | `02_02_vectordb_qdrant.ipynb` | Qdrant 기본 설정 및 Named Vectors | 50분 |
| 8 | `02_03_dense_reranker_model_via_tei.ipynb` | TEI 서버로 Reranker 통합 | 40분 |
| 9 | `02_04_sparse_korean_embedding.ipynb` | **핵심** Kiwi + BM25 + SPLADE-ko | 60분 |
| 10 | `02_05_make_retrievers.ipynb` | 커스텀 Retriever 구현 (MultiQuery, Ensemble) | 50분 |
| 11 | `02_06_searching_all.ipynb` | 모든 검색 전략 통합 | 30분 |
| 12 | `02_07_searching_benchmark.ipynb` | 검색 성능 벤치마킹 | 30분 |

**Phase 2 체크포인트**: Qdrant 컬렉션이 생성되고 하이브리드 검색이 작동해야 함

#### Phase 3: 고급 RAG 패턴

| 순서 | 노트북 | 주요 학습 내용 | 소요 시간 |
|------|--------|----------------|-----------|
| 13 | `03_adaptive_multiturn_rag.ipynb` | **필수** Adaptive RAG (복잡도 기반 라우팅) | 70분 |
| 14 | `04_agentic_rag_evaluation.ipynb` | Agentic RAG + Self-Correction + RAGAS 평가 | 60분 |
| 15 | `05_01_multimodal_rag.ipynb` | 멀티모달 RAG (이미지 + 텍스트) | 40분 |
| 16 | `05_02_hwp_multimodal_rag.ipynb` | HWP 문서 처리 (한글 파일) | 30분 |
| 17 | `05_03_ppt_multimodal_reasoning_rag.ipynb` | PPT 멀티모달 추론 | 30분 |

**Phase 3 체크포인트**: Adaptive RAG 그래프가 실행되고 RAGAS 평가 점수가 출력되어야 함

---

## 핵심 개념

### 1. 문서 파서 선택 전략

Day-02의 가장 중요한 인사이트 중 하나는 **5가지 파서 비교**입니다:

| 파서 | 속도 | 품질 | 비용 | 배포 | 테이블 | OCR | 추천 사용 사례 |
|------|------|------|------|------|--------|-----|----------------|
| **PyMuPDF4LLM** | ★★★★★ | ★★★ | 무료 | 온프레미스 | ★★ | ❌ | 베이스라인, 빠른 프로토타입 |
| **Upstage** | ★★★★ | ★★★★★ | $$ | SaaS | ★★★★★ | ✅ | 금융/법률, 복잡한 테이블 |
| **LlamaParse** | ★★★ | ★★★★★ | $$$ | SaaS | ★★★★★ | ✅ | Agentic 처리, 최고 품질 |
| **Docling** | ★★★ | ★★★★ | 무료 | 온프레미스 | ★★★★ | ✅ | 보안 문서, VLM 기반 |
| **PaddleOCR** | ★★★ | ★★★★ | 무료 | 온프레미스 | ★★★★ | ✅ | OCR 중심, 다국어 (중국 이슈 주의) |

**실무 권장사항**:
- **프로토타입 단계**: PyMuPDF4LLM (빠르고 무료)
- **프로덕션 (클라우드 가능)**: Upstage (한국어) 또는 LlamaParse (글로벌)
- **프로덕션 (온프레미스 필수)**: Docling
- **주의**: PaddleOCR/Qwen3-VL 등 중국산 모델은 일부 프로젝트에서 사용 제한 가능

### 2. 한국어 Sparse 검색: Kiwi + BM25

Day-02의 **가장 실용적인 기술**은 `02_04_sparse_korean_embedding.ipynb`의 Kiwi 기반 BM25 구현입니다:

**왜 Kiwi가 필수인가?**
- 한국어는 교착어로 형태소 분석 없이는 키워드 검색이 부정확
- 예: "먹었습니다" → ["먹", "었", "습니다"] (Kiwi) vs ["먹었습니다"] (단순 split)
- Dense 임베딩만으로는 **고유명사, 숫자, 날짜** 검색이 약함

**Kiwi BM25 Retriever의 주요 기능**:
```python
from kiwipiepy import Kiwi, Stopwords

retriever = KiwiBM25Retriever.from_documents(
    docs,
    model_type="knlm",  # 언어 모델 (knlm, sbg, cong)
    typos="basic_with_continual_and_lengthening",  # 오타 교정
    important_pos={"NNG", "NNP", "VV", "VA", "SL", "SN"},  # 품사 필터
    stopwords=Stopwords(),  # 불용어 제거
    enable_ngram_enrichment=True,  # 다어절 자동 추출
    ngram_min_cnt=5,  # Ngram 최소 출현 빈도
)
```

**핵심 인사이트**:
- **품사 필터링**: NNG(일반명사), NNP(고유명사), VV(동사), VA(형용사)만 추출 → BM25 정확도 향상
- **사용자 사전**: 도메인 특화 용어 (RAG, LLM, 근로기준법 등) 추가
- **오타 교정**: "먹엌ㅋㅋ" → "먹었 ㅋㅋㅋ" 정규화
- **NgramExtractor**: "근로기준법 제50조" 같은 다어절 자동 인식

### 3. 하이브리드 검색: Qdrant Named Vectors

`02_02_vectordb_qdrant.ipynb`에서 배우는 **Named Vectors**는 실무에서 필수:

```python
client.create_collection(
    collection_name="hybrid_search",
    vectors_config={
        "dense": VectorParams(size=1024, distance=Distance.COSINE),
        # 다른 벡터들도 추가 가능 (예: 이미지 임베딩, 다른 모델 임베딩)
    },
    sparse_vectors_config={
        "sparse": SparseVectorParams(...)
    },
)
```

**장점**:
- 단일 컬렉션에 Dense + Sparse 벡터 저장
- RRF (Reciprocal Rank Fusion)로 결과 결합
- 메타데이터 중복 없이 효율적 저장

**RRF 공식**:
```
score = Σ (1 / (k + rank_i))
k = 60 (경험적 최적값)
```

### 4. Adaptive RAG: 질문 복잡도 기반 라우팅

`03_adaptive_multiturn_rag.ipynb`의 핵심 패턴:

```python
# 질문 복잡도 분류
simple → no_retrieval (LLM 직접 답변)
medium → single_retrieval + grading
complex → multi_retrieval + query_rewrite + self_correction
```

**실무 인사이트**:
- 모든 질문에 RAG를 사용하면 **비용 증가 + 응답 속도 저하**
- 단순 질문("안녕하세요")은 retrieval 불필요
- HyDE는 실무에서 오히려 성능 저하 가능 (노트북에 명시됨)

### 5. Inline Helper Pattern

Day-02의 **모든 노트북**은 다음 헬퍼 함수를 포함:

```python
def create_openrouter_llm(model="openai/gpt-4.1-mini", temperature=0.3):
    """OpenRouter API 호환 LLM 생성"""
    api_key = os.getenv("OPENROUTER_API_KEY")
    base_url = os.getenv("OPENROUTER_API_BASE") or "https://openrouter.ai/api/v1"
    return ChatOpenAI(model=model, api_key=api_key, base_url=base_url, temperature=temperature)

def create_embedding_model(model="openai/text-embedding-3-small"):
    """OpenRouter API 호환 임베딩 모델"""
    api_key = os.getenv("OPENROUTER_API_KEY")
    base_url = os.getenv("OPENROUTER_API_BASE") or "https://openrouter.ai/api/v1"
    return OpenAIEmbeddings(model=model, api_key=api_key, base_url=base_url)
```

**왜 Inline인가?**
- 노트북 **독립성**: 각 노트북이 독립적으로 실행 가능
- **교육 목적**: 코드를 직접 보고 수정 가능
- **이식성**: Day-02 디렉토리만 복사하면 다른 환경에서도 실행

**주의**: Day-03부터는 `openrouter_llm.py` 모듈로 분리됨

---

## 실습 데이터

### 법률 문서 (law/ 디렉토리)

```
law/
├── 근로기준법(법률)(제20520호)(20250223).pdf          # 211 KB, 본 법
├── 근로기준법 시행령(대통령령)(제35276호)(20250223).pdf  # 158 KB, 시행령
└── 근로기준법 시행규칙(고용노동부령)(제00436호)(20250223).pdf # 111 KB, 시행규칙
```

**사용 사례**:
- 테이블 추출 연습 (조문 구조)
- 한국어 법률 용어 형태소 분석
- 메타데이터 필터링 (법률/시행령/시행규칙 구분)

### 금융 문서 (stock/ 디렉토리)

```
stock/
├── 20251110_industry_706576000.pdf  # 1.4 MB, 산업 분석 리포트
└── 20251110_market_823764000.pdf    # 583 KB, 시장 분석 리포트
```

**사용 사례**:
- 복잡한 테이블 및 차트 파싱
- 멀티모달 RAG (그래프 이미지 + 텍스트)
- 숫자 데이터 추출 및 검색

---

## 환경 설정

### 1. Python 환경

```bash
# 1) 저장소 root로 이동
cd /path/to/samsung_sds_2025_11

# 2) 의존성 설치 (uv 사용)
uv sync

# 3) Jupyter 실행
cd Day-02
uv run jupyter notebook
```

### 2. 환경 변수 설정 (.env)

Day-02 디렉토리에 `.env` 파일 생성:

```bash
# OpenRouter API (필수)
OPENROUTER_API_KEY=sk-or-v1-xxxxx
OPENROUTER_API_BASE=https://openrouter.ai/api/v1

# Upstage Document AI (선택 - 01_01에서 필요)
UPSTAGE_API_KEY=up-xxxxx

# LlamaParse (선택 - 01_01에서 필요)
LLAMA_CLOUD_API_KEY=llx-xxxxx

# LangSmith 추적 (선택)
LANGSMITH_API_KEY=lsv2_pt_xxxxx
LANGSMITH_TRACING=true
LANGSMITH_PROJECT=day2-rag-tutorial
```

**API 키 발급**:
- OpenRouter: https://openrouter.ai/keys
- Upstage: https://console.upstage.ai
- LlamaParse: https://cloud.llamaindex.ai

### 3. Qdrant 서버 실행

```bash
# Docker로 실행 (권장)
docker run -p 6333:6333 -p 6334:6334 \
  -v $(pwd)/qdrant_storage:/qdrant/storage:z \
  qdrant/qdrant

# 접속 확인
curl http://localhost:6333
```

**주의**: Qdrant는 **in-memory 모드**도 지원하지만, 데이터 영속성을 위해 Docker 사용 권장

### 4. TEI 서버 설정 (선택 - 02_03에서 필요)

`tei_url.txt`에 TEI 서버 엔드포인트 설정:

```
https://your-tei-server.com/
```

또는 로컬 TEI 서버 실행:

```bash
docker run -p 8000:8000 \
  --gpus all \
  ghcr.io/huggingface/text-embeddings-inference:latest \
  --model-id BAAI/bge-reranker-v2-m3
```

---

## 주요 아키텍처 패턴

### Pattern 1: 커스텀 Retriever 구현

`02_05_make_retrievers.ipynb`에서 배우는 패턴:

```python
from langchain_core.retrievers import BaseRetriever
from langchain_core.callbacks import CallbackManagerForRetrieverRun
from langchain_core.documents import Document

class CustomRetriever(BaseRetriever):
    vectorstore: Any
    k: int = 4

    def _get_relevant_documents(
        self,
        query: str,
        *,
        run_manager: CallbackManagerForRetrieverRun | None = None,
    ) -> list[Document]:
        # 검색 로직 구현
        return self.vectorstore.similarity_search(query, k=self.k)
```

**LangChain V1.0 변경사항**:
- 기존 `langchain.retrievers`의 구현체들이 `langchain-classic`으로 이동 (deprecated)
- 커스텀 Retriever 직접 구현 권장

### Pattern 2: Ensemble Retriever (RRF)

```python
def reciprocal_rank_fusion(
    results_list: list[list[tuple[Document, float]]],
    k: int = 60,
) -> list[tuple[Document, float]]:
    """여러 검색 결과를 RRF로 융합"""
    doc_scores = {}
    for results in results_list:
        for rank, (doc, _score) in enumerate(results, start=1):
            doc_id = hash(doc.page_content)
            rrf_score = 1.0 / (k + rank)
            doc_scores[doc_id] = doc_scores.get(doc_id, 0.0) + rrf_score
    return sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)
```

### Pattern 3: Kiwi 토크나이저 통합

```python
from kiwipiepy import Kiwi
from rank_bm25 import BM25Okapi

kiwi = Kiwi()
kiwi.add_user_word("근로기준법", "NNP", 10.0)  # 사용자 사전

def kiwi_tokenize(text: str) -> list[str]:
    tokens = kiwi.tokenize(text)
    return [
        t.form for t in tokens
        if t.tag in {"NNG", "NNP", "VV", "VA", "SL", "SN"}  # 품사 필터
    ]

# BM25 인덱싱
corpus_tokens = [kiwi_tokenize(doc) for doc in corpus]
bm25 = BM25Okapi(corpus_tokens)

# 검색
query_tokens = kiwi_tokenize(query)
scores = bm25.get_scores(query_tokens)
```

---

## Troubleshooting

### 문제 1: Qdrant 연결 실패

**증상**:
```
ConnectionRefusedError: [Errno 61] Connection refused
```

**해결**:
```bash
# Qdrant 서버 실행 확인
curl http://localhost:6333

# Docker 재시작
docker restart $(docker ps -q --filter ancestor=qdrant/qdrant)
```

### 문제 2: Kiwi 설치 오류 (M1/M2 Mac)

**증상**:
```
ERROR: Could not build wheels for kiwipiepy
```

**해결**:
```bash
# Rosetta 모드로 설치
arch -x86_64 uv pip install kiwipiepy

# 또는 Homebrew로 의존성 먼저 설치
brew install cmake
uv pip install kiwipiepy
```

### 문제 3: SPLADE-ko 모델 로드 실패

**증상**:
```
HTTPError: 403 Client Error
```

**해결**:
```bash
# HuggingFace CLI 로그인
huggingface-cli login

# 또는 환경 변수 설정
export HF_TOKEN=hf_xxxxx
```

### 문제 4: 노트북에서 임베딩 생성 속도 느림

**해결**:
```python
# batch_size 조정
embeddings = create_embedding_model()
embeddings.embed_documents(texts, show_progress_bar=True)  # 진행 상황 표시

# 또는 OpenRouter 대신 로컬 임베딩 모델 사용
from langchain_community.embeddings import HuggingFaceEmbeddings
embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-m3")
```

### 문제 5: Jupyter 노트북에서 tqdm 진행 막대 깨짐

**해결**:
```bash
uv pip install ipywidgets
jupyter nbextension enable --py widgetsnbextension
```

### 문제 6: "File content exceeds maximum tokens" 오류

**원인**: 일부 파싱된 문서가 너무 큼

**해결**:
```python
# 청킹 후 저장 시 크기 제한
chunks = text_splitter.split_documents(docs)
filtered_chunks = [c for c in chunks if len(c.page_content) < 10000]  # 10K 제한
```

---

## 참고 자료

### 공식 문서
- [Chonkie Chunking Library](https://docs.chonkie.ai/)
- [Qdrant Documentation](https://qdrant.tech/documentation/)
- [Kiwi 형태소 분석기](https://github.com/bab2min/kiwipiepy)
- [LangChain Retrievers](https://python.langchain.com/docs/how_to/#retrievers)

### Day-02 관련 README
- `readme/kiwi_readme.md`: Kiwi 심화 가이드
- `readme/opensource_ocr.md`: 오픈소스 OCR 목록

### 다음 단계
- **Day-03**: Multi-Agent Workflows (에이전트 패턴, 동적 컨텍스트 엔지니어링)
- **Day-04**: GraphRAG, Tool Calling, MCP 통합
- **Day-05**: Evaluation & Observability (Langfuse, RAGAS, DeepEval)

---

## 라이선스 및 주의사항

### 라이선스
- **PyMuPDF4LLM**: AGPL v3 (상업적 재배포 시 소스 공개 필요)
- **Docling**: MIT License (상업 사용 가능)
- **PaddleOCR**: Apache 2.0 (일부 프로젝트에서 중국 모델 사용 제한 가능)
- **Kiwi**: LGPL v3 / GPL v3 듀얼 라이선스

### 데이터 프라이버시
- **SaaS 파서 (Upstage, LlamaParse)**: 문서가 외부 서버로 전송됨
- **민감 문서**: 온프레미스 솔루션 (Docling, PyMuPDF) 사용 권장
- **API 비용**: Upstage/LlamaParse는 페이지당 과금

---

## 기여 및 피드백

문제 발견 시 Samsung SDS 강사진에게 문의하거나 프로젝트 리포지토리에 Issue를 등록해주세요.

**Happy Learning! 🚀**
