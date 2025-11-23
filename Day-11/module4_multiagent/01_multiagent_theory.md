# Module 4: 멀티 에이전트 컨텍스트 엔지니어링 - 이론

## 학습 목표

1. **메모리 분류**: 단기 vs. 장기, 에피소드 vs. 의미론적
2. **상태 격리**: 선택적 컨텍스트 공유를 통한 보안
3. **ToolRuntime 패턴**: 현대적인 위임 아키텍처 (LangChain v1.0+)
4. **CompositeBackend**: 메모리 계층 분리 (상태 vs. 파일시스템)

---

## 1. 멀티 에이전트 컨텍스트 관리가 중요한 이유

### 핵심 과제

**단일 에이전트**:
```python
state = {
    "messages": [...],
    "api_key": "sk-...",
    "user_data": {"email": "user@company.com"},
    "intermediate_results": {...}
}
```
→ 모든 컨텍스트가 에이전트에 제공됨

**멀티 에이전트 문제**:
```python
orchestrator_state = {
    "api_key": "sk-...",  # 민감정보
    "user_data": {...},   # 개인정보
    "task_queue": [...]
}

# 신뢰할 수 없는 서브에이전트에 위임
subagent_state = orchestrator_state  # 보안 위험!
```

**질문**: 서브에이전트가 어떤 키를 볼 수 있어야 하는가?

**답변**: **필요한 것만** (최소 권한 원칙)

---

## 2. 메모리 분류

### 단기 vs. 장기 메모리

| 메모리 유형 | 저장소 | 수명 | 예시 |
|-------------|---------|----------|---------|
| **단기** | 대화 상태 | 현재 세션 | 최근 10개 메시지 |
| **에피소드 장기** | VectorDB / CheckpointDB | 세션 간 | "사용자가 2023-10-15에 매출에 대해 질문함" |
| **의미론적 장기** | 지식 그래프 / VectorDB | 영구 | "사용자는 파이 차트를 선호함" |
| **절차적** | 시스템 프롬프트 / Skills | 영구 | "플로팅 전에 항상 데이터 검증" |

**task.md (31-46행)에서**:

> "단기기억은 단순하게 '모든 턴'을 저장하는 것이 아니다. 기술적으론 모든 턴을 저장하지만, 의미적으론 모든 턴이 아닌 주제별로 저장한다."

**번역**: 단기 메모리는 기술적으로는 모든 턴을 저장하지만, 의미적으로는 주제 기반입니다.

---

### 단기 메모리: 대화 히스토리 관리

**과제**: 도구 메시지 비대화

```python
messages = [
    HumanMessage("ACME 매출 찾기"),
    AIMessage(content="", tool_calls=[...]),
    ToolMessage(content="<10KB의 CSV 데이터>", tool_call_id="..."),  # 비대화!
    AIMessage("매출은 $500M입니다"),
    HumanMessage("수익은 어떻습니까?"),
    AIMessage(content="", tool_calls=[...]),
    ToolMessage(content="<또 다른 10KB>", tool_call_id="..."),  # 더 많은 비대화!
]
```

**문제**: 5턴 후, 메시지 히스토리 = 50KB → 컨텍스트 윈도우 초과

**해결책**:

1. **도구 메시지 요약**
   ```python
   # 전체 10KB CSV 대신
   ToolMessage(content="데이터베이스에서 100행 검색. 요약: 매출 $500M, 수익 $120M")
   ```

2. **대용량 데이터를 별도로 저장**
   ```python
   # 도구가 콘텐츠 대신 파일 경로 반환
   ToolMessage(content="/workspace/results.csv에 데이터 저장됨 (100행)")
   ```

3. **오래된 메시지 제거**
   ```python
   from langgraph.checkpoint import MemorySaver
   # 최근 N개 메시지만 유지, 오래된 것은 요약
   ```

---

### 장기 메모리: 무엇을 언제 저장할지

**task.md (43-46행)에서**:

> "장기 기억은 '어떤 것을 기억하게 할 것인가'를 정하는 것이 항상 어렵다. 만약, 페르소나 챗봇이라면 사용자의 개인화된 경험을 저장할 것이다."

**사용 사례별 예시**:

| 사용 사례 | 장기 저장 대상 |
|----------|-------------------------|
| **고객 지원 봇** | 이전 문제, 해결책, 사용자 선호도 |
| **데이터 분석 에이전트** | 사용자의 일반적인 쿼리, 선호하는 시각화 |
| **코딩 어시스턴트** | 프로젝트 구조, 코딩 스타일, 빈번한 작업 |

**저장 옵션**:
- **VectorDB** (의미론적 검색): "사용자가 유사한 질문을 했을 때..."
- **GraphDB** (관계): 사용자 → 프로젝트 → 파일 → 의존성
- **관계형 DB** (구조화됨): 사용자 선호도 테이블

**핵심 원칙**: 장기 기억 ≠ GraphDB. 쿼리 패턴에 맞는 것을 사용하세요.

---

## 3. ToolRuntime: 현대적인 위임 패턴 (LangChain v1.0+)

