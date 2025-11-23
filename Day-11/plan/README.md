# Context Engineering 커리큘럼 가이드

## 문서 개요

본 문서 세트는 AI 에이전트 성능 향상의 핵심인 **Context Engineering**을 데이터 관점에서 체계적으로 학습하기 위한 커리큘럼입니다. Text, Tabular, Tool Use, Multi-Agent의 4가지 주제로 구성되어 있으며, 각 주제별로 이론과 실습을 균형있게 다룹니다.

## 학습 목표

본 커리큘럼을 완료하면 다음을 달성할 수 있습니다:

1. AI 에이전트가 적시에 적절한 정보를 받도록 설계하는 능력 습득
2. 다양한 데이터 유형(Text, Tabular)에 대한 컨텍스트 최적화 기법 이해
3. Tool 사용 최적화 및 MCP/Skills 아키텍처 설계 역량 확보
4. Multi-Agent 시스템에서의 컨텍스트 공유 전략 수립 능력 배양
5. 실무에 바로 적용 가능한 통합 시스템 구축 경험

## 문서 구조

본 커리큘럼은 다음 8개의 문서로 구성됩니다:

### 1. 00_overview.md
- Context Engineering의 정의 및 중요성
- 4가지 주제(Text, Tabular, Tool Use, Multi-Agent) 개요
- 전체 학습 로드맵 및 주제 간 연관성
- 핵심 원칙 및 인사이트
- **예상 학습 시간**: 30분 (읽기)

### 2. 01_text_context_engineering.md
- Text 데이터의 맥락 단절 문제 및 해결 방법
- Anthropic Contextual Retrieval, Semantic Chunking, Hybrid Search
- Query Construction 및 메모리 관리 (단기/장기)
- 5개의 실습 프로젝트 (chonkie, ColBERT, LangChain Memory 등)
- **예상 학습 시간**: 4시간 (이론 2시간 + 실습 2시간)

### 3. 02_tabular_context_engineering.md
- Tabular 데이터의 함축성 및 LLM 전달 방법
- TAG (Table-Augmented Generation) 기법
- 테이블 메타데이터 설계 및 Text-to-SQL
- 5개의 실습 프로젝트 (CSV 변환, Code Interpreter 등)
- **예상 학습 시간**: 3시간 (이론 1.5시간 + 실습 1.5시간)

### 4. 03_tool_use_context_engineering.md
- ReAct (Reasoning-Acting) 패러다임
- MCP 폭발 문제 및 Tool 선택 확률 최적화
- Claude Skills vs MCP 차이점 (핵심 내용)
- Tool Description 최적화 기법
- 5개의 실습 프로젝트 (Gateway 패턴, SKILL.md 작성 등)
- **예상 학습 시간**: 3시간 (이론 1.5시간 + 실습 1.5시간)

### 5. 04_multi_agent_context_engineering.md
- Multi-Agent 시스템의 핵심 원칙 (공유 vs 비공유)
- SubAgent 패턴 (Claude Code 사례 분석)
- Context 공유 전략 및 State vs File System
- LangChain DeepAgents 아키텍처
- 6개의 실습 프로젝트 (LangGraph, SubAgent 패턴 등)
- **예상 학습 시간**: 3시간 (이론 1시간 + 실습 2시간)

### 6. 05_references.md
- 4가지 주제별 참고 자료 통합 (50개 이상)
- 논문, 공식 문서, 블로그, GitHub 저장소 등
- 우선순위 분류 (필수/권장/심화)
- **예상 학습 시간**: 30분 (필요시 참조)

### 7. 06_integrated_project.md
- "AI 기반 데이터 분석 에이전트 시스템" 통합 프로젝트
- 4가지 주제를 모두 활용하는 실전 프로젝트
- 5개 Phase별 구현 가이드 및 체크포인트
- 테스트 시나리오 및 평가 기준
- **예상 학습 시간**: 8시간 (구현 6시간 + 테스트 2시간)

### 8. README.md (본 문서)
- 문서 전체 개요 및 학습 가이드

## 학습 권장 순서

### 순차 학습 (권장)
처음 학습하는 경우 다음 순서를 권장합니다:

