# Day 1: Text Context Engineering

## 목차

1. [학습 목표](#학습-목표)
2. [이론 섹션](#이론-섹션)
   - [1.1 Text Data의 맥락 단절 문제](#11-text-data의-맥락-단절-문제)
   - [1.2 맥락 보강 방법론](#12-맥락-보강-방법론)
   - [1.3 Contextual Embedding 전략](#13-contextual-embedding-전략)
   - [1.4 Query Construction 테크닉](#14-query-construction-테크닉)
   - [1.5 메모리 컨텍스트 관리](#15-메모리-컨텍스트-관리)
3. [실습 섹션](#실습-섹션)
4. [참고 자료](#참고-자료)
5. [학습 체크리스트](#학습-체크리스트)

---

## 학습 목표

본 Day를 완료하면 다음을 달성할 수 있습니다:

1. **Text Data의 맥락 단절 문제를 이해하고 해결 방법을 설명**할 수 있다
2. **Anthropic Contextual Retrieval과 Semantic Chunking을 구현**할 수 있다
3. **Hybrid Search (BM25 + Vector)를 구축**하여 검색 품질을 향상시킬 수 있다
4. **Query Construction 기법을 활용**하여 자연어를 구조화된 쿼리로 변환할 수 있다
5. **단기/장기 메모리 관리 시스템을 설계 및 구현**할 수 있다

**예상 학습 시간**: 4시간 (이론 2시간 + 실습 2시간)

---

## 이론 섹션

### 1.1 Text Data의 맥락 단절 문제

#### Chunking의 딜레마

**문제 정의**

LLM의 컨텍스트 윈도우는 제한적입니다:
- GPT-4 Turbo: 128K 토큰 (~96,000 단어)
- Claude 3.5 Sonnet: 200K 토큰 (~150,000 단어)

방대한 문서(예: 500페이지 기술 문서)를 전부 LLM에 전달할 수 없기 때문에, 문서를 작은 조각(chunk)으로 나누어야 합니다.

**Chunking의 Trade-off**

```
큰 Chunk (2000 토큰)
장점: 맥락 유지
단점: 관련 없는 정보 포함, 검색 정밀도 낮음

작은 Chunk (200 토큰)
장점: 정밀한 검색, 빠른 처리
단점: 맥락 손실, 문맥 이해 어려움
```

**실제 예시**

원본 문서:
```
제1장: 회사 소개
우리 회사는 1995년에 설립되어 AI 솔루션을 제공합니다.

제2장: 환불 정책
2.1 일반 제품
구매 후 14일 이내 환불 가능합니다.

2.2 소프트웨어 제품
다운로드 후에는 환불이 불가능합니다. 단, 기술적 문제가 있는 경우...
```

Chunk 1 (맥락 없음):
```
구매 후 14일 이내 환불 가능합니다.
```
→ 어떤 제품인지 알 수 없음

Chunk 2 (맥락 포함):
```
[문서: 고객 가이드 > 제2장: 환불 정책 > 2.1 일반 제품]
구매 후 14일 이내 환불 가능합니다.
```
→ 일반 제품에 대한 환불 정책임을 명확히 알 수 있음

#### 검색 품질 저하 원인

**원인 1: 독립적인 Chunk**

문서를 단순히 500자씩 잘라서 벡터화하면, 각 chunk는 전체 문서의 맥락을 잃어버립니다.

예시:
- 사용자 질문: "우리 회사의 소프트웨어 환불 정책은?"
- Chunk (맥락 없음): "다운로드 후에는 환불이 불가능합니다."
- 결과: "우리 회사"가 어느 회사인지, "소프트웨어"가 무엇을 의미하는지 모름

**원인 2: 의미적 유사도의 한계**

Vector Search는 의미적 유사도를 기반으로 하지만, 맥락이 없으면 잘못된 chunk를 검색할 수 있습니다.

예시:
- 질문: "iPhone 13 환불 가능한가요?"
- 잘못된 Chunk 검색: "구매 후 14일 이내 환불 가능합니다." (일반 제품)
- 올바른 Chunk: "iPhone은 개봉 후 7일 이내, 미개봉 시 14일 이내 환불..." (전자기기)

**원인 3: 키워드 미스매치**

사용자가 특정 키워드를 사용하는데, 문서에는 동의어나 다른 표현이 사용된 경우:
- 질문: "노트북 환불"
- 문서: "휴대용 컴퓨터 반품 정책"
- 결과: Vector Search로도 찾기 어려움

#### 인지과학적 관점: 사람은 어떻게 맥락을 보강하는가?

**인간의 독해 과정**

1. **전체 구조 파악**: 목차, 제목, 요약을 먼저 읽음
2. **계층적 이해**: 장 > 절 > 문단 > 문장 순서로 이해
3. **연결고리 형성**: 이전 내용과 연결하여 이해
4. **배경 지식 활용**: 도메인 지식을 활용하여 해석

**AI에 적용**

사람처럼 AI도 다음을 알아야 합니다:
- 이 chunk가 어느 문서의 어느 부분인지
- 이 chunk 앞뒤에는 무엇이 있는지
- 이 chunk의 주제는 무엇인지
- 이 chunk가 전체 문서에서 어떤 역할을 하는지

---

### 1.2 맥락 보강 방법론

#### Anthropic Contextual Retrieval

**배경 (2024년 9월 발표)**

Anthropic은 RAG(Retrieval-Augmented Generation) 시스템의 검색 실패율을 67% 개선하는 Contextual Retrieval 기법을 발표했습니다.

**핵심 아이디어**

각 chunk 앞에 "이 chunk가 속한 문서의 전체적인 맥락"을 요약하여 추가합니다.

**기법 상세**

1. **Chunk 생성**: 문서를 적절한 크기로 분할
2. **Context 생성**: 각 chunk에 대해 LLM에게 요청
   ```
   다음 문서와 chunk를 보고, 이 chunk의 맥락을 간단히 설명하세요.
   
   문서: {전체 문서}
   Chunk: {현재 chunk}
   
   설명 형식: "이 문서는 [전체 주제]에 관한 것이며, 이 섹션은 [chunk 주제]를 다룬다."
   ```
3. **Contextual Chunk 생성**: 생성된 맥락 + 원본 chunk
4. **Embedding**: Contextual Chunk를 벡터화하여 저장

**예시**

원본 Chunk:
```
구매 후 14일 이내 환불 가능합니다. 제품은 미개봉 상태여야 하며, 영수증이 필요합니다.
```

LLM이 생성한 Context:
```
이 문서는 전자상거래 플랫폼의 고객 서비스 가이드이며, 
이 섹션은 일반 제품에 대한 환불 정책을 설명합니다.
```

Contextual Chunk:
```
이 문서는 전자상거래 플랫폼의 고객 서비스 가이드이며, 
이 섹션은 일반 제품에 대한 환불 정책을 설명합니다.

구매 후 14일 이내 환불 가능합니다. 제품은 미개봉 상태여야 하며, 영수증이 필요합니다.
```

**성능 개선**

Anthropic의 실험 결과:
- 기존 RAG: 검색 실패율 49%
- Contextual Retrieval: 검색 실패율 5.7%
- **개선율: 67%**

**구현 비용**

- Context 생성: chunk당 약 $0.002 (GPT-4o-mini 기준)
- 1,000개 chunk: 약 $2
- 일회성 비용 (문서 업데이트 시에만 재생성)

#### Semantic Chunking: chonkie 라이브러리

**고정 크기 Chunking의 문제**

일반적인 Chunking 방법:
```python
# 고정 크기로 자르기
def fixed_chunking(text, chunk_size=500):
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
```

문제:
- 문장 중간에서 끊김
- 의미 단위를 무시
- 문단 경계 무시

**Semantic Chunking**

의미 기반으로 chunk를 나눕니다:
- 문장 경계에서 자르기
- 문단 경계 우선
- 주제 변경 지점 감지
- 최소/최대 크기 제약 내에서 유연하게 조정

**chonkie 라이브러리**

chonkie는 다양한 Semantic Chunking 전략을 제공합니다:

1. **SentenceChunker**: 문장 단위로 chunk 생성
2. **TokenChunker**: 토큰 기반 (Overlap 지원)
3. **SemanticChunker**: 의미 유사도 기반 (임베딩 활용)
4. **SDPMChunker**: 주제 변경 감지

**사용 예시**

```python
from chonkie import SemanticChunker

# Semantic Chunker 생성
chunker = SemanticChunker(
    chunk_size=512,  # 최대 토큰 수
    similarity_threshold=0.7  # 의미 유사도 임계값
)

# Chunking 수행
chunks = chunker.chunk(document_text)

# 결과
for i, chunk in enumerate(chunks):
    print(f"Chunk {i}: {len(chunk)} tokens")
    print(chunk[:100] + "...\n")
```

**장점**

- 의미 단위 유지
- 문장 중간에서 끊기지 않음
- 주제별로 묶임
- 검색 품질 향상

**단점**

- 처리 시간 증가 (임베딩 계산 필요)
- 일부 chunk는 크기가 불균등할 수 있음

#### Query Construction

**문제 정의**

사용자의 자연어 질문을 그대로 사용하면:
- 불필요한 단어 포함 ("저기", "좀", "혹시" 등)
- 구체적인 필터 조건을 놓침
- 의도가 명확하지 않음

**Query Construction이란?**

자연어 질문을 구조화된 쿼리로 변환하는 기법입니다.

**유형 1: Metadata Filtering**

자연어 질문에서 메타데이터 필터를 추출합니다.

예시:
```
질문: "2023년 이후에 작성된 AI 관련 문서를 찾아줘"

구조화된 쿼리:
{
  "query": "AI 문서",
  "filters": {
    "date": {"$gte": "2023-01-01"},
    "category": "AI"
  }
}
```

**유형 2: Text-to-SQL**

자연어 질문을 SQL 쿼리로 변환합니다.

예시:
```
질문: "지난달 매출 상위 5개 제품은?"

SQL:
SELECT product_name, SUM(sales) as total_sales
FROM sales
WHERE date >= '2024-10-01' AND date < '2024-11-01'
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 5
```

**유형 3: Query Expansion**

검색 품질 향상을 위해 쿼리를 확장합니다.

예시:
```
원본 질문: "노트북 환불"

확장된 쿼리:
- "노트북 환불"
- "랩탑 반품"
- "휴대용 컴퓨터 refund"
- "노트북 return policy"
```

**구현 방법**

LangChain의 Query Constructor를 활용:

```python
from langchain.chains.query_constructor.base import AttributeInfo
from langchain.retrievers.self_query.base import SelfQueryRetriever

# 메타데이터 정의
metadata_field_info = [
    AttributeInfo(
        name="date",
        description="문서 작성 날짜 (YYYY-MM-DD 형식)",
        type="string",
    ),
    AttributeInfo(
        name="category",
        description="문서 카테고리 (AI, 정책, 기술 등)",
        type="string",
    ),
]

# Self-Query Retriever 생성
retriever = SelfQueryRetriever.from_llm(
    llm=llm,
    vectorstore=vectorstore,
    document_contents="회사 문서",
    metadata_field_info=metadata_field_info,
)

# 자연어 질문으로 검색
results = retriever.get_relevant_documents(
    "2023년 이후 AI 관련 문서"
)
```

---

### 1.3 Contextual Embedding 전략

#### Basic Dense Embedding

**정의**

텍스트를 고정 차원의 벡터로 변환하는 가장 기본적인 방법입니다.

**주요 모델**

1. **OpenAI text-embedding-3-large**
   - 차원: 3072
   - 비용: $0.13 / 1M 토큰
   - 성능: MTEB 벤치마크 상위권

2. **OpenAI text-embedding-3-small**
   - 차원: 1536
   - 비용: $0.02 / 1M 토큰
   - 성능: 가성비 우수

3. **Cohere embed-v3**
   - 차원: 1024
   - 다국어 지원 우수
   - 압축 옵션 제공

**사용 예시**

```python
from openai import OpenAI

client = OpenAI()

def get_embedding(text, model="text-embedding-3-small"):
    text = text.replace("\n", " ")
    response = client.embeddings.create(
        input=[text],
        model=model
    )
    return response.data[0].embedding

# 사용
embedding = get_embedding("고객 서비스 정책 문서")
print(f"Embedding dimension: {len(embedding)}")  # 1536
```

**장점**
- 구현 간단
- 빠른 속도
- 저렴한 비용

**단점**
- 단일 벡터로 표현 → 정보 손실 가능
- 긴 텍스트의 미세한 의미 차이 표현 어려움

#### Multi-Vector Embedding: ColBERT

**기존 방식의 한계**

Dense Embedding은 전체 텍스트를 하나의 벡터로 압축합니다:
```
"고객은 구매 후 14일 이내에 환불을 요청할 수 있습니다."
→ [0.23, 0.45, 0.12, ..., 0.67]  # 1536차원 벡터 1개
```

문제: 각 단어의 의미가 섞여버림

**ColBERT의 아이디어**

각 토큰마다 별도의 벡터를 생성합니다:
```
"고객은" → [v1]
"구매" → [v2]
"후" → [v3]
"14일" → [v4]
"이내에" → [v5]
"환불을" → [v6]
...
```

**검색 방법: MaxSim**

질문의 각 토큰과 문서의 각 토큰을 비교하여 최대 유사도를 계산합니다.

```python
# 질문: "환불 기간은?"
query_tokens = ["환불", "기간은"]  # 각각 벡터

# 문서: "14일 이내 환불 가능"
doc_tokens = ["14일", "이내", "환불", "가능"]  # 각각 벡터

# MaxSim 계산
score = 0
for q_token in query_tokens:
    max_sim = max([similarity(q_token, d_token) for d_token in doc_tokens])
    score += max_sim

# "환불" 토큰은 문서의 "환불"과 높은 유사도
# "기간은" 토큰은 문서의 "14일", "이내"와 유사도 계산
```

**장점**
- 더 정밀한 검색
- 각 단어의 의미 보존
- Phrase-level matching 가능

**단점**
- 저장 공간 증가 (토큰 수 × 벡터 차원)
- 검색 속도 감소 (모든 토큰 비교)
- 구현 복잡도 증가

**사용 예시 (RAGatouille 라이브러리)**

```python
from ragatouille import RAGPretrainedModel

# ColBERT 모델 로드
RAG = RAGPretrainedModel.from_pretrained("colbert-ir/colbertv2.0")

# 문서 인덱싱
RAG.index(
    collection=documents,
    index_name="my_index",
    max_document_length=256,
)

# 검색
results = RAG.search(
    query="환불 기간",
    k=5
)

for result in results:
    print(f"Score: {result['score']}")
    print(f"Text: {result['content']}\n")
```

#### Hybrid Search: BM25 + Vector

**왜 Hybrid인가?**

**Vector Search의 강점**:
- 의미적 유사도 (semantic similarity)
- 동의어, 유사 표현 검색 가능
- 예: "노트북" 검색 → "랩탑", "휴대용 컴퓨터"도 찾음

**Vector Search의 약점**:
- 정확한 키워드 매칭 어려움
- 예: "iPhone 13" 검색 → "iPhone 12", "iPhone 14"도 유사하다고 판단

**BM25의 강점**:
- 정확한 키워드 매칭
- 용어 빈도(TF) 고려
- 문서 길이 정규화

**BM25의 약점**:
- 동의어 검색 불가
- 의미적 유사성 판단 불가

**Hybrid Search = BM25 + Vector**

두 방법의 장점을 결합합니다:
1. BM25로 키워드 기반 검색
2. Vector로 의미 기반 검색
3. 두 결과를 결합 (Reciprocal Rank Fusion)

**Reciprocal Rank Fusion (RRF)**

각 검색 방법의 순위를 결합하는 알고리즘입니다.

```python
def reciprocal_rank_fusion(bm25_results, vector_results, k=60):
    """
    RRF 알고리즘
    score = sum(1 / (k + rank))
    """
    scores = {}
    
    # BM25 결과 점수 계산
    for rank, doc in enumerate(bm25_results, start=1):
        doc_id = doc['id']
        scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank)
    
    # Vector 결과 점수 계산
    for rank, doc in enumerate(vector_results, start=1):
        doc_id = doc['id']
        scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank)
    
    # 점수순으로 정렬
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return ranked
```

**구현 예시**

```python
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
import numpy as np

# 준비
documents = [...]  # 문서 리스트
model = SentenceTransformer('all-MiniLM-L6-v2')

# BM25 인덱스 생성
tokenized_docs = [doc.split() for doc in documents]
bm25 = BM25Okapi(tokenized_docs)

# Vector 인덱스 생성
doc_embeddings = model.encode(documents)

def hybrid_search(query, top_k=5):
    # 1. BM25 검색
    tokenized_query = query.split()
    bm25_scores = bm25.get_scores(tokenized_query)
    bm25_top = np.argsort(bm25_scores)[-top_k:][::-1]
    
    # 2. Vector 검색
    query_embedding = model.encode([query])[0]
    vector_scores = np.dot(doc_embeddings, query_embedding)
    vector_top = np.argsort(vector_scores)[-top_k:][::-1]
    
    # 3. RRF 결합
    bm25_results = [{'id': idx, 'rank': rank+1} 
                    for rank, idx in enumerate(bm25_top)]
    vector_results = [{'id': idx, 'rank': rank+1} 
                      for rank, idx in enumerate(vector_top)]
    
    final_scores = reciprocal_rank_fusion(bm25_results, vector_results)
    
    # 상위 k개 반환
    return [documents[doc_id] for doc_id, _ in final_scores[:top_k]]

# 사용
results = hybrid_search("iPhone 13 환불", top_k=5)
```

**성능 개선**

실험 결과 (평균):
- BM25만: Recall@10 = 0.65
- Vector만: Recall@10 = 0.72
- Hybrid: Recall@10 = 0.84
- **약 15% 개선**

---

### 1.4 Query Construction 테크닉

#### 자연어 → 구조화된 쿼리 변환

**필요성**

사용자 질문:
```
"지난주에 올라온 AI 관련 기술 문서 중에서 Python 예제가 있는 거 찾아줘"
```

이를 그대로 Vector Search에 넣으면:
- "지난주", "올라온" 등 불필요한 단어 포함
- "Python 예제" 필터 조건이 명확하지 않음

구조화된 쿼리:
```python
{
    "query": "AI 기술 문서 Python",
    "filters": {
        "date": {"$gte": "2024-11-16", "$lt": "2024-11-23"},
        "category": "기술",
        "has_code_example": True,
        "language": "Python"
    }
}
```

#### Metadata Filtering 자동 생성

**LangChain Self-Query Retriever**

```python
from langchain.chains.query_constructor.base import AttributeInfo
from langchain.retrievers.self_query.base import SelfQueryRetriever
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

# 메타데이터 스키마 정의
metadata_field_info = [
    AttributeInfo(
        name="date",
        description="문서 작성 날짜 (YYYY-MM-DD 형식)",
        type="string",
    ),
    AttributeInfo(
        name="category",
        description="문서 카테고리 (기술, 정책, 마케팅 등)",
        type="string",
    ),
    AttributeInfo(
        name="author",
        description="문서 작성자",
        type="string",
    ),
    AttributeInfo(
        name="has_code_example",
        description="코드 예제 포함 여부",
        type="boolean",
    ),
]

# VectorStore 준비
vectorstore = Chroma(
    collection_name="documents",
    embedding_function=OpenAIEmbeddings()
)

# Self-Query Retriever 생성
llm = ChatOpenAI(temperature=0)
retriever = SelfQueryRetriever.from_llm(
    llm=llm,
    vectorstore=vectorstore,
    document_contents="회사 기술 문서",
    metadata_field_info=metadata_field_info,
    verbose=True
)

# 자연어 질문
query = "지난주 Python 예제가 있는 AI 문서"
results = retriever.get_relevant_documents(query)

# 내부적으로 생성되는 쿼리 (verbose=True로 확인 가능)
# filter: {'date': {'$gte': '2024-11-16'}, 'has_code_example': True}
# query: "AI Python"
```

#### Text-to-SQL 쿼리 생성

**기본 예시**

```python
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate

# 스키마 정의
schema = """
테이블: sales
컬럼:
- id (INTEGER): 판매 ID
- product_name (VARCHAR): 제품명
- sales_amount (DECIMAL): 판매 금액
- date (DATE): 판매 날짜
- category (VARCHAR): 제품 카테고리
"""

# Text-to-SQL 프롬프트
prompt = PromptTemplate(
    input_variables=["schema", "question"],
    template="""
다음 데이터베이스 스키마를 참고하여 SQL 쿼리를 작성하세요.

{schema}

질문: {question}

SQL 쿼리만 출력하세요 (설명 없이).
""",
)

llm = ChatOpenAI(model="gpt-4", temperature=0)
chain = prompt | llm

# 질문
question = "지난달 매출 상위 5개 제품과 각각의 매출액을 알려줘"
response = chain.invoke({"schema": schema, "question": question})

# 생성된 SQL
sql_query = response.content
print(sql_query)
```

출력:
```sql
SELECT product_name, SUM(sales_amount) as total_sales
FROM sales
WHERE date >= DATE_SUB(CURDATE(), INTERVAL 1 MONTH)
  AND date < DATE_SUB(CURDATE(), INTERVAL 0 MONTH)
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 5;
```

#### Query Expansion (쿼리 확장)

**다중 쿼리 생성**

하나의 질문을 여러 관점에서 재해석합니다.

```python
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

prompt = PromptTemplate(
    input_variables=["question"],
    template="""
다음 질문을 3가지 다른 방식으로 재구성하세요.
각 질문은 다른 관점이나 다른 표현을 사용해야 합니다.

원본 질문: {question}

재구성된 질문들:
1.
2.
3.
""",
)

llm = ChatOpenAI(temperature=0.7)
chain = prompt | llm

# 원본 질문
question = "노트북 환불 정책"

response = chain.invoke({"question": question})
expanded_queries = response.content

# 결과:
# 1. 랩탑 구매 후 반품 가능한 조건은?
# 2. 휴대용 컴퓨터 환불 받는 방법
# 3. 노트북 구입 취소 및 환불 절차

# 각 쿼리로 검색 후 결과 통합
all_results = []
for query in [question] + expanded_queries.split('\n')[1:4]:
    results = vectorstore.similarity_search(query, k=3)
    all_results.extend(results)

# 중복 제거 및 재순위화
unique_results = deduplicate_and_rerank(all_results)
```

---

### 1.5 메모리 컨텍스트 관리

#### 단기 기억 (Short-Term Memory)

**정의**

현재 대화 세션 동안 유지되는 정보입니다:
- 최근 대화 내역 (3-10턴)
- 현재 작업 상태
- Tool 호출 결과

**오해: 모든 턴을 저장?**

많은 사람들이 단기 기억을 "모든 대화 턴 저장"으로 오해합니다. 하지만:
- Token 제한: 너무 많은 대화 내역은 컨텍스트 윈도우 초과
- 관련성 저하: 오래된 대화는 현재 주제와 무관할 수 있음
- Tool Message 폭발: Function call 결과가 과도하게 쌓임

**올바른 접근: 주제별 저장**

대화를 주제별로 구분하고, 현재 주제와 관련된 것만 유지합니다.

예시:
```
턴 1-5: 환불 정책에 대한 질문 → 주제 A
턴 6-8: 배송 정책에 대한 질문 → 주제 B (새로운 주제)
턴 9-10: 다시 환불에 대한 질문 → 주제 A 재개

메모리 관리:
- 턴 6에서 주제 변경 감지 → 턴 1-5 요약하여 압축
- 턴 9에서 주제 A 재개 → 요약본 + 턴 6-8만 유지
```

**Tool Message 관리**

Function call 결과는 매우 길 수 있습니다:
```python
# Tool 호출
get_customer_history(customer_id="C123")

# 결과 (10KB)
{
    "purchases": [...100개 항목...],
    "returns": [...50개 항목...],
    ...
}
```

이를 그대로 메모리에 유지하면 Token이 빠르게 소진됩니다.

**해결책**:
1. **요약**: LLM으로 Tool 결과 요약
   ```
   원본: 100개 구매 기록
   요약: "고객은 주로 전자제품을 구매하며, 평균 구매 금액은 50만원"
   ```

2. **필터링**: 현재 질문과 관련된 부분만 유지
   ```
   질문: "최근 구매 내역은?"
   Tool 결과: 전체 100개 → 최근 5개만 유지
   ```

3. **제거**: 오래된 Tool Message 삭제
   ```
   5턴 이전의 Tool Message는 삭제
   ```

**LangChain 구현**

```python
from langchain.memory import ConversationBufferWindowMemory

# 최근 5턴만 유지
memory = ConversationBufferWindowMemory(
    k=5,
    return_messages=True,
    memory_key="chat_history"
)

# Tool Message 필터링
class FilteredMemory(ConversationBufferWindowMemory):
    def save_context(self, inputs, outputs):
        # Tool Message인 경우 요약
        if outputs.get("tool_message"):
            outputs["tool_message"] = summarize(outputs["tool_message"])
        super().save_context(inputs, outputs)
```

#### 장기 기억 (Long-Term Memory)

**정의**

여러 세션에 걸쳐 유지되는 정보입니다:
- 사용자 프로필
- 선호도 및 패턴
- 중요한 이전 대화 내용
- 도메인 지식

**핵심 과제: "무엇을 기억할 것인가?"**

모든 것을 저장할 수 없기 때문에 선별이 필요합니다.

**저장 기준**

1. **사용자 프로필 정보**
   - 이름, 선호도, 관심사
   - 예: "사용자는 Python 개발자이며 Django를 선호함"

2. **명시적 요청**
   - 사용자가 "기억해줘"라고 요청한 내용
   - 예: "내 생일은 3월 15일이야"

3. **중요한 결정이나 사실**
   - 프로젝트 관련 중요 결정사항
   - 예: "프로젝트 마감일은 12월 31일"

4. **반복되는 패턴**
   - 자주 묻는 질문이나 작업
   - 예: "매일 아침 9시에 일일 리포트 요청"

**저장하지 말아야 할 것**

- 일시적인 대화 ("안녕하세요", "감사합니다")
- 민감한 개인정보 (비밀번호, 카드번호)
- 너무 구체적인 일회성 정보

**저장소 선택: VectorDB vs GraphDB vs SQL**

| 저장소 | 적합한 경우 | 예시 |
|--------|-------------|------|
| VectorDB | 의미 기반 검색 필요 | "사용자가 이전에 Python에 대해 뭐라고 했지?" |
| GraphDB | 관계 정보 중요 | "사용자 A와 B의 공통 관심사는?" |
| SQL DB | 구조화된 데이터 | "사용자의 구매 내역, 포인트 잔액" |
| File System | 대용량 데이터 | "대화 전체 로그" |

**VectorDB 예시 (가장 일반적)**

```python
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
from langchain.memory import VectorStoreRetrieverMemory

# VectorStore 생성
vectorstore = Chroma(
    collection_name="user_memory",
    embedding_function=OpenAIEmbeddings()
)

# Long-Term Memory
long_term_memory = VectorStoreRetrieverMemory(
    retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
    memory_key="long_term_context"
)

# 저장
long_term_memory.save_context(
    {"input": "내 생일은 3월 15일이야"},
    {"output": "알겠습니다. 생일을 기억하겠습니다."}
)

# 검색
relevant_memories = long_term_memory.load_memory_variables(
    {"input": "내 생일이 언제지?"}
)
```

**사전 정의된 지식 체계**

Persona 챗봇의 경우, 저장할 정보를 사전에 정의합니다:

```python
memory_schema = {
    "user_profile": {
        "name": str,
        "job": str,
        "interests": list[str],
    },
    "preferences": {
        "communication_style": str,  # "formal" or "casual"
        "language": str,
        "timezone": str,
    },
    "important_dates": {
        "birthday": str,
        "anniversary": str,
    },
    "project_info": {
        "current_projects": list[str],
        "deadlines": dict[str, str],
    }
}

# 대화 중 정보 추출 및 업데이트
def extract_and_save_memory(conversation):
    """LLM을 사용하여 대화에서 저장할 정보 추출"""
    prompt = f"""
    다음 대화에서 사용자에 대한 정보를 추출하세요.
    저장해야 할 정보만 JSON 형식으로 출력하세요.
    
    스키마: {memory_schema}
    대화: {conversation}
    """
    
    extracted_info = llm.invoke(prompt)
    
    # VectorDB에 저장
    save_to_memory(extracted_info)
```

#### 단기 + 장기 메모리 통합

**전체 아키텍처**

```
[사용자 질문]
     ↓
[장기 메모리 검색] ← VectorDB에서 관련 기억 조회
     ↓
[단기 메모리 로드] ← 최근 대화 내역
     ↓
[컨텍스트 구성] = 장기 기억 + 단기 기억 + 질문
     ↓
[LLM 호출]
     ↓
[응답 생성]
     ↓
[메모리 업데이트] → 중요 정보는 장기 메모리에 저장
```

**구현 예시**

```python
from langchain.memory import CombinedMemory, ConversationBufferWindowMemory
from langchain.memory import VectorStoreRetrieverMemory

# 단기 메모리
short_term = ConversationBufferWindowMemory(
    k=5,
    memory_key="chat_history",
    return_messages=True
)

# 장기 메모리
long_term = VectorStoreRetrieverMemory(
    retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
    memory_key="long_term_context",
)

# 통합
combined_memory = CombinedMemory(memories=[short_term, long_term])

# 대화
from langchain.chains import ConversationChain

conversation = ConversationChain(
    llm=llm,
    memory=combined_memory,
    verbose=True
)

# 사용
response = conversation.predict(input="내 생일이 언제지?")
# → 장기 메모리에서 "생일은 3월 15일" 검색
# → 단기 메모리에서 최근 대화 로드
# → 통합하여 응답 생성
```

---

## 실습 섹션

### 실습 1-1: chonkie를 활용한 Semantic Chunking

**목표**: 고정 크기 chunking과 semantic chunking의 차이를 비교하고, 검색 품질 향상을 확인합니다.

**준비사항**

```bash
pip install chonkie sentence-transformers
```

**단계별 구현**

```python
# 1. 샘플 문서 준비
sample_document = """
제1장: 회사 소개

우리 회사는 1995년에 설립되어 30년간 IT 솔루션을 제공해왔습니다. 
주요 사업 분야는 AI, 클라우드, 사이버보안입니다.

제2장: 제품 정책

2.1 환불 정책

일반 제품의 경우 구매 후 14일 이내 환불이 가능합니다. 
제품은 미개봉 상태여야 하며, 영수증이 필요합니다.

전자제품의 경우 개봉 후에는 환불이 불가능합니다. 
다만 기술적 결함이 있는 경우 교환이 가능합니다.

2.2 배송 정책

국내 배송은 2-3일 소요됩니다. 
제주도 및 도서산간 지역은 추가 배송비가 발생합니다.

제3장: 고객 지원

고객 문의는 1588-XXXX로 연락주시거나 
이메일 support@company.com으로 보내주세요.
"""

# 2. 고정 크기 Chunking
def fixed_size_chunking(text, chunk_size=100):
    """100자씩 고정 크기로 자르기"""
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunk = text[i:i+chunk_size]
        chunks.append(chunk)
    return chunks

fixed_chunks = fixed_size_chunking(sample_document)

print("=== 고정 크기 Chunking ===")
for i, chunk in enumerate(fixed_chunks):
    print(f"\nChunk {i}:")
    print(chunk)
    print(f"길이: {len(chunk)} 문자")

# 3. Semantic Chunking
from chonkie import SentenceChunker

# SentenceChunker: 문장 단위로 chunk 생성
chunker = SentenceChunker(
    tokenizer="gpt2",
    chunk_size=100,  # 토큰 기준
    chunk_overlap=10
)

semantic_chunks = chunker.chunk(sample_document)

print("\n=== Semantic Chunking ===")
for i, chunk in enumerate(semantic_chunks):
    print(f"\nChunk {i}:")
    print(chunk.text)
    print(f"토큰 수: {chunk.token_count}")

# 4. 검색 품질 비교
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

# 질문
query = "전자제품 환불 가능한가요?"

# 고정 크기 chunk 검색
fixed_embeddings = model.encode(fixed_chunks)
query_embedding = model.encode(query)
fixed_scores = util.cos_sim(query_embedding, fixed_embeddings)[0]

print("\n=== 고정 크기 Chunking 검색 결과 ===")
for idx in fixed_scores.argsort(descending=True)[:3]:
    print(f"Score: {fixed_scores[idx]:.4f}")
    print(f"Chunk: {fixed_chunks[idx][:100]}...\n")

# Semantic chunk 검색
semantic_texts = [chunk.text for chunk in semantic_chunks]
semantic_embeddings = model.encode(semantic_texts)
semantic_scores = util.cos_sim(query_embedding, semantic_embeddings)[0]

print("\n=== Semantic Chunking 검색 결과 ===")
for idx in semantic_scores.argsort(descending=True)[:3]:
    print(f"Score: {semantic_scores[idx]:.4f}")
    print(f"Chunk: {semantic_texts[idx][:100]}...\n")
```

**예상 결과**

- 고정 크기: 문장 중간에서 끊어져 "전자제품의 경우 개봉 후에는 환불이 불"처럼 불완전한 chunk 생성
- Semantic: 완전한 문장 단위로 chunk 생성, "전자제품의 경우 개봉 후에는 환불이 불가능합니다." 전체 포함
- 검색 점수: Semantic chunking이 더 높은 유사도 점수

**분석**

Semantic chunking이 검색 품질이 더 좋은 이유:
1. 완전한 문장 → 의미 온전히 유지
2. 문맥 보존 → 임베딩 품질 향상
3. 관련 문장 그룹화 → 정보 밀도 증가

---

### 실습 1-2: Contextual Retrieval 구현

**목표**: Anthropic의 Contextual Retrieval 기법을 구현하고 검색 정확도 개선을 확인합니다.

**단계별 구현**

```python
from openai import OpenAI
from sentence_transformers import SentenceTransformer, util
import numpy as np

client = OpenAI()
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

# 1. 문서 및 Chunk 준비
document = """
XYZ 전자상거래 플랫폼 고객 서비스 가이드

제1장: 환불 정책
일반 제품은 구매 후 14일 이내 환불 가능합니다.
전자제품은 개봉 후 환불 불가하며, 기술적 결함 시 교환 가능합니다.
"""

chunks = [
    "일반 제품은 구매 후 14일 이내 환불 가능합니다.",
    "전자제품은 개봉 후 환불 불가하며, 기술적 결함 시 교환 가능합니다.",
]

# 2. Context 생성 함수
def generate_context(document, chunk):
    """LLM을 사용하여 chunk의 맥락 생성"""
    prompt = f"""
다음 문서와 chunk를 보고, 이 chunk의 맥락을 1-2문장으로 간단히 설명하세요.

문서:
{document}

Chunk:
{chunk}

형식: "이 문서는 [주제]에 관한 것이며, 이 섹션은 [내용]을 다룬다."
맥락 설명:"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    
    return response.choices[0].message.content

# 3. Contextual Chunks 생성
contextual_chunks = []

for chunk in chunks:
    context = generate_context(document, chunk)
    contextual_chunk = f"{context}\n\n{chunk}"
    contextual_chunks.append(contextual_chunk)
    
    print(f"원본 Chunk:\n{chunk}\n")
    print(f"Context:\n{context}\n")
    print(f"Contextual Chunk:\n{contextual_chunk}\n")
    print("-" * 80 + "\n")

# 4. 검색 실험
query = "전자제품 환불 가능한가요?"

# 4-1. 일반 Chunk로 검색
print("=== 일반 Chunk 검색 ===")
chunk_embeddings = embedding_model.encode(chunks)
query_embedding = embedding_model.encode(query)
scores = util.cos_sim(query_embedding, chunk_embeddings)[0]

for i, score in enumerate(scores):
    print(f"Chunk {i}: {score:.4f}")
    print(chunks[i])
    print()

# 4-2. Contextual Chunk로 검색
print("=== Contextual Chunk 검색 ===")
contextual_embeddings = embedding_model.encode(contextual_chunks)
contextual_scores = util.cos_sim(query_embedding, contextual_embeddings)[0]

for i, score in enumerate(contextual_scores):
    print(f"Chunk {i}: {score:.4f}")
    print(contextual_chunks[i])
    print()

# 5. 성능 비교
print("=== 성능 비교 ===")
print(f"일반 Chunk 최고 점수: {scores.max():.4f}")
print(f"Contextual Chunk 최고 점수: {contextual_scores.max():.4f}")
print(f"개선율: {((contextual_scores.max() - scores.max()) / scores.max() * 100):.2f}%")
```

**예상 결과**

```
생성된 Context 예시:
"이 문서는 XYZ 전자상거래 플랫폼의 고객 서비스 가이드이며, 
 이 섹션은 전자제품의 환불 및 교환 정책을 다룬다."

검색 점수:
- 일반 Chunk: 0.65
- Contextual Chunk: 0.82
- 개선율: 26%
```

**분석**

Contextual Retrieval이 더 나은 이유:
1. "전자상거래 플랫폼"이라는 맥락 정보 추가
2. "환불 및 교환 정책"이라는 주제 명시
3. 질문의 "환불 가능한가요?"와 맥락의 "환불 정책" 매칭

---

### 실습 1-3: Hybrid Search 구축

**목표**: BM25와 Vector Search를 결합한 Hybrid Search를 구현하고 각 방법의 장단점을 비교합니다.

**준비사항**

```bash
pip install rank-bm25 sentence-transformers
```

**단계별 구현**

```python
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
import numpy as np

# 1. 문서 준비
documents = [
    "iPhone 13은 구매 후 14일 이내 환불 가능합니다.",
    "Samsung Galaxy는 개봉 후에도 7일 이내 환불 가능합니다.",
    "일반 제품은 구매 후 30일 이내 환불 가능합니다.",
    "전자제품의 환불 정책은 제조사마다 다릅니다.",
    "Apple 제품은 Apple Store에서 구매 시 특별 환불 정책이 적용됩니다.",
]

# 2. BM25 인덱스 생성
tokenized_docs = [doc.split() for doc in documents]
bm25 = BM25Okapi(tokenized_docs)

# 3. Vector 인덱스 생성
model = SentenceTransformer('all-MiniLM-L6-v2')
doc_embeddings = model.encode(documents)

# 4. Reciprocal Rank Fusion 구현
def reciprocal_rank_fusion(rankings_list, k=60):
    """
    여러 랭킹 리스트를 RRF로 결합
    
    Args:
        rankings_list: [(doc_id, score), ...] 리스트의 리스트
        k: RRF 파라미터 (기본값 60)
    
    Returns:
        결합된 랭킹 [(doc_id, score), ...]
    """
    fused_scores = {}
    
    for rankings in rankings_list:
        for rank, (doc_id, _) in enumerate(rankings, start=1):
            if doc_id not in fused_scores:
                fused_scores[doc_id] = 0
            fused_scores[doc_id] += 1 / (k + rank)
    
    # 점수 순으로 정렬
    sorted_results = sorted(
        fused_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )
    
    return sorted_results

# 5. 검색 함수들
def bm25_search(query, top_k=3):
    """BM25 검색"""
    tokenized_query = query.split()
    scores = bm25.get_scores(tokenized_query)
    top_indices = np.argsort(scores)[-top_k:][::-1]
    return [(idx, scores[idx]) for idx in top_indices]

def vector_search(query, top_k=3):
    """Vector 검색"""
    query_embedding = model.encode([query])[0]
    scores = np.dot(doc_embeddings, query_embedding)
    top_indices = np.argsort(scores)[-top_k:][::-1]
    return [(idx, scores[idx]) for idx in top_indices]

def hybrid_search(query, top_k=3):
    """Hybrid 검색 (BM25 + Vector + RRF)"""
    bm25_results = bm25_search(query, top_k=top_k)
    vector_results = vector_search(query, top_k=top_k)
    
    # RRF로 결합
    fused_results = reciprocal_rank_fusion([bm25_results, vector_results])
    
    return fused_results[:top_k]

# 6. 실험: 다양한 쿼리로 테스트
queries = [
    "iPhone 13 환불",
    "삼성 갤럭시 반품",
    "애플 제품 환불 정책",
]

for query in queries:
    print(f"\n{'='*80}")
    print(f"Query: {query}")
    print(f"{'='*80}\n")
    
    # BM25 결과
    print("--- BM25 Results ---")
    bm25_results = bm25_search(query)
    for doc_id, score in bm25_results:
        print(f"Score: {score:.4f} | Doc: {documents[doc_id]}")
    
    # Vector 결과
    print("\n--- Vector Search Results ---")
    vector_results = vector_search(query)
    for doc_id, score in vector_results:
        print(f"Score: {score:.4f} | Doc: {documents[doc_id]}")
    
    # Hybrid 결과
    print("\n--- Hybrid Search Results ---")
    hybrid_results = hybrid_search(query)
    for doc_id, score in hybrid_results:
        print(f"Score: {score:.4f} | Doc: {documents[doc_id]}")
    print()

# 7. 성능 분석
print("\n=== 성능 분석 ===\n")

# 정답 레이블 (수동으로 정의)
ground_truth = {
    "iPhone 13 환불": 0,  # "iPhone 13은 구매 후..."
    "삼성 갤럭시 반품": 1,  # "Samsung Galaxy는..."
    "애플 제품 환불 정책": 4,  # "Apple 제품은..."
}

correct_bm25 = 0
correct_vector = 0
correct_hybrid = 0

for query, answer_idx in ground_truth.items():
    bm25_top1 = bm25_search(query)[0][0]
    vector_top1 = vector_search(query)[0][0]
    hybrid_top1 = hybrid_search(query)[0][0]
    
    if bm25_top1 == answer_idx:
        correct_bm25 += 1
    if vector_top1 == answer_idx:
        correct_vector += 1
    if hybrid_top1 == answer_idx:
        correct_hybrid += 1

print(f"BM25 Accuracy: {correct_bm25}/{len(ground_truth)} = {correct_bm25/len(ground_truth)*100:.1f}%")
print(f"Vector Accuracy: {correct_vector}/{len(ground_truth)} = {correct_vector/len(ground_truth)*100:.1f}%")
print(f"Hybrid Accuracy: {correct_hybrid}/{len(ground_truth)} = {correct_hybrid/len(ground_truth)*100:.1f}%")
```

**예상 결과**

```
Query: iPhone 13 환불

--- BM25 Results ---
Score: 2.1234 | Doc: iPhone 13은 구매 후 14일 이내 환불 가능합니다.
(정확한 키워드 매칭으로 높은 점수)

--- Vector Search Results ---
Score: 0.8123 | Doc: Apple 제품은 Apple Store에서...
(의미적 유사도는 높지만 정확한 제품은 아님)

--- Hybrid Search Results ---
Score: 0.0234 | Doc: iPhone 13은 구매 후 14일 이내 환불 가능합니다.
(두 방법의 장점 결합하여 정확한 문서 검색)

최종 Accuracy:
- BM25: 66.7%
- Vector: 66.7%
- Hybrid: 100%
```

**분석**

Hybrid Search의 장점:
1. 키워드 매칭 (BM25) + 의미 이해 (Vector)
2. "iPhone 13" 같은 정확한 용어는 BM25가 잘 찾음
3. "애플 제품" 같은 일반적 표현은 Vector가 잘 찾음
4. RRF로 두 결과를 균형있게 결합

---

### 실습 1-4: 단기/장기 메모리 분리 챗봇

**목표**: 단기 메모리(최근 대화)와 장기 메모리(사용자 프로필)를 분리하여 관리하는 챗봇을 구현합니다.

**준비사항**

```bash
pip install langchain langchain-openai chromadb
```

**단계별 구현**

```python
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.memory import ConversationBufferWindowMemory
from langchain.vectorstores import Chroma
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.schema import SystemMessage, HumanMessage, AIMessage
import os

# 1. 설정
os.environ["OPENAI_API_KEY"] = "your-api-key"
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# 2. 단기 메모리 (최근 5턴)
short_term_memory = ConversationBufferWindowMemory(
    k=5,
    return_messages=True,
    memory_key="chat_history"
)

# 3. 장기 메모리 (VectorDB)
embeddings = OpenAIEmbeddings()
long_term_vectorstore = Chroma(
    collection_name="user_memory",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# 4. 장기 메모리 저장 함수
def save_to_long_term_memory(key, value):
    """중요한 정보를 장기 메모리에 저장"""
    text = f"{key}: {value}"
    long_term_vectorstore.add_texts(
        texts=[text],
        metadatas=[{"key": key, "value": value}]
    )
    print(f"[장기 메모리 저장] {key}: {value}")

# 5. 장기 메모리 검색 함수
def search_long_term_memory(query, k=3):
    """관련 장기 메모리 검색"""
    results = long_term_vectorstore.similarity_search(query, k=k)
    return [doc.page_content for doc in results]

# 6. 대화 진행 함수
def chat(user_input):
    """사용자 입력을 받아 응답 생성"""
    
    # 6-1. 장기 메모리 검색
    long_term_context = search_long_term_memory(user_input)
    
    # 6-2. 프롬프트 구성
    system_message = """당신은 도움이 되는 AI 어시스턴트입니다.
사용자에 대한 장기 기억과 최근 대화 내역을 참고하여 답변하세요.

[장기 기억]
{long_term_context}

대화 중 사용자가 명시적으로 "기억해줘" 또는 중요한 개인정보를 말하면,
응답 마지막에 [SAVE:키:값] 형식으로 표시하세요.

예: "내 생일은 3월 15일이야" → [SAVE:생일:3월 15일]
"""
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_message),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}")
    ])
    
    # 6-3. 대화 히스토리 로드
    history = short_term_memory.load_memory_variables({})
    chat_history = history.get("chat_history", [])
    
    # 6-4. LLM 호출
    messages = prompt.format_messages(
        long_term_context="\n".join(long_term_context) if long_term_context else "없음",
        chat_history=chat_history,
        input=user_input
    )
    
    response = llm.invoke(messages)
    response_text = response.content
    
    # 6-5. [SAVE:키:값] 파싱 및 장기 메모리 저장
    if "[SAVE:" in response_text:
        # [SAVE:키:값] 추출
        import re
        matches = re.findall(r'\[SAVE:(.*?):(.*?)\]', response_text)
        for key, value in matches:
            save_to_long_term_memory(key.strip(), value.strip())
        
        # [SAVE:...] 제거
        response_text = re.sub(r'\[SAVE:.*?\]', '', response_text).strip()
    
    # 6-6. 단기 메모리 업데이트
    short_term_memory.save_context(
        {"input": user_input},
        {"output": response_text}
    )
    
    return response_text

# 7. 대화 시뮬레이션
conversations = [
    "안녕하세요!",
    "내 이름은 홍길동이고, Python 개발자야. 이거 기억해줘.",
    "내 생일은 3월 15일이야.",
    "내가 좋아하는 프로그래밍 언어는?",  # 장기 메모리 활용
    "오늘 날씨가 좋네요.",
    "저번에 말한 내 이름이 뭐였지?",  # 단기 메모리만으로는 부족 (5턴 초과)
]

print("=== 챗봇 대화 시작 ===\n")

for i, user_input in enumerate(conversations, 1):
    print(f"사용자 (턴 {i}): {user_input}")
    response = chat(user_input)
    print(f"AI: {response}\n")
    print("-" * 80 + "\n")

# 8. 메모리 상태 확인
print("\n=== 메모리 상태 확인 ===\n")

# 단기 메모리 (최근 5턴만)
print("--- 단기 메모리 (최근 5턴) ---")
history = short_term_memory.load_memory_variables({})
for msg in history["chat_history"]:
    print(f"{msg.type}: {msg.content}")

print("\n--- 장기 메모리 ---")
# 장기 메모리 전체 조회
all_memories = long_term_vectorstore.get()
for i, text in enumerate(all_memories["documents"]):
    print(f"{i+1}. {text}")
```

**예상 결과**

```
턴 1-2:
사용자: 내 이름은 홍길동이고, Python 개발자야. 이거 기억해줘.
AI: 알겠습니다, 홍길동님. Python 개발자시군요. 잘 기억하겠습니다. [SAVE:이름:홍길동] [SAVE:직업:Python 개발자]
[장기 메모리 저장] 이름: 홍길동
[장기 메모리 저장] 직업: Python 개발자

턴 4:
사용자: 내가 좋아하는 프로그래밍 언어는?
AI: Python을 좋아하시죠! Python 개발자로 일하고 계신다고 하셨습니다.
(→ 장기 메모리에서 "직업: Python 개발자" 검색하여 활용)

턴 6:
사용자: 저번에 말한 내 이름이 뭐였지?
AI: 홍길동님입니다!
(→ 단기 메모리에는 없지만 장기 메모리에서 검색)
```

**분석**

단기/장기 메모리 분리의 효과:
1. Token 효율성: 단기 메모리는 최근 5턴만 → Token 절약
2. 장기 보존: 중요한 정보는 VectorDB에 영구 저장
3. 관련성 검색: 질문과 관련된 장기 기억만 검색하여 제공

---

### 실습 1-5: Query Construction

**목표**: 자연어 질문을 구조화된 메타데이터 필터로 변환하는 Self-Query Retriever를 구현합니다.

**단계별 구현**

```python
from langchain.chains.query_constructor.base import AttributeInfo
from langchain.retrievers.self_query.base import SelfQueryRetriever
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.schema import Document

# 1. 샘플 문서 준비 (메타데이터 포함)
documents = [
    Document(
        page_content="Python 기초 문법을 다루는 초급 강의입니다.",
        metadata={"category": "프로그래밍", "level": "초급", "language": "Python", "date": "2024-01-15"}
    ),
    Document(
        page_content="Django를 활용한 웹 개발 중급 강의입니다.",
        metadata={"category": "프로그래밍", "level": "중급", "language": "Python", "date": "2024-03-20"}
    ),
    Document(
        page_content="JavaScript와 React를 다루는 고급 프론트엔드 강의입니다.",
        metadata={"category": "프로그래밍", "level": "고급", "language": "JavaScript", "date": "2024-05-10"}
    ),
    Document(
        page_content="회사의 환불 정책을 설명하는 문서입니다.",
        metadata={"category": "정책", "level": "일반", "language": "한국어", "date": "2023-12-01"}
    ),
    Document(
        page_content="AI와 머신러닝 기초를 다루는 초급 강의입니다.",
        metadata={"category": "AI", "level": "초급", "language": "Python", "date": "2024-06-15"}
    ),
]

# 2. VectorStore 생성
embeddings = OpenAIEmbeddings()
vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    collection_name="courses"
)

# 3. 메타데이터 스키마 정의
metadata_field_info = [
    AttributeInfo(
        name="category",
        description="문서 카테고리 (프로그래밍, 정책, AI 등)",
        type="string",
    ),
    AttributeInfo(
        name="level",
        description="난이도 (초급, 중급, 고급, 일반)",
        type="string",
    ),
    AttributeInfo(
        name="language",
        description="프로그래밍 언어 또는 문서 언어",
        type="string",
    ),
    AttributeInfo(
        name="date",
        description="문서 작성 날짜 (YYYY-MM-DD 형식)",
        type="string",
    ),
]

# 4. Self-Query Retriever 생성
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

retriever = SelfQueryRetriever.from_llm(
    llm=llm,
    vectorstore=vectorstore,
    document_contents="강의 및 문서",
    metadata_field_info=metadata_field_info,
    verbose=True  # 내부 쿼리 출력
)

# 5. 자연어 질문으로 검색
queries = [
    "Python 초급 강의 찾아줘",
    "2024년에 올라온 프로그래밍 강의",
    "고급 레벨의 JavaScript 강의",
    "AI 관련된 강의 중에서 최근 것",
]

for query in queries:
    print(f"\n{'='*80}")
    print(f"Query: {query}")
    print(f"{'='*80}\n")
    
    results = retriever.get_relevant_documents(query)
    
    print(f"결과 개수: {len(results)}\n")
    for i, doc in enumerate(results, 1):
        print(f"문서 {i}:")
        print(f"내용: {doc.page_content}")
        print(f"메타데이터: {doc.metadata}")
        print()
```

**예상 결과**

```
Query: Python 초급 강의 찾아줘

[내부적으로 생성된 쿼리]
filter: Comparison(comparator=<Comparator.EQ: 'eq'>, 
                   attribute='language', value='Python')
        AND Comparison(comparator=<Comparator.EQ: 'eq'>, 
                      attribute='level', value='초급')
query: "강의"

결과:
1. Python 기초 문법을 다루는 초급 강의입니다.
   메타데이터: {category: "프로그래밍", level: "초급", language: "Python", ...}
2. AI와 머신러닝 기초를 다루는 초급 강의입니다.
   메타데이터: {category: "AI", level: "초급", language: "Python", ...}
```

**분석**

Self-Query Retriever의 장점:
1. 자연어 → 구조화된 필터 자동 변환
2. 메타데이터 활용으로 정확한 검색
3. Vector Search와 필터링 결합

---

## 참고 자료

### 필수 자료

1. **Anthropic Blog**: "Introducing Contextual Retrieval"
   - https://www.anthropic.com/news/contextual-retrieval
   - 2024년 9월 발표
   - Contextual Retrieval 기법 상세 설명

2. **chonkie GitHub**
   - https://github.com/bhavnicksm/chonkie
   - Semantic Chunking 라이브러리
   - 다양한 Chunking 전략 제공

3. **LangChain Memory 문서**
   - https://python.langchain.com/docs/modules/memory/
   - 메모리 관리 패턴 및 구현

### 권장 자료

4. **ColBERT 논문**
   - "ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT"
   - Omar Khattab and Matei Zaharia, 2020
   - https://arxiv.org/abs/2004.12832

5. **BM25 알고리즘**
   - "The Probabilistic Relevance Framework: BM25 and Beyond"
   - Robertson and Zaragoza, 2009
   - 키워드 기반 검색의 기초

6. **Pinecone Hybrid Search 가이드**
   - https://docs.pinecone.io/docs/hybrid-search
   - BM25 + Vector Hybrid Search 구현 예시

7. **LangChain Self-Query Retriever**
   - https://python.langchain.com/docs/modules/data_connection/retrievers/self_query/
   - Query Construction 구현

8. **Sentence Transformers**
   - https://www.sbert.net/
   - 다양한 임베딩 모델 및 사용법

### 심화 자료

9. **RAG Survey 논문**
   - "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"
   - Lewis et al., 2020
   - https://arxiv.org/abs/2005.11401

10. **MTEB Leaderboard**
    - https://huggingface.co/spaces/mteb/leaderboard
    - 임베딩 모델 성능 벤치마크

11. **인지심리학: Working Memory**
    - "Working Memory: Theories, Models, and Controversies"
    - Baddeley, 2012
    - 단기 메모리 이론적 배경

12. **LangGraph 문서**
    - https://langchain-ai.github.io/langgraph/
    - 복잡한 메모리 관리 패턴

---

## 학습 체크리스트

### 이론 이해

- [ ] Text Data의 맥락 단절 문제를 설명할 수 있다
- [ ] Chunking의 Trade-off를 이해한다
- [ ] Anthropic Contextual Retrieval의 핵심 아이디어를 설명할 수 있다
- [ ] Semantic Chunking과 고정 크기 Chunking의 차이를 안다
- [ ] Dense Embedding과 Multi-Vector Embedding (ColBERT)의 차이를 이해한다
- [ ] Hybrid Search가 필요한 이유를 설명할 수 있다
- [ ] Reciprocal Rank Fusion 알고리즘을 이해한다
- [ ] Query Construction의 3가지 유형을 안다
- [ ] 단기 메모리와 장기 메모리의 차이를 이해한다
- [ ] Tool Message 관리의 중요성을 안다

### 실습 완료

- [ ] 실습 1-1: chonkie Semantic Chunking 구현 완료
- [ ] 실습 1-2: Contextual Retrieval 구현 완료
- [ ] 실습 1-3: Hybrid Search 구축 완료
- [ ] 실습 1-4: 단기/장기 메모리 챗봇 구현 완료
- [ ] 실습 1-5: Query Construction 구현 완료

### 심화 학습

- [ ] ColBERT 논문 읽기
- [ ] 자신의 문서로 Contextual Retrieval 적용
- [ ] Hybrid Search 파라미터 튜닝
- [ ] 커스텀 메모리 관리 시스템 설계

---

**다음 문서**: [02_tabular_context_engineering.md](./02_tabular_context_engineering.md)

**이전 문서**: [00_overview.md](./00_overview.md)

