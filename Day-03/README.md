# Day-03: Multi-Agent Workflows & Context Engineering

**Samsung SDS 2025 LangGraph Advanced Tutorial - Day 03**

이 디렉토리는 **Multi-Agent 시스템 설계**, **Workflow vs Agent 패러다임**, **Agent 2.0 (Deep Agent)**, **동적 컨텍스트 엔지니어링**을 다루는 고급 에이전트 아키텍처 학습 자료입니다.

## 목차

- [프로젝트 개요](#프로젝트-개요)
- [Day-02와의 차이점](#day-02와의-차이점)
- [학습 목표](#학습-목표)
- [디렉토리 구조](#디렉토리-구조)
- [노트북 실행 순서](#노트북-실행-순서)
- [핵심 개념](#핵심-개념)
- [Multi-Agent 패턴 완전 가이드](#multi-agent-패턴-완전-가이드)
- [실습 데이터](#실습-데이터)
- [환경 설정](#환경-설정)
- [주요 아키텍처 패턴](#주요-아키텍처-패턴)
- [Troubleshooting](#troubleshooting)

---

## 프로젝트 개요

Day-03은 **3개의 심화 노트북**으로 구성되어 있으며, Multi-Agent 시스템의 핵심 패턴과 Agent 2.0 패러다임을 다룹니다:

1. **Workflows & Agents** (02_): 기본 개념, ReAct 패턴, Workflow vs Agent 비교
2. **Multi-Agent Patterns** (03_): 5가지 핵심 패턴 (Supervisor, Plan-Execute, Self-Reflection, Hierarchical, Orchestrator-Worker)
3. **Dynamic Context Engineering** (04_): Agent 2.0 (Deep Agent), DeepAgent 라이브러리, Skills 기반 설계

**난이도**: 고급
**예상 학습 시간**: 6-8시간
**전제 조건**:
- Day-01, Day-02 완료
- LangGraph StateGraph 기본 이해
- Python 타입 힌팅 및 비동기 프로그래밍

---

## Day-02와의 차이점

| 항목 | Day-02 (RAG 전처리 & 검색) | Day-03 (Multi-Agent 워크플로우) |
|------|---------------------------|--------------------------------|
| **노트북 수** | 17개 (단계별 학습) | 3개 (심화 집중) |
| **Python 모듈** | 없음 (Inline Helper) | `openrouter_llm.py` (모듈화) |
| **핵심 주제** | 문서 파싱, 벡터 DB, 검색 최적화 | Agent 설계, Multi-Agent 패턴, 동적 컨텍스트 |
| **데이터** | PDF 문서 (법률, 금융) | JSON (고객 티켓, KB 문서) |
| **LangGraph** | Retriever 구현 | StateGraph 심화 (조건부 라우팅, 계층 구조) |
| **실무 초점** | 검색 품질 최적화 | 에이전트 아키텍처 설계 |
| **Skills 디렉토리** | 없음 | **있음** (SKILL.md로 agent 행동 정의) |

**핵심 인사이트**:
- Day-02는 **폭넓은** 커버리지 (17개 노트북)
- Day-03은 **깊이 있는** 심화 (3개 노트북, 각 90분+)
- Day-02는 **기술 중심** (Kiwi, BM25, Qdrant)
- Day-03은 **아키텍처 중심** (패턴, 설계 원칙, 컨텍스트 엔지니어링)

---

## 학습 목표

### Phase 1: Agent 기초 개념 (02_ 노트북)
- ✅ Agent의 정의: LLM + Tools + Memory + Reasoning Loop
- ✅ ReAct 패턴 (Reasoning + Acting) 구현
- ✅ Workflow vs Agent 패러다임 비교
- ✅ 언제 Workflow를 쓰고, 언제 Agent를 써야 하는가?

### Phase 2: Multi-Agent 패턴 마스터 (03_ 노트북)
- ✅ **Supervisor Pattern**: 중앙 라우터가 작업 분배
- ✅ **Plan-Execute Pattern**: 계획 수립 → 단계별 실행
- ✅ **Self-Reflection Pattern**: 생성 → 평가 → 개선 루프
- ✅ **Hierarchical Pattern**: 다단계 계층 Supervisor
- ✅ **Orchestrator-Worker Pattern**: 병렬 작업 분배
- ✅ 패턴별 Trade-offs 및 Use Cases

### Phase 3: Agent 2.0 & Context Engineering (04_ 노트북)
- ✅ **Shallow Agent vs Deep Agent** 구분
- ✅ **DeepAgent 라이브러리**: TodoListMiddleware, 영구 메모리, 계층적 위임
- ✅ **Skills 기반 아키텍처**: SKILL.md로 agent 행동 정의
- ✅ **동적 컨텍스트 할당**: 런타임에 Skills 주입

---

## 디렉토리 구조

```
Day-03/
├── 02_workflows_and_agents.ipynb          # Agent 기초 (ReAct, Workflow vs Agent)
├── 03_multi_agent_patterns.ipynb          # 5가지 Multi-Agent 패턴
├── 04_dynamic_allocation_context_engineering.ipynb  # Agent 2.0, DeepAgent
├── openrouter_llm.py                      # 모듈화된 LLM 헬퍼 (Day-02와 동일)
├── data/
│   ├── kb_articles.json                   # 지식베이스 문서 (10개)
│   └── sample_tickets.json                # 고객 티켓 (10개)
├── skills/
│   ├── account-recovery/SKILL.md          # 계정 복구 Skill 정의
│   └── kb-search/SKILL.md                 # KB 검색 Skill 정의
├── Claude Skills 기술 분석 보고서.pdf      # Claude Desktop Skills 참고 자료
├── Context Engineering.jpeg               # 컨텍스트 엔지니어링 다이어그램
├── claude_skills_design.jpeg              # Skills 설계 다이어그램
├── DeepSeek-OCR-ContextsOpticalCompression.pdf  # 컨텍스트 압축 연구
├── 뉴로심볼릭AI.pdf                        # 뉴로심볼릭 AI 개념
└── .env                                   # API 키 설정
```

---

## 노트북 실행 순서

### 🚀 Quick Start (핵심만 빠르게 - 3시간)

```bash
02_workflows_and_agents.ipynb              # Agent 기초 (60분)
03_multi_agent_patterns.ipynb              # Supervisor + Plan-Execute (90분)
# 04번은 선택 (심화)
```

**Quick Start 완료 후 습득 가능한 스킬**:
- Multi-Agent 시스템 설계 능력
- Supervisor 패턴으로 티켓 라우팅 시스템 구현
- LangGraph 조건부 라우팅 마스터

### 📚 Full Learning Path (체계적 학습 - 6-8시간)

| 순서 | 노트북 | 주요 학습 내용 | 소요 시간 | 난이도 |
|------|--------|----------------|-----------|--------|
| 1 | `02_workflows_and_agents.ipynb` | **Agent 기초**: ReAct 패턴, Workflow vs Agent | 90분 | ⭐⭐ |
| 2 | `03_multi_agent_patterns.ipynb` | **5가지 패턴**: Supervisor, Plan-Execute, Self-Reflection, Hierarchical, Orchestrator-Worker | 120분 | ⭐⭐⭐ |
| 3 | `04_dynamic_allocation_context_engineering.ipynb` | **Agent 2.0**: Deep Agent, DeepAgent 라이브러리, Skills 아키텍처 | 150분 | ⭐⭐⭐⭐ |

#### 노트북 1: Workflows & Agents (02_)

**학습 목표**:
1. Agent의 정의 및 구성 요소
2. ReAct 패턴 구현 (Think → Act → Observe → Repeat)
3. Workflow vs Agent 비교

**체크포인트**:
- [ ] ReAct 패턴으로 간단한 도구 호출 agent 구현
- [ ] Workflow와 Agent의 차이점 3가지 이상 설명 가능
- [ ] 언제 Workflow를, 언제 Agent를 사용해야 하는지 판단 가능

**핵심 인사이트**:
```
Workflow: 결정론적, 예측 가능한 경로
Agent: 비결정론적, LLM이 다음 행동 결정
```

#### 노트북 2: Multi-Agent Patterns (03_)

**학습 목표**:
1. **Supervisor Pattern**: 중앙 라우터가 작업을 specialized agents에게 분배
2. **Plan-Execute Pattern**: Planner가 계획 수립 → Executor가 단계별 실행
3. **Self-Reflection Pattern**: Generator → Evaluator → Refiner 루프
4. **Hierarchical Pattern**: 다단계 Supervisor 계층
5. **Orchestrator-Worker Pattern**: 병렬 작업 분배 및 결과 수집

**체크포인트**:
- [ ] Supervisor 패턴으로 고객 티켓 라우팅 시스템 구현
- [ ] Plan-Execute 패턴으로 복잡한 분석 작업 자동화
- [ ] Self-Reflection 패턴으로 코드 생성 → 평가 → 개선 루프 구현
- [ ] 5가지 패턴의 Trade-offs 설명 가능

**실무 예시**:
```python
# Supervisor Pattern: 고객 상담 티켓 라우팅
Supervisor → "비밀번호 초기화" → Account Recovery Agent
Supervisor → "VPN 연결 오류" → Network Support Agent
```

#### 노트북 3: Dynamic Context Engineering (04_)

**학습 목표**:
1. **Shallow Agent vs Deep Agent** 구분
2. **DeepAgent 라이브러리** 핵심 기능
   - TodoListMiddleware: `write_todos` 도구로 작업 분해
   - 영구 메모리: 파일 시스템/DB로 컨텍스트 외부화
   - 계층적 위임: 전문 서브에이전트에게 작업 위임
3. **Skills 기반 아키텍처**:
   - SKILL.md로 agent 행동 정의
   - 런타임에 동적으로 Skills 주입

**체크포인트**:
- [ ] Shallow Agent의 한계 (컨텍스트 창 포화, 목표 상실) 이해
- [ ] DeepAgent로 복잡한 작업 (12단계 이상) 처리
- [ ] SKILL.md 파일 작성 및 Skills 주입
- [ ] TodoListMiddleware로 작업 진행 상황 추적

**Agent 2.0 핵심 원칙**:
```
1. Explicit Planning: write_todos로 계획 명시
2. Persistent Memory: 파일/DB로 컨텍스트 저장
3. Hierarchical Delegation: 서브에이전트에게 위임
4. Advanced Prompting: 1000+ 토큰 시스템 프롬프트
```

---

## 핵심 개념

### 1. Agent vs Workflow: 언제 무엇을 사용할까?

| 특성 | Workflow | Agent |
|------|----------|-------|
| **실행 경로** | 결정론적 (고정된 그래프) | 비결정론적 (LLM이 결정) |
| **예측 가능성** | 높음 (항상 같은 경로) | 낮음 (다를 수 있음) |
| **복잡도** | 단순 (명시적 조건) | 복잡 (LLM 추론) |
| **비용** | 낮음 (고정된 호출 수) | 높음 (여러 번 LLM 호출) |
| **디버깅** | 쉬움 (경로 추적 가능) | 어려움 (LLM 결정 불투명) |
| **사용 사례** | 정형화된 프로세스, 승인 워크플로우 | 탐색적 작업, 복잡한 문제 해결 |

**실무 가이드라인**:
```
Workflow를 쓸 때:
- 프로세스가 명확하게 정의됨 (예: 결재 승인 3단계)
- 항상 같은 경로를 따라야 함
- 비용과 예측 가능성이 중요

Agent를 쓸 때:
- 문제 해결 방법이 다양함 (예: 고객 문의 대응)
- LLM이 상황에 따라 판단해야 함
- 유연성과 자율성이 중요
```

### 2. ReAct 패턴 (Reasoning + Acting)

**ReAct의 핵심 루프**:
```
1. Think: 현재 상황 분석, 다음 행동 결정
2. Act: 도구 호출 또는 답변 생성
3. Observe: 도구 실행 결과 확인
4. Repeat: 목표 달성까지 1-3 반복
```

**코드 패턴** (LangGraph 구현):
```python
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import create_react_agent

# 1) Tools 정의
tools = [search_tool, calculator_tool, weather_tool]

# 2) ReAct Agent 생성 (LangGraph 내장)
agent = create_react_agent(llm, tools)

# 3) 실행
result = agent.invoke({"messages": [("user", "날씨 확인 후 우산 필요 여부 계산")]})
```

**ReAct의 장점**:
- 추론 과정이 명시적 (디버깅 용이)
- 도구 호출 이유를 설명 가능
- 단계별 중간 결과 확인 가능

**ReAct의 한계**:
- 매 단계마다 LLM 호출 (비용 증가)
- 잘못된 도구 선택 가능 (LLM 판단 오류)
- 무한 루프 위험 (목표 상실)

### 3. Multi-Agent 패턴 완전 가이드

Day-03의 핵심은 **5가지 Multi-Agent 패턴**을 마스터하는 것입니다.

#### Pattern 1: Supervisor (중앙 라우터)

**개념**:
- 중앙 Supervisor가 요청을 분석하여 적절한 specialized agent에게 라우팅
- 각 agent는 특정 도메인 전문가

**아키텍처**:
```
User Request → Supervisor (분류) → Agent 1 (Account)
                                  → Agent 2 (Network)
                                  → Agent 3 (HR)
```

**구현 (LangGraph)**:
```python
from langgraph.graph import StateGraph, START, END

workflow = StateGraph(State)

# 노드 추가
workflow.add_node("supervisor", supervisor_node)  # 중앙 라우터
workflow.add_node("account_agent", account_recovery_agent)
workflow.add_node("network_agent", network_support_agent)

# 라우팅 로직
def route_to_agent(state):
    last_message = state["messages"][-1].content
    if "비밀번호" in last_message:
        return "account_agent"
    elif "VPN" in last_message or "네트워크" in last_message:
        return "network_agent"
    return END

workflow.add_conditional_edges("supervisor", route_to_agent)
```

**Use Cases**:
- 고객 상담 티켓 라우팅 (계정/네트워크/HR 부서)
- 의료 진단 시스템 (내과/외과/피부과 전문의)
- 법률 자문 (민법/형법/노동법 전문가)

**Trade-offs**:
- ✅ 명확한 책임 분리
- ✅ 전문성 향상 (각 agent가 특화)
- ❌ Supervisor가 단일 장애점 (SPOF)
- ❌ Agent 간 협업 어려움

#### Pattern 2: Plan-Execute (계획 → 실행)

**개념**:
- **Planner**: 복잡한 작업을 단계별로 분해
- **Executor**: 각 단계를 순차적으로 실행

**아키텍처**:
```
User Request → Planner (계획 수립)
            → Executor (Step 1)
            → Executor (Step 2)
            → ...
            → Final Answer
```

**구현 (LangGraph)**:
```python
class PlanExecuteState(TypedDict):
    messages: list[BaseMessage]
    plan: list[str]  # 실행 계획
    current_step: int
    results: list[str]

def planner_node(state):
    """복잡한 작업을 단계로 분해"""
    plan = llm.invoke(
        f"다음 작업을 단계별로 분해하세요:\n{state['messages'][-1].content}"
    ).content.split("\n")
    return {"plan": plan, "current_step": 0}

def executor_node(state):
    """현재 단계 실행"""
    current_step = state["plan"][state["current_step"]]
    result = execute_step(current_step)  # 도구 호출 등
    return {
        "results": state["results"] + [result],
        "current_step": state["current_step"] + 1
    }

def should_continue(state):
    return state["current_step"] < len(state["plan"])
```

**Use Cases**:
- 복잡한 데이터 분석 (데이터 수집 → 전처리 → 분석 → 보고서 작성)
- 여행 계획 (날짜 확정 → 항공권 예약 → 숙소 예약 → 액티비티 예약)
- 코드 리팩토링 (분석 → 설계 → 구현 → 테스트)

**Trade-offs**:
- ✅ 복잡한 작업 체계적 처리
- ✅ 진행 상황 추적 가능
- ❌ 계획 수정 어려움 (중간에 변경 시 전체 재계획)
- ❌ Planner의 품질에 의존

#### Pattern 3: Self-Reflection (생성 → 평가 → 개선)

**개념**:
- **Generator**: 초안 생성
- **Evaluator**: 품질 평가
- **Refiner**: 개선

**아키텍처**:
```
User Request → Generator (초안 생성)
            → Evaluator (평가)
            → [Good] → Final Answer
            → [Bad] → Refiner (개선) → Generator (재생성)
```

**구현 (LangGraph)**:
```python
def generator_node(state):
    """초안 생성"""
    draft = llm.invoke(state["messages"]).content
    return {"draft": draft, "iterations": state.get("iterations", 0) + 1}

def evaluator_node(state):
    """품질 평가"""
    score = evaluate_quality(state["draft"])  # 0-10
    return {"quality_score": score}

def should_refine(state):
    max_iterations = 3
    if state["iterations"] >= max_iterations:
        return "finalize"
    return "refine" if state["quality_score"] < 7 else "finalize"

def refiner_node(state):
    """개선 방향 제시"""
    feedback = llm.invoke(
        f"다음 초안의 문제점과 개선 방향:\n{state['draft']}"
    ).content
    return {"feedback": feedback}
```

**Use Cases**:
- 코드 리뷰 자동화 (코드 생성 → 평가 → 개선)
- 문서 작성 (초안 → 검토 → 수정)
- 이미지 생성 (생성 → 평가 → 프롬프트 개선)

**Trade-offs**:
- ✅ 품질 자동 개선
- ✅ 반복 학습 효과
- ❌ 비용 증가 (여러 번 LLM 호출)
- ❌ 무한 루프 위험 (max_iterations 필요)

#### Pattern 4: Hierarchical (계층적 Supervisor)

**개념**:
- 다단계 Supervisor 계층
- 상위 Supervisor가 하위 Supervisor 또는 Worker에게 위임

**아키텍처**:
```
Top Supervisor
  ├─ Mid Supervisor 1 (고객 서비스)
  │   ├─ Agent A (계정)
  │   └─ Agent B (결제)
  └─ Mid Supervisor 2 (기술 지원)
      ├─ Agent C (네트워크)
      └─ Agent D (소프트웨어)
```

**Use Cases**:
- 대규모 조직 시뮬레이션
- 복잡한 프로젝트 관리 (PM → 팀 리더 → 개발자)
- 다단계 승인 워크플로우

**Trade-offs**:
- ✅ 대규모 시스템 확장 가능
- ✅ 책임 위임 명확
- ❌ 복잡도 증가
- ❌ 오버헤드 (여러 Supervisor 거침)

#### Pattern 5: Orchestrator-Worker (병렬 작업 분배)

**개념**:
- **Orchestrator**: 작업을 여러 Worker에게 **병렬로** 분배
- **Workers**: 독립적으로 작업 수행
- **Aggregator**: 결과 수집 및 통합

**아키텍처**:
```
User Request → Orchestrator (작업 분배)
            → Worker 1 (병렬)
            → Worker 2 (병렬)
            → Worker 3 (병렬)
            → Aggregator (결과 통합)
```

**구현 (LangGraph + asyncio)**:
```python
import asyncio

async def orchestrator_node(state):
    """작업을 Workers에게 병렬 분배"""
    tasks = split_into_tasks(state["messages"][-1].content)

    # 병렬 실행
    results = await asyncio.gather(
        *[worker_agent.ainvoke(task) for task in tasks]
    )

    return {"worker_results": results}

def aggregator_node(state):
    """결과 통합"""
    combined = "\n\n".join(state["worker_results"])
    summary = llm.invoke(f"다음 결과들을 요약:\n{combined}").content
    return {"final_answer": summary}
```

**Use Cases**:
- 대량 데이터 처리 (1000개 문서 요약 → 10개 Worker로 병렬 처리)
- 다중 소스 검색 (Google + Bing + Wikipedia 동시 검색)
- A/B 테스트 (여러 버전 동시 생성 → 평가)

**Trade-offs**:
- ✅ 속도 향상 (병렬 처리)
- ✅ 확장성 (Worker 추가 가능)
- ❌ 동기화 복잡도
- ❌ 비용 증가 (동시 다발 LLM 호출)

### 4. Agent 2.0 Paradigm: Shallow vs Deep

**Shallow Agent (Agent 1.0)**:
```
- 단순 루프: 프롬프트 → 도구 선택 → 실행 → 반복
- 무상태성: 모든 정보가 LLM 컨텍스트 창에만 존재
- 적합한 작업: 12단계 이하의 단순 작업
- 한계: 컨텍스트 창 포화, 목표 상실, 막다른 골목
```

**Deep Agent (Agent 2.0)**:
```
- 명시적 계획: write_todos로 작업 분해
- 영구 메모리: 파일 시스템/DB로 컨텍스트 외부화
- 계층적 위임: Orchestrator → SubAgents
- 고급 프롬프트: 1000+ 토큰 시스템 프롬프트
```

**실무 비교**:
| 작업 | Shallow Agent | Deep Agent |
|------|---------------|------------|
| "날씨 확인" | ✅ 적합 (1단계) | ❌ 오버킬 |
| "여행 계획 수립" | ❌ 컨텍스트 포화 | ✅ 계획 → 실행 |
| "코드베이스 리팩토링" | ❌ 목표 상실 | ✅ TodoList + 영구 메모리 |

### 5. DeepAgent 라이브러리 핵심 기능

Day-03의 04번 노트북에서 다루는 **DeepAgent**는 Agent 2.0 구현을 위한 프레임워크입니다.

#### 기능 1: TodoListMiddleware

**목적**: 복잡한 작업을 구조화된 To-do 리스트로 분해

```python
from deepagents.middleware import TodoListMiddleware

# Agent에 TodoList 기능 추가
agent = create_deep_agent(
    llm,
    tools=[write_todos, read_todos, update_todos],
    middleware=[TodoListMiddleware()],
)

# 사용 예시
agent.invoke({
    "messages": [
        "복잡한 데이터 분석 프로젝트를 수행하세요: \n"
        "1) 데이터 수집 \n"
        "2) 전처리 \n"
        "3) 분석 \n"
        "4) 보고서 작성"
    ]
})

# Agent는 자동으로 write_todos를 호출하여 계획 수립
```

#### 기능 2: 영구 메모리 (Persistent Memory)

**목적**: 컨텍스트를 파일 시스템 또는 데이터베이스에 저장

```python
from deepagents.backends import FilesystemBackend

# 파일 시스템 백엔드 사용
agent = create_deep_agent(
    llm,
    tools=tools,
    backend=FilesystemBackend(root_dir="/workspace"),
)

# Agent가 파일로 컨텍스트 저장
# - /workspace/todos.json
# - /workspace/analysis_results.csv
# - /workspace/intermediate_data.pkl
```

#### 기능 3: 계층적 위임 (Hierarchical Delegation)

**목적**: Orchestrator가 전문 SubAgent에게 작업 위임

```python
# Orchestrator Agent
orchestrator = create_deep_agent(
    llm,
    tools=[
        delegate_to_data_analyst,  # SubAgent 호출 도구
        delegate_to_report_writer,
    ],
)

# SubAgent 정의
data_analyst = create_deep_agent(llm, tools=[pandas_tool, matplotlib_tool])
report_writer = create_deep_agent(llm, tools=[docx_tool, pdf_tool])

# 위임 예시
orchestrator.invoke({"messages": ["데이터 분석 후 보고서 작성"]})
# → Orchestrator가 data_analyst에게 분석 위임
# → 분석 완료 후 report_writer에게 보고서 작성 위임
```

### 6. Skills 기반 아키텍처

Day-03의 **핵심 혁신**은 `skills/` 디렉토리의 SKILL.md 파일입니다.

**SKILL.md 구조**:
```markdown
---
name: account-recovery
description: 계정 복구 워크플로우
allowed-tools:
  - reset_password
  - verify_identity
metadata:
  security_level: high
  id_verification: 2-step
---

# Account Recovery Skill

엄격한 신원 확인 후에만 비밀번호 작업을 수행하세요.

## Decision Hints

- 사용자가 '잠김/locked' 언급 → unlock 또는 reset 권장
- 항상 사후 조치 안내 제공
```

**런타임 Skills 주입**:
```python
def load_skill(skill_name: str) -> str:
    """SKILL.md 파일을 읽어서 시스템 프롬프트로 변환"""
    skill_path = Path(f"skills/{skill_name}/SKILL.md")
    return skill_path.read_text()

# Agent 생성 시 Skills 주입
account_agent = create_react_agent(
    llm,
    tools=[reset_password_tool, verify_identity_tool],
    system_prompt=load_skill("account-recovery"),
)
```

**Skills의 장점**:
1. **재사용성**: 여러 agent에서 동일 Skill 공유
2. **버전 관리**: Git으로 Skills 변경 이력 추적
3. **동적 주입**: 런타임에 상황별 Skills 로드
4. **협업**: 도메인 전문가가 SKILL.md 작성, 개발자가 agent 구현

---

## 실습 데이터

### 1. 지식베이스 문서 (data/kb_articles.json)

**구조**:
```json
{
  "article_id": "KB-001",
  "category": "network",
  "title": "VPN 연결 설정 가이드",
  "tags": ["vpn", "network", "remote"],
  "content": "## VPN 연결 방법\n...",
  "created_at": "2024-12-01T00:00:00Z",
  "views": 1250,
  "helpful_votes": 98
}
```

**총 10개 문서**:
- **network** (3개): VPN, Wi-Fi, 방화벽
- **software** (3개): Office 설치, 이메일 설정, VDI 접속
- **account** (2개): 비밀번호 정책, 2FA 설정
- **hardware** (2개): 프린터 설정, 모니터 연결

**사용 사례**:
- KB Search Agent의 검색 대상
- BM25 또는 Vector Search 구현 실습

### 2. 고객 티켓 (data/sample_tickets.json)

**구조**:
```json
{
  "ticket_id": "TKT-2025-001",
  "user_id": "user-alice-001",
  "category": "account",
  "priority": "high",
  "status": "open",
  "subject": "비밀번호 초기화 요청",
  "description": "비밀번호를 잊어버렸습니다. 초기화해주세요.",
  "created_at": "2025-01-27T09:30:00Z",
  "assigned_to": "account-specialist"
}
```

**총 10개 티켓**:
- **account** (3개): 비밀번호, 계정 잠김, 2FA
- **network** (3개): VPN, Wi-Fi, 느린 속도
- **software** (2개): Office, 이메일
- **hardware** (2개): 프린터, 모니터

**사용 사례**:
- Supervisor Pattern에서 티켓 라우팅 실습
- Multi-Agent 협업 시나리오

---

## 환경 설정

### 1. Python 환경

```bash
# 1) 저장소 root로 이동
cd /path/to/samsung_sds_2025_11

# 2) 의존성 설치
uv sync

# 3) Jupyter 실행
cd Day-03
uv run jupyter notebook
```

### 2. 환경 변수 설정 (.env)

Day-03 디렉토리에 `.env` 파일 생성:

```bash
# OpenRouter API (필수)
OPENROUTER_API_KEY=sk-or-v1-xxxxx
OPENROUTER_API_BASE=https://openrouter.ai/api/v1

# LangSmith 추적 (선택)
LANGSMITH_API_KEY=lsv2_pt_xxxxx
LANGSMITH_TRACING=true
LANGSMITH_PROJECT=day3-multi-agent
```

### 3. DeepAgent 설치 (04번 노트북용)

```bash
uv pip install deepagents
```

**주의**: DeepAgent는 Alpha 단계 라이브러리로, API가 변경될 수 있습니다.

---

## 주요 아키텍처 패턴

### Pattern 1: Conditional Routing (조건부 라우팅)

Day-03의 **핵심 LangGraph 패턴**:

```python
from langgraph.graph import StateGraph, END

def route_based_on_category(state):
    """티켓 카테고리에 따라 라우팅"""
    category = state["ticket"]["category"]

    routing_map = {
        "account": "account_agent",
        "network": "network_agent",
        "software": "software_agent",
    }

    return routing_map.get(category, END)

workflow = StateGraph(State)
workflow.add_node("classifier", classifier_node)
workflow.add_node("account_agent", account_recovery_agent)
workflow.add_node("network_agent", network_support_agent)

# 조건부 라우팅
workflow.add_conditional_edges(
    "classifier",
    route_based_on_category,  # 라우팅 함수
)
```

### Pattern 2: Human-in-the-Loop (인간 개입)

**고위험 작업에서 인간 승인 추가**:

```python
from langgraph.checkpoint.memory import MemorySaver

def require_approval(state):
    """고위험 작업은 인간 승인 필요"""
    if state["action"]["risk_level"] == "high":
        return "human_approval"
    return "execute"

workflow.add_conditional_edges("planner", require_approval)
workflow.add_node("human_approval", interrupt_for_approval)  # 중단점

# Checkpoint로 상태 저장
memory = MemorySaver()
app = workflow.compile(checkpointer=memory)

# 실행 (승인 대기)
config = {"configurable": {"thread_id": "ticket-001"}}
app.invoke(input, config)

# 승인 후 재개
app.invoke(None, config)  # 이어서 실행
```

### Pattern 3: Error Handling & Retry

**실패 시 재시도 로직**:

```python
class AgentState(TypedDict):
    messages: list[BaseMessage]
    retry_count: int
    max_retries: int

def agent_with_retry(state):
    try:
        result = agent.invoke(state["messages"])
        return {"result": result, "retry_count": 0}
    except Exception as e:
        return {
            "error": str(e),
            "retry_count": state.get("retry_count", 0) + 1
        }

def should_retry(state):
    if state.get("error") and state["retry_count"] < state["max_retries"]:
        return "retry"
    elif state.get("error"):
        return "error_handler"
    return END

workflow.add_conditional_edges("agent", should_retry)
```

---

## Troubleshooting

### 문제 1: DeepAgent 설치 오류

**증상**:
```
ERROR: Could not find a version that satisfies the requirement deepagents
```

**해결**:
```bash
# DeepAgent는 PyPI 비공개일 수 있음
# GitHub에서 직접 설치
uv pip install git+https://github.com/anthropics/deepagents.git
```

### 문제 2: Skills 파일 로드 실패

**증상**:
```
FileNotFoundError: [Errno 2] No such file or directory: 'skills/account-recovery/SKILL.md'
```

**해결**:
```python
from pathlib import Path

# 현재 디렉토리 기준 경로
SKILL_DIR = Path(__file__).parent / "skills"

def load_skill(skill_name: str) -> str:
    skill_path = SKILL_DIR / skill_name / "SKILL.md"
    if not skill_path.exists():
        raise FileNotFoundError(f"Skill not found: {skill_name}")
    return skill_path.read_text(encoding="utf-8")
```

### 문제 3: Multi-Agent 무한 루프

**증상**:
- Agent가 계속 같은 도구를 호출
- "목표를 달성하지 못했습니다" 반복

**해결**:
```python
# 최대 반복 횟수 설정
from langgraph.prebuilt import create_react_agent

agent = create_react_agent(
    llm,
    tools,
    state_modifier="You have maximum 10 steps. Be concise.",
)

# 또는 State에 step_count 추가
class State(TypedDict):
    messages: list[BaseMessage]
    step_count: int

def increment_step(state):
    return {"step_count": state.get("step_count", 0) + 1}

def should_continue(state):
    return state["step_count"] < 10
```

### 문제 4: LangGraph 시각화 실패

**증상**:
```
ImportError: cannot import name 'draw_mermaid' from 'langgraph.graph'
```

**해결**:
```bash
# 시각화 의존성 설치
uv pip install pygraphviz

# 또는 Mermaid 사용 (설치 불필요)
from IPython.display import Image, display

# PNG로 시각화
display(Image(app.get_graph().draw_mermaid_png()))
```

### 문제 5: openrouter_llm.py import 오류

**증상**:
```
ModuleNotFoundError: No module named 'openrouter_llm'
```

**해결**:
```python
# 1) sys.path에 Day-03 디렉토리 추가
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from openrouter_llm import create_openrouter_llm

# 2) 또는 절대 import
from Day_03.openrouter_llm import create_openrouter_llm
```

---

## 참고 자료

### 공식 문서
- [LangGraph Multi-Agent Patterns](https://langchain-ai.github.io/langgraph/concepts/multi_agent/)
- [DeepAgent GitHub](https://github.com/anthropics/deepagents) (비공개일 수 있음)
- [Claude Skills Documentation](https://docs.anthropic.com/claude/docs/skills)

### Day-03 관련 PDF
- `Claude Skills 기술 분석 보고서.pdf`: Claude Desktop Skills 아키텍처
- `Context Engineering.jpeg`: 컨텍스트 엔지니어링 다이어그램
- `DeepSeek-OCR-ContextsOpticalCompression.pdf`: 컨텍스트 압축 연구
- `뉴로심볼릭AI.pdf`: 뉴로심볼릭 AI 개념

### 다음 단계
- **Day-04**: GraphRAG, Tool Calling, MCP (Model Context Protocol)
- **Day-05**: Evaluation & Observability (Langfuse, RAGAS)
- **Day-09**: Advanced Agent Patterns (ToolRuntime Hand-offs, CompositeBackend)

---

## 요약: Day-03의 핵심 메시지

### 1. Workflow vs Agent 선택 기준

```
정형화된 프로세스 → Workflow (결정론적)
탐색적 문제 해결 → Agent (비결정론적)
```

### 2. Multi-Agent 패턴 선택 가이드

| 상황 | 추천 패턴 |
|------|----------|
| 티켓 라우팅, 도메인 분류 | Supervisor |
| 복잡한 작업 분해 | Plan-Execute |
| 품질 개선 루프 | Self-Reflection |
| 대규모 조직 | Hierarchical |
| 병렬 처리 | Orchestrator-Worker |

### 3. Agent 2.0로 전환해야 하는 경우

```
- 12단계 이상의 복잡한 작업
- 컨텍스트 창 포화 문제
- 목표 상실 또는 막다른 골목
- 영구 메모리 필요
```

### 4. Skills 기반 설계의 이점

```
- 재사용성: 여러 agent에서 공유
- 버전 관리: Git으로 추적
- 동적 주입: 런타임 변경
- 협업: 도메인 전문가 + 개발자
```

---

**Happy Multi-Agent Building! 🤖🤝🤖**