1. **00_overview.md** - 전체 개요 파악 (30분)
2. **01_text_context_engineering.md** - Text 데이터 처리 (4시간)
3. **02_tabular_context_engineering.md** - Tabular 데이터 처리 (3시간)
4. **03_tool_use_context_engineering.md** - Tool 최적화 (3시간)
5. **04_multi_agent_context_engineering.md** - Multi-Agent 시스템 (3시간)
6. **06_integrated_project.md** - 통합 프로젝트 (8시간)
7. **05_references.md** - 필요시 참조

**총 학습 시간**: 약 21.5시간 (이론 6시간 + 실습 15.5시간)

### 선택적 학습
특정 주제에만 관심이 있는 경우:

- **Text 중심**: 00 → 01 → 05
- **Tabular 중심**: 00 → 02 → 05
- **Tool Use 중심**: 00 → 03 → 05
- **Multi-Agent 중심**: 00 → 04 → 05
- **실전 프로젝트**: 00 → 01 → 02 → 03 → 04 → 06

## 사전 요구 사항

### 필수 지식
- Python 프로그래밍 중급 이상 (Python 3.12+ 권장)
- LLM API 사용 경험 (OpenAI, Anthropic 등)
- 기본적인 프롬프트 엔지니어링 지식
- Git 및 터미널 사용 능력

### 권장 지식
- LangChain/LangGraph 기본 이해
- Vector Database 개념 (Pinecone, Weaviate 등)
- Pandas 및 데이터 처리 경험
- RESTful API 및 HTTP 프로토콜 이해

### 기술 스택
```python
# 필수 라이브러리
langchain >= 0.1.0
langchain-openai >= 0.0.5
langgraph >= 0.0.20
openai >= 1.0.0
anthropic >= 0.18.0

# Text Context 관련
chonkie >= 0.1.0
sentence-transformers >= 2.2.0
rank-bm25 >= 0.2.2

# Tabular Context 관련
pandas >= 2.0.0
sqlparse >= 0.4.4

# Tool Use 관련
pydantic >= 2.0.0

# Multi-Agent 관련
typing-extensions >= 4.9.0

# 개발 환경
jupyter >= 1.0.0
python >= 3.12
```

### 하드웨어 요구사항
- **최소**: CPU 4코어, RAM 8GB, 디스크 10GB
- **권장**: CPU 8코어, RAM 16GB, 디스크 20GB
- **GPU**: 선택사항 (로컬 임베딩 모델 사용 시)

### API 키 준비
다음 서비스의 API 키가 필요합니다:
- OpenAI API Key (필수)
- Anthropic API Key (권장)
- Pinecone API Key (Vector DB 실습용, 선택)

## 학습 방법론

### 이론 학습
1. **정독**: 각 섹션을 천천히 읽으며 개념 이해
2. **메모**: 중요한 개념이나 의문점을 노트에 기록
3. **연결**: 이전 학습 내용과의 연결고리 찾기
4. **질문**: 이해되지 않는 부분은 참고 자료 확인

### 실습 수행
1. **환경 설정**: 실습 전 필요한 라이브러리 설치 및 API 키 설정
2. **코드 입력**: 제공된 코드를 직접 입력하며 이해 (복사-붙여넣기 지양)
3. **실행 및 관찰**: 코드 실행 후 결과 관찰 및 분석
4. **변형 실험**: 파라미터나 로직을 변경하며 동작 이해
5. **문제 해결**: 에러 발생 시 스스로 해결 시도 (트러블슈팅 가이드 참조)
6. **확장**: 기본 실습을 자신의 아이디어로 확장

### 학습 체크리스트 활용
각 문서 끝에 제공되는 학습 체크리스트를 활용하여 학습 진도를 관리하세요:
- [ ] 이론 섹션 완료
- [ ] 실습 1 완료
- [ ] 실습 2 완료
- ...

## 학습 팁

### 효과적인 학습을 위한 조언

1. **실습 중심**: 이론만 읽지 말고 반드시 코드를 직접 작성하고 실행
2. **점진적 난이도**: 쉬운 실습부터 시작하여 점차 복잡한 프로젝트로 진행
3. **반복 학습**: 이해되지 않는 부분은 여러 번 반복
4. **커뮤니티 활용**: 막히는 부분은 Stack Overflow, GitHub Issues 등 활용
5. **프로젝트 적용**: 학습한 내용을 자신의 프로젝트에 바로 적용
6. **문서화**: 학습 과정과 코드를 블로그나 노트에 정리
7. **피어 러닝**: 동료와 함께 학습하며 서로 가르치기