### 이전 패턴 (LangChain 0.x)

```python
from typing import Annotated
from langgraph.graph.state import InjectedState

@tool
def delegate_to_subagent(
    instruction: str,
    state: Annotated[dict, InjectedState],
    config: Annotated[dict, InjectedConfig],
) -> Command:
    # 여러 파라미터, 장황함
    pass
```

**문제점**:
- 장황함 (여러 `Annotated` 파라미터)
- 발견하기 어려움 (상태에 무엇이 있는지?)

---

### 새로운 패턴 (LangChain v1.0+)

**Day-09/README_TOOLRUNTIME_HANDOFF.md에서**:

```python
from langchain.tools import ToolRuntime
from langgraph.types import Command

@tool
def delegate_to_analyst(
    instruction: str,
    runtime: ToolRuntime,  # 단일 파라미터!
) -> Command:
    """데이터 분석을 위해 analyst에 위임 ('files' 접근만 가능)."""

    # runtime을 통해 모든 것에 접근
    # - runtime.state: 전체 상태 dict
    # - runtime.config: RunnableConfig
    # - runtime.store: 영구 저장소
    # - runtime.tool_call_id: 현재 도구 호출 ID

    # 보안: 필요한 상태 키만 화이트리스트
    filtered_state = {
        k: v for k, v in runtime.state.items()
        if k in ["files"]  # analyst는 api_keys, user_data를 볼 수 없음!
    }

    # instruction을 새 메시지로 추가
    filtered_state["messages"] = [HumanMessage(content=instruction)]

    # ToolMessage + Command 반환
    tool_msg = ToolMessage(
        content=f"analyst에게 위임됨: {instruction}",
        tool_call_id=runtime.tool_call_id
    )

    return Command(
        goto="data_analyst",
        update={
            **filtered_state,
            "messages": runtime.state["messages"] + [tool_msg]
        }
    )
```

**장점**:
- 단일 파라미터 (더 깔끔함)
- 모든 컨텍스트에 접근 (상태, 설정, 저장소)
- 명시적 필터링 (보안)

---

### 보안: 상태 격리 예시

```python
# Orchestrator 상태
orchestrator_state = {
    "api_key": "sk-secret",  # 민감정보
    "user_email": "ceo@company.com",  # 개인정보
    "files": ["/workspace/report.pdf"],  # 공유 가능
    "analysis_results": {...}  # 공유 가능
}

# 위임 1: Orchestrator → File Processor
@tool
def delegate_to_file_processor(instruction: str, runtime: ToolRuntime):
    # File processor는 'files'만 필요
    return Command(
        goto="file_processor",
        update={"files": runtime.state["files"]}  # 안전
    )

# 위임 2: File Processor → Analyst
@tool
def delegate_to_analyst(instruction: str, runtime: ToolRuntime):
    # Analyst는 'files' + 'analysis_results' 필요
    return Command(
        goto="analyst",
        update={
            "files": runtime.state["files"],
            "analysis_results": runtime.state.get("analysis_results", {})
        }
    )

# 위임 3: Analyst → Writer
@tool
def delegate_to_writer(instruction: str, runtime: ToolRuntime):
    # Writer는 'analysis_results'만 필요 (파일 없음, API 키 없음!)
    return Command(
        goto="writer",
        update={"analysis_results": runtime.state["analysis_results"]}
    )
```

**보안 테스트**: 어떤 서브에이전트도 `api_key`에 접근할 수 있는가? 아니오

---

## 4. CompositeBackend: 메모리 계층 분리

**Day-09/README_FILE_STORAGE.md에서**:

### 문제: 파일을 어디에 저장할 것인가?

**옵션**:
1. **LangGraph 상태** (기본): 파일이 메모리에 저장됨 → 세션 후 삭제
2. **파일시스템**: 파일이 세션 간 지속됨

**질문**: 언제 무엇을 사용하는가?

**답변**: 파일 수명에 따라 다름

| 파일 유형 | 저장소 | 예시 |
|-----------|---------|---------|
| **임시** (세션만) | 상태 | `/temp/cache.json`, `/scratch/intermediate.csv` |
| **영구** (사용자 대상) | 파일시스템 | `/workspace/reports/final_report.pdf` |
| **공유** (멀티 에이전트) | 파일시스템 | `/workspace/shared/data.csv` |

---

### CompositeBackend: 경로 기반 라우팅

```python
from deepagents.backends import CompositeBackend, StateBackend, FilesystemBackend
from pathlib import Path

WORKSPACE_DIR = Path("/workspace")

def create_composite_backend(runtime):
    """CompositeBackend를 위한 팩토리 함수."""
    return CompositeBackend(
        default=StateBackend(runtime),  # 기본: 임시 저장소
        routes={
            "/workspace/": FilesystemBackend(  # 영구 저장소
                root_dir=WORKSPACE_DIR,
                virtual_mode=True  # 보안: WORKSPACE_DIR 밖으로 나갈 수 없음
            )
        }
    )

# 시스템 프롬프트가 에이전트를 안내
FILE_STORAGE_RULES = """
## 파일 저장 규칙

**영구 파일**: `/workspace/` 사용 (세션 후 유지됨)
**임시 파일**: `/temp/`, `/cache/` 사용 (세션 후 삭제됨)

예시:
- `/workspace/reports/final.pdf` ← 사용자가 나중에 다운로드
- `/temp/intermediate_calc.json` ← 일회용 데이터
"""

agent = create_deep_agent(
    model="gpt-4",
    tools=[],
    backend=create_composite_backend,  # 팩토리!
    system_prompt=FILE_STORAGE_RULES
)
```

