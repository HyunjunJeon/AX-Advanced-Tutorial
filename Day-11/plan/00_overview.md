# Context Engineering 개요

## 목차

1. [Context Engineering이란?](#context-engineering이란)
2. [프롬프트 엔지니어링과의 차이](#프롬프트-엔지니어링과의-차이)
3. [왜 Context Engineering이 중요한가?](#왜-context-engineering이-중요한가)
4. [데이터 관점에서의 4가지 주제](#데이터-관점에서의-4가지-주제)
5. [전체 학습 로드맵](#전체-학습-로드맵)
6. [주제 간 연관성](#주제-간-연관성)
7. [핵심 원칙](#핵심-원칙)
8. [학습 목표](#학습-목표)
9. [시간 배분](#시간-배분)

---

## Context Engineering이란?

### 정의

**Context Engineering**은 AI 시스템이 주어진 작업을 효과적으로 수행할 수 있도록 필요한 정보, 도구, 구조를 **적시에** 제공하는 체계적인 설계 기법입니다.

단순히 좋은 프롬프트를 작성하는 것을 넘어서, AI 에이전트가 올바른 시점에 올바른 정보를 받아 최적의 결정을 내리도록 하는 것이 핵심입니다.

### 핵심 개념

Context Engineering은 다음 요소들을 포괄합니다:

1. **정보 선별**: 수많은 정보 중 필요한 것만 선택
2. **정보 구조화**: 선택한 정보를 AI가 이해하기 쉬운 형태로 변환
3. **정보 타이밍**: 적절한 시점에 정보 제공
4. **정보 통합**: 여러 소스의 정보를 통합하여 제공
5. **정보 관리**: 대화 흐름에 따라 정보 업데이트 및 제거

### 실제 사례

**사례 1: 고객 서비스 챗봇**

나쁜 예 (단순 프롬프트):
```
당신은 고객 서비스 챗봇입니다. 고객의 질문에 답변하세요.
```

좋은 예 (Context Engineering):
```
당신은 고객 서비스 챗봇입니다.

[현재 고객 정보]
- 고객 ID: C12345
- 등급: VIP (구매 금액 5백만원 이상)
- 마지막 구매: 2024-11-15 (노트북, 1,500,000원)
- 보유 포인트: 50,000점

[환불 정책]
- 전자제품: 구매 후 14일 이내, 미개봉 시 전액 환불
- VIP 고객: 개봉 제품도 7일 이내 80% 환불 가능

[현재 날짜]
- 2024-11-23 (구매 후 8일 경과)

고객의 질문에 위 정보를 고려하여 답변하세요.
```

결과: 두 번째 예시는 고객의 상황을 정확히 파악하고 개인화된 답변을 제공할 수 있습니다.

**사례 2: 코드 생성 AI**

나쁜 예:
```
Python 함수를 작성해주세요.
```

좋은 예 (Context Engineering):
```
[프로젝트 정보]
- 언어: Python 3.12
- 프레임워크: FastAPI 0.104.0
- 코딩 스타일: PEP 8, Type Hints 필수

[현재 파일 구조]
- models/user.py: User 클래스 정의 (Pydantic BaseModel)
- database/connection.py: async SQLAlchemy 연결

[요구사항]
사용자 등록 API 엔드포인트를 작성하되:
1. 비동기 처리
2. 이메일 중복 검사
3. 비밀번호 해싱 (bcrypt)
4. 입력 검증 (Pydantic)

위 컨텍스트에 맞춰 코드를 작성하세요.
```

결과: 프로젝트 전체 구조와 일관성 있는 코드 생성이 가능합니다.

---

## 프롬프트 엔지니어링과의 차이

### 비교표

| 구분 | 프롬프트 엔지니어링 | Context Engineering |
|------|---------------------|---------------------|
| **범위** | 단일 프롬프트 최적화 | 전체 시스템 설계 |
| **초점** | 지시문 작성 | 정보 제공 및 관리 |
| **시간** | 정적 (1회성) | 동적 (지속적 업데이트) |
| **구성요소** | 프롬프트 텍스트 | 프롬프트 + 메모리 + 도구 + 검색 |
| **복잡도** | 단순 | 복합적 |
| **적용 대상** | 단일 작업 | 멀티턴 대화, 복잡한 워크플로우 |

### 진화 과정

```
프롬프트 작성
    ↓
프롬프트 최적화 (프롬프트 엔지니어링)
    ↓
컨텍스트 설계 (Context Engineering)
    ↓
시스템 아키텍처 (전체 AI 시스템)
```

### 왜 프롬프트 엔지니어링만으로는 부족한가?

1. **정보 제한**: 프롬프트에 모든 정보를 담을 수 없음 (Token 제한)
2. **정적 한계**: 대화가 진행되어도 초기 프롬프트는 변하지 않음
3. **도구 미지원**: 외부 도구나 API 사용 불가
4. **메모리 부재**: 이전 대화 내용을 효과적으로 관리하지 못함
5. **확장성 부족**: 복잡한 멀티 에이전트 시스템 구축 어려움

---

## 왜 Context Engineering이 중요한가?

### 1. LLM의 한계 극복

**한계 1: 제한된 컨텍스트 윈도우**
- GPT-4: 128K 토큰 (~96,000 단어)
- Claude 3.5: 200K 토큰 (~150,000 단어)
- 방대한 문서나 코드베이스 전체를 넣을 수 없음

**해결책**: 필요한 정보만 선별하여 제공 (RAG, Semantic Search)

**한계 2: 실시간 정보 부족**
- 학습 데이터의 시점 제한
- 최신 뉴스, 주식 가격 등 실시간 데이터 부재

**해결책**: Tool Use를 통한 외부 API 호출

**한계 3: 계산 능력 부족**
- 복잡한 수학 계산 오류
- 대규모 데이터 처리 불가

**해결책**: Code Interpreter, Pandas Agent 등 도구 통합

### 2. 에이전트 성능 향상

**사례: Anthropic Contextual Retrieval**
- 기존 RAG: 검색 실패율 49%
- Contextual Retrieval 적용 후: 검색 실패율 5.7%
- **67% 성능 개선**

**사례: Tool Description 최적화**
- 모호한 Tool 이름/설명: 올바른 Tool 선택률 60%
- 명확한 Tool 이름/설명: 올바른 Tool 선택률 95%
- **35%p 성능 개선**

### 3. 비용 절감

**Token 비용 최적화**
- 불필요한 정보 제거 → Token 사용량 감소
- 예: 100K 토큰 → 20K 토큰 (80% 절감)
- GPT-4 기준: $3 → $0.6 (요청당)

**API 호출 최적화**
- 적절한 메모리 관리 → 중복 호출 방지
- 예: 10번 호출 → 3번 호출 (70% 절감)

### 4. 사용자 경험 개선

**정확도 향상**
- 관련 정보 제공 → 환각(Hallucination) 감소
- 예: 환각률 30% → 5% (83% 개선)

**응답 속도 향상**
- 필요한 정보만 제공 → 처리 시간 단축
- 예: 10초 → 3초 (70% 개선)

---

## 데이터 관점에서의 4가지 주제

Context Engineering을 데이터 유형별로 나누면 다음과 같습니다:

### 1. Text Context Engineering

**대상**: 자연어 텍스트 데이터
- 문서, 블로그, 뉴스, 대화 기록 등

**핵심 과제**:
- 긴 문서를 어떻게 나눌 것인가? (Chunking)
- 관련 정보를 어떻게 찾을 것인가? (Retrieval)
- 대화 내용을 어떻게 기억할 것인가? (Memory)

**주요 기술**:
- Semantic Chunking (의미 기반 분할)
- Contextual Retrieval (맥락 보강)
- Hybrid Search (키워드 + 의미 검색)
- Memory Management (단기/장기 기억)

**실무 적용**:
- 고객 지원 챗봇
- 문서 질의응답 시스템
- 법률/의료 문서 분석

### 2. Tabular Context Engineering

**대상**: 구조화된 테이블 데이터
- CSV, 엑셀, 데이터베이스 등

**핵심 과제**:
- 테이블을 LLM이 이해할 수 있는 형태로 변환
- 컬럼명, 데이터 타입 등 메타 정보 제공
- 계산이 필요한 경우 어떻게 처리할 것인가?

**주요 기술**:
- Table-to-Text 변환
- TAG (Table-Augmented Generation)
- Text-to-SQL 쿼리 생성
- Code Interpreter 통합

**실무 적용**:
- 비즈니스 데이터 분석
- 재무 리포트 생성
- BI(Business Intelligence) 챗봇

### 3. Tool Use Context Engineering

**대상**: AI가 사용할 수 있는 도구/함수
- API, CLI, 데이터베이스, 계산 도구 등

**핵심 과제**:
- Tool이 많을 때 어떻게 올바른 Tool을 선택하게 할 것인가?
- Tool Description을 어떻게 작성해야 명확한가?
- MCP vs Skills 중 무엇을 선택할 것인가?

**주요 기술**:
- ReAct (Reasoning-Acting) 패러다임
- Tool Description 최적화
- MCP (Model Context Protocol)
- Claude Skills (Scripting 기반)
- Gateway Pattern (Tool 통합)

**실무 적용**:
- Coding Agent (Claude Code, Cursor 등)
- 업무 자동화 Agent
- API 통합 시스템

### 4. Multi-Agent Context Engineering

**대상**: 여러 AI 에이전트가 협업하는 시스템
- Main Agent, SubAgent, 전문 Agent 등

**핵심 과제**:
- Agent 간 어떤 정보를 공유하고 어떤 정보를 공유하지 않을 것인가?
- Agent 간 어떻게 통신할 것인가?
- State와 File System 중 무엇을 사용할 것인가?

**주요 기술**:
- SubAgent 패턴 (최소 컨텍스트 주입)
- Shared vs Private Context
- LangGraph State Management
- Tool-based Collaboration

**실무 적용**:
- 복잡한 워크플로우 자동화
- 팀 협업 시뮬레이션
- 대규모 프로젝트 관리

---

## 전체 학습 로드맵

### 학습 흐름도

```
[시작]
  ↓
[00. Overview]
  - Context Engineering 개념 이해
  - 4가지 주제 개요 파악
  ↓
[01. Text Context Engineering] ← 기본 개념
  - 맥락 보강 방법
  - 메모리 관리
  - Retrieval 최적화
  ↓
[02. Tabular Context Engineering] ← 데이터 처리
  - 테이블 변환
  - 메타데이터 설계
  - Text-to-SQL
  ↓
[03. Tool Use Context Engineering] ← 외부 연동
  - Tool 선택 최적화
  - Skills vs MCP
  - Gateway Pattern
  ↓
[04. Multi-Agent Context Engineering] ← 시스템 확장
  - Agent 협업
  - Context 공유 전략
  - SubAgent 패턴
  ↓
[06. Integrated Project] ← 실전 적용
  - 4가지 주제 통합
  - 실제 시스템 구축
  ↓
[완료 및 심화]
```

### 난이도 곡선

```
난이도
 ↑
 │                                      ┌─────────
 │                            ┌─────────┤ Multi-
 │                  ┌─────────┤ Tool     Agent
 │        ┌─────────┤ Tabular  Use
 │ ───────┤ Text
 │ Overview
 └──────────────────────────────────────────────→ 시간
   0.5h    4h       3h        3h        3h      8h
```

### 주제별 학습 목표

**Text (Day 1)**
- [ ] Chunking의 문제점 이해
- [ ] Contextual Retrieval 구현
- [ ] Hybrid Search 구축
- [ ] 단기/장기 메모리 관리

**Tabular (Day 2)**
- [ ] 테이블 데이터의 함축성 이해
- [ ] CSV + 메타데이터 패턴 적용
- [ ] TAG 기법 활용
- [ ] Text-to-SQL 시스템 구축

**Tool Use (Day 3)**
- [ ] ReAct 패러다임 이해
- [ ] Tool Description 최적화
- [ ] Skills vs MCP 차이 파악
- [ ] Gateway Pattern 구현

**Multi-Agent (Day 4)**
- [ ] 공유/비공유 Context 구분
- [ ] SubAgent 패턴 적용
- [ ] LangGraph로 Multi-Agent 구현
- [ ] State vs File System 선택

---

## 주제 간 연관성

### 지식 의존성

```
Text ────────────┐
  │              │
  │              ↓
  │         Multi-Agent
  │              ↑
  │              │
Tabular ─────────┤
  │              │
  │              │
Tool Use ────────┘
```

**설명**:
- **Text는 기본**: 모든 주제의 기초가 되는 개념 포함
- **Tabular는 Text 확장**: Text 처리 기법을 구조화된 데이터에 적용
- **Tool Use는 독립적**: 하지만 Text, Tabular를 Tool로 제공 가능
- **Multi-Agent는 통합**: 위 3가지를 모두 활용하는 최상위 주제

### 기술 스택 통합

```
┌─────────────────────────────────────┐
│         Multi-Agent System          │
├─────────────────────────────────────┤
│  Agent 1   │  Agent 2  │  Agent 3   │
│  (Text)    │ (Tabular) │ (Tool Use) │
├─────────────────────────────────────┤
│       Shared Context (State)        │
├─────────────────────────────────────┤
│  Memory  │  Database  │  File Sys   │
└─────────────────────────────────────┘
```

### 실전 프로젝트에서의 통합

**예: 데이터 분석 에이전트 시스템**

1. **사용자 질문 이해** (Text)
   - "지난 분기 매출 상위 5개 제품의 트렌드를 분석해줘"
   - 자연어 파싱, 의도 파악

2. **데이터 조회** (Tabular)
   - Text-to-SQL로 쿼리 생성
   - 메타데이터 기반 테이블 선택
   - 데이터 추출

3. **분석 실행** (Tool Use)
   - pandas Tool로 데이터 처리
   - 통계 계산 Tool 사용
   - 시각화 Tool 호출

4. **Agent 협업** (Multi-Agent)
   - Data Agent: 데이터 수집
   - Analysis Agent: 분석 수행
   - Report Agent: 리포트 생성

5. **결과 반환** (Text)
   - 분석 결과를 자연어로 설명
   - 시각화와 함께 제공

---

## 핵심 원칙

### 원칙 1: 최소 정보 원칙 (Minimum Information Principle)

**정의**: 필요한 최소한의 정보만 제공

**이유**:
- Token 비용 절감
- 처리 속도 향상
- 집중도 향상 (노이즈 감소)

**적용 예시**:
```python
# 나쁜 예: 전체 문서 제공 (10,000 토큰)
context = entire_document

# 좋은 예: 관련 부분만 제공 (500 토큰)
context = search_relevant_chunks(query, top_k=3)
```

### 원칙 2: 명확성 원칙 (Clarity Principle)

**정의**: 모호함을 제거하고 명확하게 전달

**이유**:
- 오해 방지
- 환각(Hallucination) 감소
- 정확도 향상

**적용 예시**:
```python
# 나쁜 예: 모호한 Tool 설명
description = "Get data"

# 좋은 예: 명확한 Tool 설명
description = """
고객의 과거 구매 이력을 조회합니다.
- 입력: customer_id (문자열)
- 출력: 구매 날짜, 상품명, 금액 리스트
- 사용 시점: 고객의 구매 패턴 분석이 필요할 때
"""
```

### 원칙 3: 적시성 원칙 (Timeliness Principle)

**정의**: 필요한 시점에 정보 제공

**이유**:
- 메모리 효율성
- 관련성 유지
- 컨텍스트 오염 방지

**적용 예시**:
```python
# 나쁜 예: 처음부터 모든 정보 제공
context = all_information

# 좋은 예: 대화 진행에 따라 추가
if user_asks_about_refund:
    context += refund_policy
if user_is_vip:
    context += vip_benefits
```

### 원칙 4: 구조화 원칙 (Structuring Principle)

**정의**: 정보를 구조화하여 제공

**이유**:
- 이해도 향상
- 파싱 용이
- 일관성 유지

**적용 예시**:
```python
# 나쁜 예: 비구조화된 텍스트
context = "고객 ID는 C123이고 등급은 VIP이며..."

# 좋은 예: 구조화된 포맷
context = """
[고객 정보]
- ID: C123
- 등급: VIP
- 포인트: 50,000점

[구매 이력]
- 2024-11-15: 노트북 (1,500,000원)
- 2024-10-20: 마우스 (50,000원)
"""
```

### 원칙 5: 분리 원칙 (Separation Principle)

**정의**: 공유할 것과 공유하지 않을 것을 명확히 구분

**이유**:
- 보안/프라이버시 보호
- Agent 간 독립성 유지
- 불필요한 정보 전달 방지

**적용 예시**:
```python
# Multi-Agent 시스템에서
# Shared Context: 모든 Agent가 접근
shared_state = {
    "user_request": "데이터 분석",
    "project_goal": "매출 트렌드 파악"
}

# Private Context: 각 Agent만 접근
data_agent_context = {
    "database_credentials": "secret",  # 다른 Agent는 모름
    "query_cache": {...}
}
```

---

## 학습 목표

본 커리큘럼을 완료하면 다음을 달성할 수 있습니다:

### 지식 목표

1. **개념 이해**
   - [ ] Context Engineering의 정의 및 중요성 설명 가능
   - [ ] 프롬프트 엔지니어링과의 차이점 구분 가능
   - [ ] 4가지 주제(Text, Tabular, Tool Use, Multi-Agent) 개념 이해

2. **이론 지식**
   - [ ] Contextual Retrieval, ColBERT, Hybrid Search 원리 설명 가능
   - [ ] TAG, Text-to-SQL 기법 이해
   - [ ] ReAct 패러다임, Skills vs MCP 차이 파악
   - [ ] SubAgent 패턴, LangGraph 아키텍처 이해

### 기술 목표

3. **Text 처리 능력**
   - [ ] chonkie로 Semantic Chunking 구현
   - [ ] Contextual Retrieval 시스템 구축
   - [ ] BM25 + Vector Hybrid Search 구현
   - [ ] 단기/장기 메모리 관리 시스템 구축

4. **Tabular 처리 능력**
   - [ ] 테이블 데이터를 LLM용으로 변환
   - [ ] 메타데이터 자동 생성 시스템 구현
   - [ ] Text-to-SQL 엔진 구축
   - [ ] Code Interpreter 통합

5. **Tool 최적화 능력**
   - [ ] Tool Description 최적화
   - [ ] Gateway Pattern 구현
   - [ ] SKILL.md 작성
   - [ ] Multi-Turn Tool Selection 구현

6. **Multi-Agent 설계 능력**
   - [ ] LangGraph로 Multi-Agent 시스템 구축
   - [ ] Shared/Private Context 분리 설계
   - [ ] SubAgent 패턴 구현
   - [ ] State vs File System 선택 및 구현

### 프로젝트 목표

7. **통합 능력**
   - [ ] 4가지 주제를 통합한 실전 시스템 구축
   - [ ] "AI 기반 데이터 분석 에이전트 시스템" 완성
   - [ ] 실무 적용 가능한 수준의 코드 작성

8. **문제 해결 능력**
   - [ ] 일반적인 문제 스스로 해결
   - [ ] 성능 병목 지점 파악 및 최적화
   - [ ] 트러블슈팅 능력 확보

---

## 시간 배분

### 주제별 예상 시간

| 주제 | 이론 | 실습 | 합계 |
|------|------|------|------|
| 00. Overview | 0.5h | - | 0.5h |
| 01. Text Context | 2h | 2h | 4h |
| 02. Tabular Context | 1.5h | 1.5h | 3h |
| 03. Tool Use Context | 1.5h | 1.5h | 3h |
| 04. Multi-Agent Context | 1h | 2h | 3h |
| 06. Integrated Project | 1h | 7h | 8h |
| **합계** | **7.5h** | **14h** | **21.5h** |

### 학습 일정 예시

**집중 학습 (1주)**
- 월: Overview + Text (4.5h)
- 화: Tabular (3h)
- 수: Tool Use (3h)
- 목: Multi-Agent (3h)
- 금: Integrated Project Part 1 (4h)
- 토: Integrated Project Part 2 (4h)
- 일: 복습 및 확장

**여유 학습 (2주)**
- 1주차
  - 월/수/금: Text (각 1.5h)
  - 화/목: Tabular (각 1.5h)
- 2주차
  - 월/수: Tool Use (각 1.5h)
  - 화/목: Multi-Agent (각 1.5h)
  - 금/토/일: Integrated Project (각 2-3h)

**장기 학습 (1개월)**
- 매주 1-2개 주제
- 주말에 실습 집중
- 한 달 후 통합 프로젝트

---

## 다음 단계

### 학습 시작

이제 **01_text_context_engineering.md**로 이동하여 첫 번째 주제를 시작하세요.

Text Context Engineering에서는 다음을 학습합니다:
- Text Data의 맥락 단절 문제 해결
- Anthropic Contextual Retrieval 기법
- chonkie를 활용한 Semantic Chunking
- Hybrid Search 구축
- 메모리 관리 (단기/장기)

### 준비 사항 체크리스트

시작하기 전에 다음을 확인하세요:

- [ ] Python 3.12+ 설치 완료
- [ ] 가상환경 생성 및 활성화
- [ ] 필수 라이브러리 설치 (`pip install langchain langchain-openai openai`)
- [ ] OpenAI API 키 설정
- [ ] Jupyter Notebook 실행 가능 확인
- [ ] Git으로 코드 버전 관리 준비

### 질문과 답변

**Q: 모든 주제를 순서대로 학습해야 하나요?**
A: 권장하지만 필수는 아닙니다. 특정 주제에만 관심이 있다면 해당 주제만 선택적으로 학습 가능합니다. 다만 Multi-Agent는 다른 주제들의 지식이 필요합니다.

**Q: 실습 코드는 제공되나요?**
A: 네, 모든 실습에 완전한 코드가 제공됩니다. 하지만 학습 효과를 위해 직접 입력하며 이해하는 것을 권장합니다.

**Q: API 비용은 얼마나 드나요?**
A: 전체 커리큘럼 완료 시 약 $10-20 예상됩니다. (GPT-4 기준, 실습 반복 횟수에 따라 변동)

**Q: 이론만 학습하고 실습은 건너뛸 수 있나요?**
A: 가능하지만 권장하지 않습니다. Context Engineering은 실전 기술이므로 반드시 코드를 직접 작성해보는 것이 중요합니다.

---

**다음 문서**: [01_text_context_engineering.md](./01_text_context_engineering.md)

**이전 문서**: [README.md](./README.md)