### 학습 중 주의사항

1. **API 비용**: LLM API 호출 시 비용이 발생하므로 주의
2. **Rate Limit**: API Rate Limit을 초과하지 않도록 적절한 딜레이 추가
3. **데이터 보안**: 실습 시 민감한 데이터 사용 금지
4. **버전 호환성**: 라이브러리 버전 충돌 시 가상환경 사용 권장
5. **코드 백업**: 실습 코드는 Git으로 버전 관리

## 문제 해결 가이드

### 일반적인 문제

**문제 1: API 키 인증 오류**
```
Error: Incorrect API key provided
```
해결: 환경변수 설정 확인 또는 .env 파일에 API 키 추가

**문제 2: 라이브러리 버전 충돌**
```
Error: Cannot import name 'X' from 'Y'
```
해결: 가상환경 재생성 또는 requirements.txt로 정확한 버전 설치

**문제 3: Rate Limit 초과**
```
Error: Rate limit exceeded
```
해결: time.sleep() 추가 또는 API tier 업그레이드

**문제 4: 메모리 부족**
```
Error: Out of memory
```
해결: 배치 크기 감소 또는 데이터 샘플링

### 도움 받기

- **GitHub Issues**: 각 라이브러리의 공식 저장소
- **Stack Overflow**: 일반적인 프로그래밍 문제
- **Discord/Slack**: LangChain, OpenAI 커뮤니티
- **공식 문서**: 각 라이브러리의 최신 문서 참조

## 학습 후 다음 단계

### 심화 학습
1. **최신 연구**: ArXiv에서 Context Engineering 관련 최신 논문 읽기
2. **오픈소스 기여**: LangChain, chonkie 등 라이브러리에 기여
3. **실전 프로젝트**: 학습한 내용으로 실제 서비스 구축
4. **블로그 작성**: 학습 내용을 정리하여 블로그에 공유

### 커리어 발전
1. **포트폴리오**: GitHub에 실습 코드 및 프로젝트 공개
2. **자격증**: AI/ML 관련 자격증 취득 고려
3. **컨퍼런스**: AI 컨퍼런스 참석 및 네트워킹
4. **취업/이직**: LLM Engineer, AI Architect 등 포지션 지원

### 관련 분야
- **Prompt Engineering**: 고급 프롬프트 기법
- **RAG (Retrieval-Augmented Generation)**: 고급 검색 시스템
- **Agent Orchestration**: 복잡한 Agent 워크플로우
- **MLOps**: AI 시스템 배포 및 운영

## 문서 업데이트 정보

- **최초 작성일**: 2024년 11월
- **마지막 업데이트**: 2024년 11월
- **문서 버전**: 1.0.0
- **작성자**: Samsung SDS AI/ML Team

## 피드백 및 기여

본 커리큘럼에 대한 피드백이나 개선 제안이 있으시면:
1. GitHub Issues 생성
2. Pull Request 제출
3. 이메일 문의

## 라이선스

본 문서는 교육 목적으로 작성되었으며, 자유롭게 학습 및 공유 가능합니다.

---

## 빠른 시작

### 1단계: 환경 설정
```bash
# 가상환경 생성
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 필수 라이브러리 설치
pip install langchain langchain-openai langgraph openai anthropic
pip install chonkie sentence-transformers rank-bm25
pip install pandas sqlparse pydantic
pip install jupyter

# API 키 설정
export OPENAI_API_KEY="your-api-key-here"
export ANTHROPIC_API_KEY="your-api-key-here"
```

### 2단계: 개요 읽기
```bash
# 00_overview.md 파일을 열어 전체 개요 파악
```

### 3단계: 첫 번째 실습 시작
```bash
# 01_text_context_engineering.md로 이동하여 실습 1-1 시작
```

---

**학습 시작을 환영합니다!**

Context Engineering의 세계로 떠나는 여정을 시작하세요. 이론과 실습을 통해 AI 에이전트의 성능을 극대화하는 핵심 기술을 습득하게 될 것입니다.

다음 문서: [00_overview.md](./00_overview.md)

