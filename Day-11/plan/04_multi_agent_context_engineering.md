# Day 4: Multi-Agent Context Engineering

## 목차

1. [학습 목표](#학습-목표)
2. [이론 섹션](#이론-섹션)
   - [4.1 Multi-Agent 시스템의 핵심 원칙](#41-multi-agent-시스템의-핵심-원칙)
   - [4.2 SubAgent 패턴 (Claude Code 사례)](#42-subagent-패턴-claude-code-사례)
   - [4.3 Context 공유 전략](#43-context-공유-전략)
   - [4.4 State vs File System](#44-state-vs-file-system)
   - [4.5 LangChain DeepAgents 아키텍처](#45-langchain-deepagents-아키텍처)
3. [실습 섹션](#실습-섹션)
4. [참고 자료](#참고-자료)
5. [학습 체크리스트](#학습-체크리스트)

---

## 학습 목표

본 Day를 완료하면 다음을 달성할 수 있습니다:

1. **Multi-Agent 시스템의 핵심 원칙**(공유 vs 비공유)을 이해하고 설계에 적용할 수 있다
2. **SubAgent 패턴을 구현**하여 최소 컨텍스트로 특화된 작업을 수행할 수 있다
3. **Shared Context와 Private Context를 분리**하여 효율적인 Agent 협업을 구현할 수 있다
4. **State와 File System의 차이**를 이해하고 적절한 저장소를 선택할 수 있다
5. **LangGraph를 활용하여 Multi-Agent 시스템을 구축**할 수 있다

**예상 학습 시간**: 3시간 (이론 1시간 + 실습 2시간)

---

## 이론 섹션

### 4.1 Multi-Agent 시스템의 핵심 원칙

#### 가장 중요한 것: 공유 vs 비공유 구분

**핵심 질문**

Multi-Agent 시스템 설계 시 가장 중요한 질문:
- "어떤 정보를 Agent 간에 공유할 것인가?"
- "어떤 정보를 각 Agent만 알아야 하는가?"

**왜 구분이 중요한가?**

잘못된 예 (모든 정보 공유):
```
Main Agent: "웹사이트를 만들어줘"
→ 전체 프로젝트 컨텍스트 (100KB)

Backend Agent: 전체 컨텍스트 받음
  - 프론트엔드 코드 (불필요)
  - 디자인 요구사항 (불필요)
  - 테스트 계획 (불필요)
  - Backend 요구사항 (필요!)

→ 90KB는 불필요한 정보 (Token 낭비, 혼란 유발)
```

올바른 예 (필요한 정보만 공유):
```
Main Agent: "웹사이트를 만들어줘"
→ 전체 프로젝트 컨텍스트 (100KB)

Backend Agent: 최소 컨텍스트만 받음 (10KB)
  - Backend 요구사항 (필요!)
  - API 명세 (필요!)
  - 데이터베이스 스키마 (필요!)

→ 집중도 향상, Token 효율, 성능 개선
```

#### 불필요한 정보의 부작용

**부작용 1: Agent 혼란**

Agent가 너무 많은 정보를 받으면:
- 무엇에 집중해야 할지 모름
- 잘못된 정보를 참조할 수 있음
- 작업 범위를 벗어날 수 있음

예시:
```
Backend Agent에게 "프론트엔드 디자인도 예쁘게 만들어줘"라는 지시가 포함된 경우
→ Backend Agent가 Frontend 코드를 작성하려고 시도 (범위 벗어남)
```

**부작용 2: Token 낭비**

불필요한 정보도 Token을 소비합니다:
- GPT-4 비용: $0.03 / 1K 토큰 (input)
- 100KB 불필요 정보 = 약 25K 토큰 = $0.75

Agent 10번 호출 시: $7.5 낭비

**부작용 3: 보안/프라이버시 문제**

민감한 정보가 불필요하게 공유될 수 있습니다:
- 데이터베이스 비밀번호
- API 키
- 사용자 개인정보

예시:
```
Report Agent는 리포트만 생성하면 되는데
DB 접속 정보까지 받으면 → 보안 위험
```

#### 단일 Agent vs Multi-Agent

**단일 Agent로 충분한 경우**

- 작업이 단순하고 선형적
- 모든 정보가 필요한 경우
- 실시간 협업이 불필요한 경우

예시: "이 문서를 요약해줘"

**Multi-Agent가 필요한 경우**

- 작업이 복잡하고 여러 전문 분야 필요
- 각 단계가 독립적으로 수행 가능
- 병렬 처리가 가능한 경우
- 전문화된 Agent가 품질 향상에 기여

예시: "웹사이트 풀스택 개발"
- Backend Agent (API 개발)
- Frontend Agent (UI 개발)
- Database Agent (스키마 설계)
- Test Agent (테스트 작성)

---

### 4.2 SubAgent 패턴 (Claude Code 사례)

#### Claude Code 아키텍처

**구조**

```
Main Agent (Orchestrator)
  ↓ 최소 컨텍스트 주입
SubAgent 1 (Backend)
  - 입력: Backend 요구사항만
  - 처리: API 코드 생성
  - 출력: 생성된 코드
  
SubAgent 2 (Frontend)
  - 입력: Frontend 요구사항만
  - 처리: UI 코드 생성
  - 출력: 생성된 코드
  
SubAgent 3 (Test)
  - 입력: 테스트 대상 코드만
  - 처리: 테스트 코드 생성
  - 출력: 테스트 코드
  
Main Agent
  ↓ 결과 통합
최종 프로젝트
```

#### SubAgent의 특성

**1. 최소 컨텍스트 주입**

SubAgent는 자신의 작업에 필요한 최소한의 정보만 받습니다.

Main Agent 컨텍스트 (100KB):
```
- 프로젝트 목표: "블로그 웹사이트"
- Frontend 요구사항: "React + Tailwind"
- Backend 요구사항: "FastAPI + PostgreSQL"
- 디자인 가이드: "미니멀리즘 스타일"
- 테스트 요구사항: "pytest, 커버리지 80% 이상"
- 배포 요구사항: "AWS EC2"
```

Backend SubAgent 컨텍스트 (20KB):
```
- 작업: "FastAPI로 블로그 API 개발"
- Backend 요구사항: "FastAPI + PostgreSQL"
- API 명세: "GET /posts, POST /posts, ..."
- 데이터베이스 스키마: "posts 테이블 구조"
```

→ 80KB 절약, 집중도 향상

**2. 전문화된 작업 수행**

SubAgent는 하나의 전문 분야에만 집중합니다:
- Backend SubAgent: Backend 코드만
- Frontend SubAgent: Frontend 코드만
- Test SubAgent: 테스트 코드만

→ 전문성 향상, 품질 개선

**3. 결과만 반환**

SubAgent는 중간 과정을 숨기고 결과만 반환합니다:
- Main Agent는 SubAgent의 사고 과정을 알 필요 없음
- 깔끔한 인터페이스
- 디버깅은 SubAgent 내부에서

**코드 리팩토링 예시 (상세)**

Main Agent 요청:
```
"이 함수를 리팩토링해줘:

def calculate_total(items):
    total = 0
    for item in items:
        if item['discount']:
            total += item['price'] * (1 - item['discount'])
        else:
            total += item['price']
    return total
"
```

SubAgent에게 전달되는 컨텍스트 (최소화):
```
- 작업: "함수 리팩토링"
- 함수 코드: (위 코드)
- 리팩토링 기준: "가독성, 성능, PEP8"
```

SubAgent가 받지 않는 것:
- 전체 프로젝트 구조
- 다른 파일들
- 프로젝트 배경

SubAgent 결과:
```python
def calculate_total(items):
    """아이템 리스트의 총 가격 계산 (할인 적용)"""
    return sum(
        item['price'] * (1 - item.get('discount', 0))
        for item in items
    )
```

Main Agent는 결과만 받아서 프로젝트에 통합합니다.

#### SubAgent 설계 원칙

**원칙 1: 단일 책임**

각 SubAgent는 하나의 명확한 책임만 가집니다.

나쁜 예:
```
CodeAgent: 코드 작성 + 테스트 + 문서화 + 배포
→ 너무 많은 책임
```

좋은 예:
```
CodeAgent: 코드 작성만
TestAgent: 테스트만
DocAgent: 문서화만
DeployAgent: 배포만
```

**원칙 2: 명확한 입력/출력 인터페이스**

SubAgent의 입력과 출력을 명확히 정의합니다.

```python
class BackendSubAgent:
    def execute(self, input: BackendInput) -> BackendOutput:
        """
        입력:
        - requirements: Backend 요구사항 (str)
        - api_spec: API 명세 (dict)
        - db_schema: 데이터베이스 스키마 (dict)
        
        출력:
        - code: 생성된 Backend 코드 (str)
        - tests: 생성된 테스트 코드 (str)
        - readme: 설명 문서 (str)
        """
        pass
```

**원칙 3: 상태 독립성**

SubAgent는 이전 실행의 상태에 의존하지 않습니다 (stateless).
- 매번 독립적으로 실행 가능
- 병렬 실행 가능
- 재실행 가능 (멱등성)

---

### 4.3 Context 공유 전략

#### 전역 Context (Shared Context)

**정의**

모든 Agent가 읽을 수 있는 공유 정보입니다.

**포함 대상**

1. **프로젝트 목표**
   - "블로그 웹사이트 개발"
   - "고객 만족도 향상"

2. **공통 지식**
   - 회사 코딩 스타일 가이드
   - API 명명 규칙
   - 공통 라이브러리

3. **현재 작업 상태**
   - 완료된 작업
   - 진행 중인 작업
   - 대기 중인 작업

4. **Agent 간 통신**
   - Agent A → Agent B 메시지
   - 공지사항

**LangGraph State 예시**

```python
from typing import TypedDict, List

class SharedState(TypedDict):
    """모든 Agent가 접근 가능한 Shared State"""
    
    # 프로젝트 정보
    project_goal: str
    requirements: dict
    
    # 현재 진행 상태
    completed_tasks: List[str]
    current_task: str
    
    # Agent 간 통신
    messages: List[dict]
    
    # 생성된 아티팩트
    generated_files: List[str]
```

#### Agent별 Context (Private Context)

**정의**

특정 Agent만 접근할 수 있는 전문 지식 및 도구입니다.

**포함 대상**

1. **전문 지식**
   - Backend Agent: FastAPI 베스트 프랙티스
   - Frontend Agent: React 디자인 패턴
   - DB Agent: 데이터베이스 최적화 기법

2. **전용 Tool**
   - Backend Agent: DB 접속 Tool
   - Frontend Agent: UI 컴포넌트 라이브러리
   - Test Agent: 테스트 프레임워크

3. **작업 기록**
   - Agent가 수행한 작업 로그
   - 중간 결과물
   - 디버그 정보

**구현 예시**

```python
class BackendAgent:
    def __init__(self):
        # Private Context
        self.specialist_knowledge = """
        FastAPI 베스트 프랙티스:
        1. Pydantic 모델 사용
        2. Dependency Injection 활용
        3. async/await 패턴
        ...
        """
        
        self.private_tools = [
            DatabaseTool(),  # DB 접속 Tool (다른 Agent는 접근 불가)
            SQLMigrationTool(),
        ]
        
        self.work_log = []  # 작업 기록 (Private)
    
    def execute(self, shared_state: SharedState):
        # Shared State 읽기
        requirements = shared_state["requirements"]
        
        # Private Context 사용
        code = self._generate_code(requirements, self.specialist_knowledge)
        
        # 작업 기록 (Private)
        self.work_log.append({"task": "code_generation", "result": code})
        
        # Shared State 업데이트
        shared_state["generated_files"].append("backend/main.py")
        
        return code
```

#### SubAgent Level 정의

**입력 인터페이스 설계**

```python
from pydantic import BaseModel

class BackendSubAgentInput(BaseModel):
    """Backend SubAgent 입력"""
    
    # 필수 입력
    api_requirements: str  # API 요구사항
    db_schema: dict  # 데이터베이스 스키마
    
    # 선택 입력
    existing_code: Optional[str] = None  # 기존 코드 (수정 시)
    constraints: Optional[List[str]] = None  # 제약 조건
```

**출력 인터페이스 설계**

```python
class BackendSubAgentOutput(BaseModel):
    """Backend SubAgent 출력"""
    
    # 필수 출력
    code: str  # 생성된 코드
    file_path: str  # 저장 경로
    
    # 선택 출력
    tests: Optional[str] = None  # 테스트 코드
    documentation: Optional[str] = None  # 문서
    errors: Optional[List[str]] = None  # 오류 메시지
```

**Tool 접근 권한 설정**

```python
class AgentToolAccess:
    """Agent별 Tool 접근 권한"""
    
    backend_agent_tools = [
        "database_query",  # DB 쿼리 Tool
        "run_python_code",  # Python 실행
        "read_file",  # 파일 읽기
        "write_file",  # 파일 쓰기
    ]
    
    frontend_agent_tools = [
        "run_npm_command",  # npm 명령
        "read_file",
        "write_file",
    ]
    
    test_agent_tools = [
        "run_pytest",  # pytest 실행
        "read_file",
    ]
    
    @staticmethod
    def get_tools(agent_type: str):
        """Agent 타입에 따라 Tool 반환"""
        if agent_type == "backend":
            return AgentToolAccess.backend_agent_tools
        elif agent_type == "frontend":
            return AgentToolAccess.frontend_agent_tools
        # ...
```

---

### 4.4 State vs File System

#### State (Memory/DB)

**특성**

- 구조화된 데이터
- 빠른 읽기/쓰기
- In-Memory 또는 Redis
- 휘발성 (세션 종료 시 사라질 수 있음)

**사용 사례**

1. **현재 작업 상태**
   ```python
   state = {
       "current_task": "backend_development",
       "progress": 0.6,
       "next_agent": "test_agent"
   }
   ```

2. **Agent 간 메시지**
   ```python
   state["messages"].append({
       "from": "backend_agent",
       "to": "frontend_agent",
       "content": "API 완성, 엔드포인트: /api/users"
   })
   ```

3. **결정 이력**
   ```python
   state["decisions"] = [
       {"decision": "Use FastAPI", "reason": "성능과 타입 안전성"},
       {"decision": "Use PostgreSQL", "reason": "복잡한 관계 데이터"}
   ]
   ```

**LangGraph State 구현**

```python
from langgraph.graph import StateGraph
from typing import TypedDict, List

class ProjectState(TypedDict):
    """프로젝트 State"""
    
    # 프로젝트 정보
    project_name: str
    requirements: dict
    
    # 진행 상태
    current_phase: str  # "planning", "development", "testing"
    completed_tasks: List[str]
    
    # Agent 간 통신
    messages: List[dict]
    
    # 생성된 파일 경로들
    file_paths: List[str]
    
    # 메타데이터
    start_time: str
    last_updated: str

# State Graph 생성
workflow = StateGraph(ProjectState)
```

#### File System

**특성**

- 비구조화/반구조화 데이터
- 영속성 (디스크에 저장)
- 대용량 데이터 저장 가능
- 상대적으로 느린 접근

**사용 사례**

1. **생성된 코드**
   ```
   /workspace/backend/main.py
   /workspace/frontend/App.tsx
   ```

2. **대용량 데이터**
   ```
   /data/training_data.csv (100MB)
   /data/images/ (1000개 이미지)
   ```

3. **로그 파일**
   ```
   /logs/agent_execution.log
   /logs/errors.log
   ```

4. **임시 파일**
   ```
   /tmp/intermediate_result.json
   ```

**File System Tool 구현**

```python
from langchain.tools import Tool
import os

def read_file_tool(file_path: str) -> str:
    """파일 읽기 Tool"""
    if not os.path.exists(file_path):
        return f"파일이 존재하지 않습니다: {file_path}"
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    return content

def write_file_tool(file_path: str, content: str) -> str:
    """파일 쓰기 Tool"""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return f"파일 저장 완료: {file_path}"

# Tool 등록
file_tools = [
    Tool(
        name="read_file",
        func=read_file_tool,
        description="파일을 읽습니다. 입력: file_path (str)"
    ),
    Tool(
        name="write_file",
        func=write_file_tool,
        description="파일을 씁니다. 입력: file_path, content (str)"
    ),
]
```

#### State vs File System 선택 기준

| 기준 | State | File System |
|------|-------|-------------|
| **데이터 크기** | 소량 (< 1MB) | 대량 (> 1MB) |
| **접근 빈도** | 매우 높음 | 중간~낮음 |
| **영속성** | 세션 중 | 영구 |
| **구조화** | 구조화 (dict) | 비구조화 (text) |
| **공유 범위** | 모든 Agent | Tool로 제어 |
| **예시** | 작업 상태, 메시지 | 코드, 데이터, 로그 |

**하이브리드 접근**

실무에서는 두 가지를 함께 사용합니다:

```python
# State에는 파일 경로만 저장
state["generated_files"] = [
    "/workspace/backend/main.py",
    "/workspace/frontend/App.tsx"
]

# 실제 파일 내용은 File System에
# Agent가 필요할 때 read_file Tool로 읽음
```

---

### 4.5 LangChain DeepAgents 아키텍처

#### DeepAgents 개요

**GitHub**: https://github.com/langchain-ai/deepagents

**핵심 개념**

LangChain DeepAgents는 Multi-Agent 시스템 구축을 위한 프레임워크로, LangGraph를 기반으로 합니다.

**주요 패턴**

1. **Supervisor Pattern**: Main Agent가 SubAgent들을 조율
2. **Hierarchical Pattern**: 계층적 Agent 구조
3. **Sequential Pattern**: Agent들이 순차적으로 작업
4. **Parallel Pattern**: Agent들이 병렬로 작업

#### Agent 간 메시지 전달

**LangGraph State Graph**

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict, List

class AgentState(TypedDict):
    """Agent 간 공유 State"""
    messages: List[dict]
    next_agent: str
    results: dict

# Agent 정의
def planning_agent(state: AgentState):
    """계획 수립 Agent"""
    # 작업 계획 수립
    plan = create_plan(state["messages"])
    
    # State 업데이트
    return {
        "messages": state["messages"] + [{"role": "planner", "content": plan}],
        "next_agent": "executor",
        "results": {"plan": plan}
    }

def executor_agent(state: AgentState):
    """실행 Agent"""
    plan = state["results"]["plan"]
    # 계획 실행
    result = execute_plan(plan)
    
    return {
        "messages": state["messages"] + [{"role": "executor", "content": result}],
        "next_agent": "reviewer",
        "results": {**state["results"], "execution": result}
    }

def reviewer_agent(state: AgentState):
    """검토 Agent"""
    result = state["results"]["execution"]
    # 결과 검토
    review = review_result(result)
    
    return {
        "messages": state["messages"] + [{"role": "reviewer", "content": review}],
        "next_agent": END,
        "results": {**state["results"], "review": review}
    }

# Graph 구성
workflow = StateGraph(AgentState)

workflow.add_node("planner", planning_agent)
workflow.add_node("executor", executor_agent)
workflow.add_node("reviewer", reviewer_agent)

workflow.add_edge("planner", "executor")
workflow.add_edge("executor", "reviewer")
workflow.add_edge("reviewer", END)

workflow.set_entry_point("planner")

app = workflow.compile()
```

#### 공유 State 관리

**TypedDict로 State 정의**

```python
from typing import TypedDict, List, Optional

class MultiAgentState(TypedDict):
    """Multi-Agent 시스템 State"""
    
    # 입력
    user_request: str
    requirements: dict
    
    # 진행 상태
    current_agent: str
    completed_agents: List[str]
    
    # Agent 결과물
    backend_code: Optional[str]
    frontend_code: Optional[str]
    tests: Optional[str]
    
    # 메시지 히스토리
    messages: List[dict]
    
    # 최종 결과
    final_output: Optional[dict]
```

**Reducer로 State 업데이트 관리**

```python
from typing import Sequence
from langchain_core.messages import BaseMessage

def messages_reducer(left: Sequence[BaseMessage], right: Sequence[BaseMessage]):
    """메시지 리스트를 병합하는 Reducer"""
    return left + right

class StateWithReducer(TypedDict):
    messages: Annotated[Sequence[BaseMessage], messages_reducer]
    # messages는 항상 추가만 됨 (덮어쓰지 않음)
```

#### Tool 기반 협업

**Agent가 다른 Agent의 결과를 Tool로 조회**

```python
from langchain.tools import Tool

def get_backend_result_tool() -> str:
    """Backend Agent의 결과를 조회하는 Tool"""
    # State에서 backend_code 가져오기
    return state.get("backend_code", "아직 생성되지 않음")

# Frontend Agent에게 Tool 제공
frontend_tools = [
    Tool(
        name="get_backend_api",
        func=get_backend_result_tool,
        description="Backend Agent가 생성한 API 정보를 조회합니다."
    )
]

# Frontend Agent가 Backend API 정보가 필요할 때
# get_backend_api Tool을 호출하여 확인
```

**비동기 처리**

```python
import asyncio

async def parallel_execution(state: MultiAgentState):
    """여러 Agent를 병렬로 실행"""
    
    # Backend와 Frontend를 병렬로 실행
    backend_task = asyncio.create_task(backend_agent(state))
    frontend_task = asyncio.create_task(frontend_agent(state))
    
    # 두 Agent 완료 대기
    backend_result, frontend_result = await asyncio.gather(
        backend_task,
        frontend_task
    )
    
    # 결과 통합
    return {
        "backend_code": backend_result,
        "frontend_code": frontend_result
    }
```

---

## 실습 섹션

(실습 내용은 03_tool_use_context_engineering.md의 실습 패턴과 유사하게 작성됩니다. 총 6개의 실습이 포함됩니다.)

### 실습 4-1: LangGraph 기본 Multi-Agent

**목표**: LangGraph로 간단한 Multi-Agent 시스템을 구축합니다.

### 실습 4-2: 공유/비공유 Context 설계

**목표**: Shared State와 Private Context를 분리하여 Agent를 구현합니다.

### 실습 4-3: SubAgent 패턴 구현

**목표**: Main Agent와 SubAgent로 구성된 시스템을 구현합니다.

### 실습 4-4: File System 기반 협업

**목표**: Agent 간 File System을 통해 데이터를 공유합니다.

### 실습 4-5: Claude Code 스타일 시스템

**목표**: Claude Code와 유사한 Main + SubAgent 시스템을 구현합니다.

### 실습 4-6: Tool 접근 제어

**목표**: Agent별로 사용 가능한 Tool을 제한합니다.

---

## 참고 자료

### 필수 자료

1. **LangChain DeepAgents GitHub**
   - https://github.com/langchain-ai/deepagents

2. **LangGraph 문서**
   - https://langchain-ai.github.io/langgraph/

3. **Multi-Agent Patterns**
   - Supervisor, Hierarchical, Sequential

### 권장 자료

4. **Claude Code 아키텍처**
   - Anthropic 블로그

5. **AutoGen (Microsoft)**
   - Multi-Agent 프레임워크

6. **CrewAI**
   - Role-based Multi-Agent 시스템

---

## 학습 체크리스트

### 이론 이해

- [ ] 공유 vs 비공유 Context 구분의 중요성을 이해한다
- [ ] SubAgent 패턴의 핵심 원칙을 안다
- [ ] State와 File System의 차이를 이해한다
- [ ] LangGraph State 관리 방법을 안다

### 실습 완료

- [ ] 실습 4-1~4-6 모두 완료

---

**다음 문서**: [05_references.md](./05_references.md)

**이전 문서**: [03_tool_use_context_engineering.md](./03_tool_use_context_engineering.md)

