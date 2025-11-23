# 참고 자료 통합

## 목차

1. [Text Context Engineering 자료](#text-context-engineering-자료)
2. [Tabular Context Engineering 자료](#tabular-context-engineering-자료)
3. [Tool Use Context Engineering 자료](#tool-use-context-engineering-자료)
4. [Multi-Agent Context Engineering 자료](#multi-agent-context-engineering-자료)
5. [일반 자료](#일반-자료)
6. [학습 로드맵](#학습-로드맵)

---

## Text Context Engineering 자료

### 필수 자료 (Priority: High)

#### 1. Anthropic Contextual Retrieval
- **출처**: Anthropic 공식 블로그
- **URL**: https://www.anthropic.com/news/contextual-retrieval
- **발표일**: 2024년 9월
- **내용**: RAG 시스템의 검색 실패율을 67% 개선하는 Contextual Retrieval 기법
- **핵심 개념**: 각 chunk에 문서 전체 맥락을 요약하여 추가

#### 2. chonkie GitHub
- **출처**: GitHub
- **URL**: https://github.com/bhavnicksm/chonkie
- **내용**: Semantic Chunking 라이브러리
- **주요 기능**: SentenceChunker, SemanticChunker, SDPMChunker
- **사용법**: 의미 기반 chunk 분할

#### 3. LangChain Memory 문서
- **출처**: LangChain 공식 문서
- **URL**: https://python.langchain.com/docs/modules/memory/
- **내용**: 다양한 메모리 관리 패턴
- **주요 클래스**: ConversationBufferMemory, VectorStoreRetrieverMemory

### 권장 자료 (Priority: Medium)

#### 4. ColBERT 논문
- **제목**: "ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT"
- **저자**: Omar Khattab and Matei Zaharia
- **발표**: 2020
- **URL**: https://arxiv.org/abs/2004.12832
- **내용**: Multi-Vector Embedding 기법
- **핵심**: 각 토큰마다 별도 벡터 생성, MaxSim 유사도

#### 5. BM25 알고리즘
- **제목**: "The Probabilistic Relevance Framework: BM25 and Beyond"
- **저자**: Robertson and Zaragoza
- **발표**: 2009
- **내용**: 키워드 기반 검색의 이론적 기초
- **활용**: Hybrid Search의 키워드 매칭 부분

#### 6. Pinecone Hybrid Search 가이드
- **출처**: Pinecone 공식 문서
- **URL**: https://docs.pinecone.io/docs/hybrid-search
- **내용**: BM25 + Vector Search 결합 구현
- **코드 예시**: Reciprocal Rank Fusion

#### 7. LangChain Self-Query Retriever
- **출처**: LangChain 문서
- **URL**: https://python.langchain.com/docs/modules/data_connection/retrievers/self_query/
- **내용**: Query Construction 자동화
- **기능**: 자연어 → 구조화된 쿼리 + 메타데이터 필터

#### 8. Sentence Transformers
- **출처**: SBERT.net
- **URL**: https://www.sbert.net/
- **내용**: 다양한 임베딩 모델 및 사용법
- **모델**: all-MiniLM-L6-v2, all-mpnet-base-v2 등

### 심화 자료 (Priority: Low)

#### 9. RAG Survey 논문
- **제목**: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"
- **저자**: Lewis et al.
- **발표**: 2020
- **URL**: https://arxiv.org/abs/2005.11401
- **내용**: RAG의 이론적 기초 및 다양한 변형

#### 10. MTEB Leaderboard
- **출처**: Hugging Face
- **URL**: https://huggingface.co/spaces/mteb/leaderboard
- **내용**: 임베딩 모델 성능 벤치마크
- **활용**: 프로젝트에 맞는 임베딩 모델 선택

#### 11. 인지심리학: Working Memory
- **제목**: "Working Memory: Theories, Models, and Controversies"
- **저자**: Baddeley
- **발표**: 2012
- **내용**: 단기 메모리의 이론적 배경
- **관련성**: AI Agent 메모리 설계에 응용

---

## Tabular Context Engineering 자료

### 필수 자료 (Priority: High)

#### 1. pandas 공식 문서
- **출처**: pandas.pydata.org
- **URL**: https://pandas.pydata.org/docs/
- **내용**: DataFrame 조작 및 변환
- **주요 기능**: to_csv, read_csv, groupby, pivot_table

#### 2. SQLite 문서
- **출처**: SQLite 공식 사이트
- **URL**: https://www.sqlite.org/docs.html
- **내용**: SQL 데이터베이스 기초
- **활용**: Text-to-SQL 구현

#### 3. LangChain SQL Database
- **출처**: LangChain 문서
- **URL**: https://python.langchain.com/docs/use_cases/sql/
- **내용**: SQL Agent 구현 가이드
- **기능**: SQLDatabaseChain, SQLDatabaseToolkit

### 권장 자료 (Priority: Medium)

#### 4. LLM + Tabular Data 서베이
- **제목**: "Large Language Models on Tabular Data -- A Survey"
- **발표**: 2024
- **URL**: https://arxiv.org/abs/2402.17944
- **내용**: LLM과 테이블 데이터 연구 동향

#### 5. Spider Dataset
- **출처**: Yale University
- **URL**: https://yale-lily.github.io/spider
- **내용**: Text-to-SQL 벤치마크 데이터셋
- **규모**: 10,000+ SQL 쿼리

#### 6. BIRD Benchmark
- **출처**: BIRD 프로젝트
- **URL**: https://bird-bench.github.io/
- **내용**: 대규모 Text-to-SQL 벤치마크
- **특징**: 복잡한 JOIN, 다중 테이블

### 심화 자료 (Priority: Low)

#### 7. pandas AI
- **출처**: GitHub
- **URL**: https://github.com/gventuri/pandas-ai
- **내용**: pandas를 LLM과 통합한 라이브러리
- **기능**: 자연어로 데이터프레임 조작

#### 8. Table Understanding 연구
- **제목**: "Understanding Tables with Intermediate Pre-training"
- **발표**: 2020
- **내용**: 테이블 구조 이해를 위한 사전학습

---

## Tool Use Context Engineering 자료

### 필수 자료 (Priority: High)

#### 1. ReAct 논문
- **제목**: "ReAct: Synergizing Reasoning and Acting in Language Models"
- **저자**: Yao et al.
- **발표**: 2022
- **URL**: https://arxiv.org/abs/2210.03629
- **내용**: Reasoning과 Acting을 결합한 패러다임
- **핵심**: Thought → Action → Observation 사이클

#### 2. Claude Skills 문서
- **출처**: Anthropic 공식 블로그
- **URL**: https://www.anthropic.com/news/claude-skills
- **발표**: 2024
- **내용**: Scripting 계층 공식화
- **핵심**: SKILL.md로 CLI 문서화

#### 3. MCP Specification
- **출처**: Model Context Protocol 공식 사이트
- **URL**: https://modelcontextprotocol.io/
- **내용**: Tool 표준화 프로토콜
- **기능**: Tool 인터페이스, 서버/클라이언트 구조

### 권장 자료 (Priority: Medium)

#### 4. OpenAI Function Calling 가이드
- **출처**: OpenAI 공식 문서
- **URL**: https://platform.openai.com/docs/guides/function-calling
- **내용**: Function Calling API 사용법
- **예시**: Tool 정의, 실행, 결과 처리

#### 5. Anthropic Tool Use 가이드
- **출처**: Anthropic 공식 문서
- **URL**: https://docs.anthropic.com/claude/docs/tool-use
- **내용**: Claude의 Tool Use 기능
- **특징**: System prompt에서 Tool 정의

#### 6. Miller's Law
- **제목**: "The Magical Number Seven, Plus or Minus Two"
- **저자**: George A. Miller
- **발표**: 1956
- **내용**: 인간 단기 기억의 한계
- **응용**: Tool 개수 제한 근거

#### 7. LangChain Tools 문서
- **출처**: LangChain 공식 문서
- **URL**: https://python.langchain.com/docs/modules/agents/tools/
- **내용**: Tool 정의 및 Agent 통합
- **클래스**: Tool, StructuredTool, BaseTool

### 심화 자료 (Priority: Low)

#### 8. Devin 아키텍처 분석
- **출처**: Cognition AI
- **내용**: Coding Agent 아키텍처
- **특징**: 수백 개 Tool 사용

#### 9. Cursor Composer
- **출처**: Cursor AI
- **내용**: Multi-file editing agent
- **기능**: 여러 파일 동시 편집

---

## Multi-Agent Context Engineering 자료

### 필수 자료 (Priority: High)

#### 1. LangChain DeepAgents GitHub
- **출처**: GitHub
- **URL**: https://github.com/langchain-ai/deepagents
- **내용**: Multi-Agent 시스템 프레임워크
- **패턴**: Supervisor, Hierarchical, Sequential

#### 2. LangGraph 문서
- **출처**: LangChain 공식 문서
- **URL**: https://langchain-ai.github.io/langgraph/
- **내용**: State Graph 기반 Agent 구성
- **핵심**: StateGraph, Node, Edge, Reducer

#### 3. Multi-Agent Patterns
- **출처**: 다양한 연구 논문 및 블로그
- **패턴**:
  - Supervisor: Main Agent가 SubAgent 조율
  - Hierarchical: 계층적 Agent 구조
  - Sequential: 순차 실행
  - Parallel: 병렬 실행

### 권장 자료 (Priority: Medium)

#### 4. Claude Code 아키텍처
- **출처**: Anthropic 블로그 및 리버스 엔지니어링
- **내용**: SubAgent 패턴 실제 사례
- **핵심**: 최소 컨텍스트 주입

#### 5. AutoGen (Microsoft)
- **출처**: Microsoft Research
- **URL**: https://github.com/microsoft/autogen
- **내용**: Multi-Agent 대화 프레임워크
- **기능**: Agent 간 자동 대화

#### 6. CrewAI
- **출처**: GitHub
- **URL**: https://github.com/joaomdmoura/crewAI
- **내용**: Role-based Multi-Agent 시스템
- **특징**: Agent에 역할 부여

### 심화 자료 (Priority: Low)

#### 7. Communicating Agents 패턴
- **내용**: Agent 간 협업 디자인 패턴
- **주제**: 메시지 전달, 동기화, 충돌 해결

#### 8. Multi-Agent Systems 서베이
- **제목**: "A Survey of Multi-Agent Systems"
- **내용**: Multi-Agent 연구 동향

---

## 일반 자료

### 필수 도구 및 라이브러리

#### LangChain
- **URL**: https://python.langchain.com/
- **버전**: >= 0.1.0
- **용도**: Agent, Chain, Memory, Tools

#### OpenAI Python SDK
- **URL**: https://github.com/openai/openai-python
- **버전**: >= 1.0.0
- **용도**: GPT-4, Embeddings

#### Anthropic Python SDK
- **URL**: https://github.com/anthropics/anthropic-sdk-python
- **버전**: >= 0.18.0
- **용도**: Claude 3.5

### 개발 환경

#### Python
- **버전**: 3.12+
- **이유**: 최신 Type Hints, 성능 개선

#### Jupyter
- **URL**: https://jupyter.org/
- **용도**: 실습 및 프로토타이핑

#### Git
- **용도**: 버전 관리, 협업

### 커뮤니티 및 포럼

#### LangChain Discord
- **URL**: Discord 링크 (LangChain 공식 사이트에서 확인)
- **활동**: 질문, 토론, 최신 정보

#### Stack Overflow
- **태그**: `langchain`, `openai`, `llm`
- **용도**: 기술적 문제 해결

#### GitHub Issues
- **용도**: 라이브러리 버그 리포트, 기능 요청

---

## 학습 로드맵

### 초급 (1-2주)

**목표**: 기본 개념 이해

1. **Text Context**
   - Anthropic Contextual Retrieval 블로그 읽기
   - chonkie 라이브러리 튜토리얼
   - LangChain Memory 기본 예제

2. **Tabular Context**
   - pandas 기본 튜토리얼
   - SQLite 쿼리 연습
   - LangChain SQL Agent 예제

3. **Tool Use**
   - ReAct 논문 읽기
   - OpenAI Function Calling 가이드
   - 간단한 Tool 정의 및 사용

4. **Multi-Agent**
   - LangGraph 기본 튜토리얼
   - 간단한 2-Agent 시스템 구현

### 중급 (3-4주)

**목표**: 실무 적용 가능한 시스템 구축

1. **Text Context**
   - Hybrid Search 구현
   - ColBERT 이해 및 적용
   - 실제 문서로 Contextual Retrieval 구현

2. **Tabular Context**
   - Text-to-SQL 시스템 구축
   - Code Interpreter 통합
   - 실제 데이터로 TAG 구현

3. **Tool Use**
   - Gateway Pattern 구현
   - SKILL.md 작성
   - Multi-Turn Tool Selection

4. **Multi-Agent**
   - SubAgent 패턴 구현
   - State vs File System 활용
   - 3개 이상 Agent 협업 시스템

### 고급 (5-8주)

**목표**: 프로덕션 수준 시스템

1. **통합 프로젝트**
   - 4가지 주제를 모두 활용한 시스템
   - "AI 기반 데이터 분석 에이전트 시스템" 구축

2. **최적화**
   - Token 사용량 최적화
   - 응답 속도 개선
   - 에러 처리 및 복구

3. **배포 및 운영**
   - 프로덕션 배포
   - 모니터링 및 로깅
   - 성능 메트릭 측정

4. **심화 학습**
   - 최신 논문 읽기
   - 오픈소스 기여
   - 커뮤니티 참여

---

## 우선순위별 필독 자료

### 시작하기 전 필수 (1주차)

1. Anthropic Contextual Retrieval 블로그
2. ReAct 논문
3. LangGraph 기본 튜토리얼

### 실습 전 필수 (2주차)

4. chonkie GitHub 문서
5. LangChain Memory 문서
6. OpenAI Function Calling 가이드
7. LangChain DeepAgents 예제

### 심화 학습 (3주차 이후)

8. ColBERT 논문
9. Spider Dataset 탐구
10. Claude Skills 상세 문서
11. Multi-Agent Patterns 연구

---

**다음 문서**: [06_integrated_project.md](./06_integrated_project.md)

**이전 문서**: [04_multi_agent_context_engineering.md](./04_multi_agent_context_engineering.md)