**에이전트 동작**:
```python
# 에이전트가 /workspace/에 쓰기 → 디스크에 저장
agent.invoke({"messages": ["결과를 /workspace/output/report.pdf에 저장"]})

# 에이전트가 /temp/에 쓰기 → 상태에 저장 (일시적)
agent.invoke({"messages": ["중간 데이터를 /temp/cache.json에 캐시"]})
```

**세션 종료 후**:
- `/workspace/output/report.pdf`는 디스크에 여전히 존재
- `/temp/cache.json`은 삭제됨 (상태 클리어)

---

### 멀티 에이전트 파일 공유

```python
# 시나리오: Researcher → Analyst → Writer 파이프라인

CompositeBackend(
    default=StateBackend(runtime),
    routes={
        "/workspace/shared/": FilesystemBackend(...),  # 모든 에이전트 공유
        "/workspace/researcher/": FilesystemBackend(...),  # Researcher만
        "/workspace/analyst/": FilesystemBackend(...),  # Analyst만
    }
)

# Researcher가 shared에 저장
researcher: "검색 결과를 /workspace/shared/papers.json에 저장"

# Analyst가 shared 읽고, 자신의 디렉토리에 쓰기
analyst: "/workspace/shared/papers.json 로드, 분석, /workspace/analyst/analysis.csv에 저장"

# Writer가 둘 다 읽기
writer: "/workspace/shared/papers.json과 /workspace/analyst/analysis.csv 읽고, 보고서를 /workspace/shared/final_report.md에 작성"
```

**장점**:
- 명시적 공유 (`/workspace/shared/`만)
- 에이전트 격리 (각자 자신의 디렉토리)
- 세션 간 지속

---

## 5. 모범 사례 요약

### 해야 할 것

1. **상태 격리**:
   ```python
   # 필요한 키만 화이트리스트
   filtered = {k: v for k, v in state.items() if k in allowed_keys}
   ```

2. **도구 메시지 정리**:
   ```python
   # 대용량 도구 출력 요약
   ToolMessage(content=f"{len(rows)}행 검색. 요약: ...")
   ```

3. **CompositeBackend**:
   ```python
   # 임시 vs. 영구 분리
   "/workspace/" → 파일시스템 (유지)
   "/temp/" → 상태 (폐기)
   ```

4. **장기 메모리**:
   ```python
   # 사용자 선호도만 저장, 일시적 데이터는 제외
   user_prefs = {"viz_type": "bar_chart", "theme": "dark"}
   ```

---

### 하지 말아야 할 것

1. **서브에이전트에 전체 상태 전달**:
   ```python
   # api_key, user_data 유출
   Command(goto="subagent", update=full_state)
   ```

2. **원시 도구 메시지 저장**:
   ```python
   # 메시지 히스토리에 10KB CSV
   ToolMessage(content=huge_csv)
   ```

3. **파일 경로 하드코딩**:
   ```python
   # 에이전트가 저장 계층을 선택할 수 없음
   save_to_disk("/workspace/output.csv")  # 항상 영구
   ```

4. **장기 메모리 과다 저장**:
   ```python
   # 모든 대화 턴을 저장하지 마세요
   # 의미적으로 중요한 정보만 저장
   ```

---

## 6. 외부 리소스

### 공식 문서

1. **[LangGraph ToolRuntime 참조](https://langchain-ai.github.io/langgraph/reference/prebuilt/#toolruntime)**
   - API 문서

2. **[LangGraph 멀티 에이전트 협업](https://langchain-ai.github.io/langgraph/tutorials/multi_agent/multi-agent-collaboration/)**
   - 공유 vs. 격리된 상태 패턴

3. **[MongoDB + LangGraph 장기 메모리](https://www.mongodb.com/company/blog/product-release-announcements/powering-long-term-memory-for-agents-langgraph)**
   - 세션 간 메모리 아키텍처

---

## 다음: 실습

➡️ **02_toolruntime_handoffs_practice.ipynb**: 상태 격리를 사용한 3개 에이전트 파이프라인 구현

➡️ **03_compositebackend_practice.ipynb**: 메모리 계층 인식 멀티 에이전트 시스템 구축

**참고 자료**:
- **Day-09/README_TOOLRUNTIME_HANDOFF.md**
- **Day-09/README_FILE_STORAGE.md** (CompositeBackend)
- **Day-09/graphs.py** (백엔드 팩토리가 있는 DeepAgent)
- **Day-03/03_multi_agent_patterns.ipynb** (5가지 패턴)
