# Day 3: Tool Use Context Engineering

## 목차

1. [학습 목표](#학습-목표)
2. [이론 섹션](#이론-섹션)
   - [3.1 Reason-Acting (ReAct) 원리](#31-reason-acting-react-원리)
   - [3.2 MCP 폭발과 Tool 선택 확률 문제](#32-mcp-폭발과-tool-선택-확률-문제)
   - [3.3 Claude Skills vs MCP의 차이](#33-claude-skills-vs-mcp의-차이)
   - [3.4 Tool Description 최적화](#34-tool-description-최적화)
3. [실습 섹션](#실습-섹션)
4. [참고 자료](#참고-자료)
5. [학습 체크리스트](#학습-체크리스트)

---

## 학습 목표

본 Day를 완료하면 다음을 달성할 수 있습니다:

1. **ReAct (Reasoning-Acting) 패러다임을 이해하고** Tool Context의 중요성을 설명할 수 있다
2. **MCP 폭발 문제와 Tool 선택 확률 감소 현상을** 이해하고 해결 전략을 제시할 수 있다
3. **Claude Skills와 MCP의 차이를 명확히 구분하고** 각각의 적합한 사용 사례를 판단할 수 있다
4. **Tool Description을 최적화하여** LLM이 올바른 Tool을 선택하도록 유도할 수 있다
5. **Gateway Pattern과 SKILL.md 작성법을 실무에 적용**할 수 있다

**예상 학습 시간**: 3시간 (이론 1.5시간 + 실습 1.5시간)

---

## 이론 섹션

### 3.1 Reason-Acting (ReAct) 원리

#### ReAct 패러다임의 탄생

**배경 (2022년)**

기존 LLM 접근 방식의 한계:
- **Reasoning-only**: 생각만 하고 행동하지 못함 (외부 정보 접근 불가)
- **Acting-only**: 행동만 하고 생각하지 못함 (왜 그렇게 했는지 설명 불가)

ReAct 논문 (Yao et al., 2022)은 두 가지를 결합했습니다:
- **Reasoning (추론)**: 왜 이 행동을 해야 하는지 생각
- **Acting (행동)**: 실제로 Tool을 사용하여 행동

#### ReAct 사이클

**기본 구조**

```
Thought (생각) → Action (도구 사용) → Observation (결과 관찰) → 반복
```

**실제 예시**

질문: "OpenAI의 CEO는 누구인가?"

```
Thought 1: OpenAI의 현재 CEO 정보를 알기 위해 검색이 필요하다.
Action 1: search("OpenAI CEO 2024")
Observation 1: Sam Altman은 OpenAI의 CEO입니다.

Thought 2: Sam Altman이 CEO라는 정보를 얻었다. 이제 답변할 수 있다.
Action 2: finish("Sam Altman")
```

**왜 ReAct인가?**

1. **투명성**: 각 단계에서 무슨 생각을 했는지 명확
2. **디버깅 용이**: 어디서 잘못되었는지 파악 가능
3. **신뢰성**: 추론 과정을 볼 수 있어 신뢰 증가
4. **오류 수정**: 잘못된 행동을 다음 Thought에서 수정 가능

#### Tool Context의 중요성 증가

**Coding Agent의 발달**

2023-2024년 Coding Agent 폭발:
- Claude Code (Anthropic)
- GitHub Copilot Workspace
- Cursor Composer
- Devin (Cognition AI)
- Replit Agent

이들의 공통점: **수십~수백 개의 Tool 사용**

**Tool 없이는 불가능**

Coding Agent가 Tool 없이 할 수 있는 것:
- 코드 생성 (텍스트 출력)

Coding Agent가 Tool로 할 수 있는 것:
- 파일 읽기/쓰기
- 터미널 명령 실행
- Git 조작
- 디버거 실행
- 테스트 실행
- 웹 브라우징
- API 호출
- 데이터베이스 쿼리

→ Tool이 없으면 "생각만 하는" Agent

#### 실제 세계와의 상호작용

**Tool = LLM의 손과 발**

LLM은 기본적으로:
- 텍스트만 입력받고
- 텍스트만 출력함

Tool을 통해:
- 파일 시스템 접근
- 네트워크 요청
- 데이터베이스 쿼리
- 계산 수행
- 이미지 생성/분석
- 음성 인식/합성

→ Tool = LLM을 현실 세계와 연결하는 인터페이스

**Tool Context = Tool 사용 설명서**

LLM이 Tool을 올바르게 사용하려면:
- Tool의 이름과 기능을 알아야 함
- 어떤 인자가 필요한지 알아야 함
- 언제 사용해야 하는지 판단해야 함
- 결과를 어떻게 해석해야 하는지 알아야 함

→ Tool Context = 이 모든 정보

---

### 3.2 MCP 폭발과 Tool 선택 확률 문제

#### MCP (Model Context Protocol)의 등장

**정의**

MCP는 Anthropic이 2024년에 발표한 Tool 표준화 프로토콜입니다.

**목적**

- Tool의 인터페이스 표준화
- Tool 재사용성 증가
- Tool 생태계 구축

**결과**

MCP 발표 후 몇 주 만에:
- 수백 개의 MCP 서버 등장
- GitHub, Slack, Jira, Google Drive, AWS, Azure 등
- 커뮤니티에서 수천 개의 Tool 생성

→ **Tool 폭발**

#### Tool 개수와 선택 확률 문제

**문제 정의**

Tool이 많을수록 올바른 Tool을 선택할 확률이 감소합니다.

**수학적 분석**

가정:
- LLM이 각 Tool을 동일하게 이해한다고 가정
- Tool Description이 모두 명확하다고 가정

Tool 개수별 선택 확률 (이상적 케이스):
- 5개 Tool: 1/5 = 20%
- 10개 Tool: 1/10 = 10%
- 50개 Tool: 1/50 = 2%

현실은 더 나쁨:
- Tool Description이 불명확하거나 유사한 경우
- LLM의 주의력(attention) 분산
- Token 제한으로 모든 Tool을 컨텍스트에 넣지 못하는 경우

**실험 결과 (예시)**

질문: "Jira에 이슈를 생성해줘"

Tool 5개 (Jira 관련):
- `create_jira_issue`: 선택 확률 85%
- `update_jira_issue`: 선택 확률 10%
- 기타: 5%

Tool 50개 (다양한 서비스):
- `create_jira_issue`: 선택 확률 40%
- 잘못된 Tool: 60%

→ Tool이 10배 증가하면 정확도가 절반으로 감소

#### Miller's Law (7±2 법칙)

**인지과학 관점**

George Miller (1956):
- 인간의 단기 기억은 7±2개 항목만 처리 가능
- 5~9개 정도가 적정

**LLM에 적용**

LLM도 유사한 제약:
- 너무 많은 Tool → Attention 분산
- Transformer의 Attention 메커니즘 한계
- Token 제한

**권장 Tool 개수**

실무 경험 기반:
- **3~7개**: 최적 (거의 모든 경우 올바른 선택)
- **10~15개**: 괜찮음 (가끔 실수)
- **20개 이상**: 위험 (빈번한 실수)
- **50개 이상**: 매우 위험 (랜덤에 가까움)

#### 해결 전략

**전략 1: Tool 개수 제한**

꼭 필요한 Tool만 제공:
- 유사한 Tool은 하나로 통합
- 사용 빈도가 낮은 Tool 제거
- 컨텍스트에 따라 동적으로 Tool 선택

**전략 2: Tool Description 최적화**

각 Tool을 명확하게 구분:
- 이름을 명확하게
- Description을 구체적으로
- 사용 시점을 명시

**전략 3: Gateway Pattern**

여러 Tool을 하나의 Gateway Tool로 통합:
```
10개 CRUD Tool → 1개 Gateway Tool
create_user(), update_user(), delete_user(), ...
→ manage_user(action="create|update|delete", ...)
```

**전략 4: Multi-Turn Selection**

Tool 선택을 여러 단계로 분리:
```
Turn 1: "어떤 작업을 하시겠습니까? (1) 조회 (2) 생성 (3) 수정"
Turn 2: 선택에 따라 해당 카테고리의 Tool만 활성화
```

**전략 5: Hierarchical Tool Organization**

Tool을 계층적으로 구성:
```
Level 1: 카테고리 선택 (Jira, GitHub, Slack)
Level 2: 작업 선택 (생성, 조회, 수정, 삭제)
Level 3: 구체적 Tool 실행
```

---

### 3.3 Claude Skills vs MCP의 차이

#### 에이전트 자율성 3단계

**Anthropic의 관점**

에이전트 발전 단계:

**1단계: 단일 프롬프트 (Single Prompt)**
- 가장 취약
- LLM에게 프롬프트만 전달
- 외부 정보 접근 불가
- 예: "Python 코드를 작성해줘"

**2단계: 도구 호출 (Tool Calling)**
- 고전적 모델
- LLM이 미리 정의된 Tool을 호출
- 새로운 추상화 필요 (API마다 다른 인터페이스)
- 예: `create_jira_issue(title="...", description="...")`

**3단계: 스크립팅 (Scripting)**
- 가장 강력하고 유연
- 에이전트가 원시 환경에 직접 접근
- CLI, 스크립트, 문서를 직접 읽고 실행
- 예: `jira create issue --title "..." --description "..."`

→ **Skills는 3단계를 공식화한 것**

#### Claude Skills

**정의**

Claude Skills는 "Scripting 계층"을 공식화한 제품입니다.

**핵심 아이디어**

Tool을 미리 정의하지 말고, **CLI/스크립트 사용법을 문서화**하여 Agent에게 제공합니다.

**SKILL.md 파일**

CLI 및 스크립트를 체계적으로 문서화하는 Markdown 파일:

```markdown
# Jira CLI Skill

## Overview
Jira CLI를 사용하여 Jira 이슈를 관리합니다.

## Installation
npm install -g jira-cli

## Authentication
export JIRA_TOKEN="your-token"

## Commands

### Create Issue
jira create issue --project PROJECT --type TYPE --title "TITLE" --description "DESC"

Example:
jira create issue --project MYPROJ --type Bug --title "Fix login" --description "Login button not working"

### List Issues
jira list issues --project PROJECT [--status STATUS]

Example:
jira list issues --project MYPROJ --status "In Progress"

### Update Issue
jira update issue ISSUE-123 --status STATUS --comment "COMMENT"

Example:
jira update issue MYPROJ-42 --status "Done" --comment "Fixed the bug"
```

**동작 방식**

1. Agent가 SKILL.md를 읽음
2. 사용자 요청: "Jira에 버그 이슈 생성해줘"
3. Agent가 SKILL.md에서 `create issue` 명령어를 찾음
4. Agent가 즉석에서 명령어를 작성:
   ```
   jira create issue --project MYPROJ --type Bug --title "..." --description "..."
   ```
5. 명령어 실행

**장점**

1. **유연성**: API가 변경되어도 SKILL.md만 업데이트
2. **강력함**: CLI의 모든 기능 사용 가능
3. **간단함**: Tool 정의 불필요
4. **표준화**: CLI 표준 사용
5. **학습 용이**: Agent가 문서만 읽으면 됨

**단점**

1. **보안 위험**: CLI 명령 실행 권한 필요
2. **디버깅 어려움**: 명령어 오류 시 파악 어려움
3. **LLM 의존**: Agent가 명령어를 잘못 생성할 수 있음

#### MCP의 새로운 역할

**기존 MCP (나쁜 예)**

REST API를 그대로 미러링하는 비대한 MCP:

```python
# 나쁜 MCP: 50개 Tool
tools = [
    jira_create_issue(),
    jira_update_issue(),
    jira_delete_issue(),
    jira_get_issue(),
    jira_list_issues(),
    jira_add_comment(),
    jira_update_comment(),
    jira_delete_comment(),
    jira_assign_issue(),
    jira_change_status(),
    # ... 40개 더
]
```

문제:
- Tool 폭발 (50개)
- 선택 확률 감소
- 유지보수 어려움
- API 변경 시 모든 Tool 수정

**새로운 MCP (좋은 예)**

1~3개의 **고수준 Tool**만 제공하는 단순한 게이트웨이:

```python
# 좋은 MCP: 2개 Tool
tools = [
    download_raw_data(filters=...),      # 데이터 게이트웨이
    execute_code_in_environment(code=...)  # Code Runner
]
```

**MCP의 역할 변경**

기존: 모든 작업을 Tool로 제공
→ 새로운: 인증, 네트워킹, 보안 경계만 관리

```
[사용자] → [MCP: 인증/보안] → [Agent: CLI 명령 생성] → [실행]
```

MCP는:
- 인증 토큰 관리
- 네트워크 요청 프록시
- 보안 샌드박스 제공
- Raw 데이터 다운로드

Agent는:
- CLI 명령어 작성
- 스크립트 생성
- 결과 해석

#### 실제 마이그레이션 사례

**Before: 비대한 MCP**

```python
# Jira MCP: 30개 Tool
jira_mcp = [
    create_issue(), update_issue(), delete_issue(),
    get_issue(), list_issues(), search_issues(),
    add_comment(), update_comment(), delete_comment(),
    assign_issue(), unassign_issue(), change_assignee(),
    transition_issue(), get_transitions(), list_statuses(),
    add_attachment(), get_attachment(), delete_attachment(),
    link_issue(), unlink_issue(), get_links(),
    add_watcher(), remove_watcher(), list_watchers(),
    create_sprint(), update_sprint(), delete_sprint(),
    add_to_sprint(), remove_from_sprint(),
    create_epic(), update_epic(), add_to_epic(),
]
```

**After: Skills + Minimal MCP**

```python
# Jira MCP: 1개 Tool (데이터 게이트웨이만)
jira_mcp = [
    execute_jira_cli(command=str)  # CLI 명령만 실행
]

# SKILL.md
"""
# Jira CLI Skill

## Commands
- jira create issue ...
- jira update issue ...
- jira delete issue ...
(전체 CLI 문서화)
"""
```

**실제 사례 (Anthropic 내부)**

Anthropic은 다음과 같이 마이그레이션했다고 발표:

1. **유지한 MCP**: Playwright (복잡하고 상태 유지 필요)
2. **Skills로 전환**: Jira, AWS, Slack (stateless CLI 작업)

결과:
- Tool 개수: 200개 → 10개
- 선택 정확도: 60% → 95%
- 유지보수: 매우 어려움 → 쉬움

---

### 3.4 Tool Description 최적화

#### name (Tool 이름) 작성 원칙

**원칙 1: 명확하고 구별되는 이름**

나쁜 예:
```python
get_data()
fetch_data()
retrieve_data()
```
→ 모두 비슷해서 헷갈림

좋은 예:
```python
get_customer_purchase_history()
fetch_product_inventory()
retrieve_user_profile()
```
→ 각각 무엇을 하는지 명확

**원칙 2: 동사 + 명사 패턴**

```
[동사]_[대상]_[세부사항]

예시:
create_jira_issue()
update_customer_profile()
delete_expired_sessions()
calculate_monthly_revenue()
```

**원칙 3: 일관된 명명 규칙**

같은 카테고리의 Tool은 일관된 패턴:
```python
# CRUD 작업
create_user()
read_user()
update_user()
delete_user()

# 또는
user_create()
user_read()
user_update()
user_delete()
```

#### description (설명) 작성 원칙

**원칙 1: 언제 사용하는지 명시**

나쁜 예:
```python
description = "Get data"
```

좋은 예:
```python
description = """
고객의 과거 구매 이력을 조회할 때 사용합니다.
고객 ID를 입력받아 구매 날짜, 상품명, 금액 리스트를 반환합니다.

사용 시점:
- 고객의 구매 패턴을 분석할 때
- 추천 시스템을 위해 구매 이력이 필요할 때
- 고객 문의 시 과거 구매 확인이 필요할 때
"""
```

**원칙 2: 입력과 출력 명시**

```python
description = """
주문 상태를 업데이트합니다.

입력:
- order_id (문자열): 주문 고유 ID
- new_status (문자열): 새로운 상태 ("pending", "shipped", "delivered", "cancelled")
- note (문자열, 선택): 상태 변경 사유

출력:
- success (불리언): 업데이트 성공 여부
- message (문자열): 결과 메시지
- updated_at (문자열): 업데이트 시각 (ISO 8601)

예시:
update_order_status(
    order_id="ORD-12345",
    new_status="shipped",
    note="FedEx tracking: 1234567890"
)
→ {"success": true, "message": "Order status updated", "updated_at": "2024-11-23T10:30:00Z"}
"""
```

**원칙 3: 예시 포함**

```python
description = """
Jira 이슈를 생성합니다.

예시 1: 버그 리포트
create_jira_issue(
    project="MYPROJ",
    type="Bug",
    title="Login button not working",
    description="Users cannot click the login button on mobile"
)

예시 2: 새로운 기능 요청
create_jira_issue(
    project="MYPROJ",
    type="Feature",
    title="Add dark mode",
    description="Implement dark mode for the entire application"
)
"""
```

#### args_schema (인자 스키마) 설계

**Pydantic 활용**

```python
from pydantic import BaseModel, Field
from typing import Literal

class CreateIssueArgs(BaseModel):
    """Jira 이슈 생성 인자"""
    
    project: str = Field(
        description="프로젝트 키 (예: MYPROJ, TEAM)",
        examples=["MYPROJ", "TEAM"]
    )
    
    type: Literal["Bug", "Feature", "Task", "Story"] = Field(
        description="이슈 타입 (Bug, Feature, Task, Story 중 하나)",
        examples=["Bug"]
    )
    
    title: str = Field(
        description="이슈 제목 (짧고 명확하게)",
        min_length=5,
        max_length=100,
        examples=["Fix login button"]
    )
    
    description: str = Field(
        description="이슈 상세 설명 (재현 방법, 예상 동작 등)",
        examples=["Users cannot click the login button on mobile devices"]
    )
    
    priority: Literal["High", "Medium", "Low"] = Field(
        default="Medium",
        description="우선순위 (기본값: Medium)"
    )
```

**명확한 타입 지정**

```python
# 나쁜 예: 모호한 타입
def search_users(query):  # query가 뭔지 불명확
    pass

# 좋은 예: 명확한 타입
def search_users(
    name: Optional[str] = None,
    email: Optional[str] = None,
    department: Optional[str] = None,
    limit: int = 10
):
    """
    사용자를 검색합니다.
    name, email, department 중 하나 이상 제공 필요.
    """
    pass
```

#### 헷갈리는 Tool 통합 전략

**문제: 유사한 Tool들**

```python
# 문제: 10개의 유사한 Tool
create_jira_issue()
update_jira_issue()
delete_jira_issue()
get_jira_issue()
list_jira_issues()
search_jira_issues()
assign_jira_issue()
comment_jira_issue()
transition_jira_issue()
link_jira_issue()
```

**해결책 1: Gateway Tool**

```python
def manage_jira_issue(
    action: Literal["create", "update", "delete", "get", "list", "assign"],
    params: dict
) -> dict:
    """
    Jira 이슈를 관리하는 통합 Tool입니다.
    
    action: 수행할 작업
    - "create": 새 이슈 생성
    - "update": 기존 이슈 업데이트
    - "delete": 이슈 삭제
    - "get": 특정 이슈 조회
    - "list": 이슈 목록 조회
    - "assign": 이슈 담당자 지정
    
    params: action에 따라 필요한 파라미터 (dict)
    
    예시:
    manage_jira_issue(
        action="create",
        params={
            "project": "MYPROJ",
            "type": "Bug",
            "title": "Fix login",
            "description": "..."
        }
    )
    """
    if action == "create":
        return _create_issue(**params)
    elif action == "update":
        return _update_issue(**params)
    # ...
```

장점:
- Tool 개수: 10개 → 1개
- 선택 확률: 10% → 100%

단점:
- params 구조가 복잡해질 수 있음
- 각 action의 파라미터를 description에 명시해야 함

**해결책 2: 카테고리별 분리**

```python
# 3개 Tool로 축소
def jira_issue_crud(action, params):
    """이슈 생성/조회/수정/삭제"""
    pass

def jira_issue_workflow(action, params):
    """이슈 상태 전환, 담당자 지정"""
    pass

def jira_issue_collaboration(action, params):
    """댓글, 첨부파일, 링크"""
    pass
```

---

## 실습 섹션

### 실습 3-1: Tool Selection 실험

**목표**: 명확한 Tool과 모호한 Tool의 선택 정확도를 비교합니다.

**단계별 구현**

```python
from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# 1. 모호한 Tool들 (나쁜 예)
ambiguous_tools = [
    Tool(
        name="get_data",
        func=lambda x: "고객 데이터",
        description="Get data"
    ),
    Tool(
        name="fetch_info",
        func=lambda x: "제품 정보",
        description="Fetch information"
    ),
    Tool(
        name="retrieve_records",
        func=lambda x: "주문 기록",
        description="Retrieve records"
    ),
]

# 2. 명확한 Tool들 (좋은 예)
clear_tools = [
    Tool(
        name="get_customer_profile",
        func=lambda x: "고객 데이터",
        description="""
        고객의 기본 프로필 정보를 조회합니다.
        
        사용 시점: 고객 이름, 이메일, 전화번호 등 기본 정보가 필요할 때
        입력: customer_id (문자열)
        출력: 고객 프로필 (이름, 이메일, 전화번호, 가입일)
        
        예시: get_customer_profile("C12345")
        """
    ),
    Tool(
        name="get_product_details",
        func=lambda x: "제품 정보",
        description="""
        제품의 상세 정보를 조회합니다.
        
        사용 시점: 제품 이름, 가격, 재고, 설명 등이 필요할 때
        입력: product_id (문자열)
        출력: 제품 상세 (이름, 가격, 재고, 카테고리, 설명)
        
        예시: get_product_details("P67890")
        """
    ),
    Tool(
        name="get_order_history",
        func=lambda x: "주문 기록",
        description="""
        고객의 과거 주문 내역을 조회합니다.
        
        사용 시점: 고객의 구매 이력, 주문 상태 확인이 필요할 때
        입력: customer_id (문자열)
        출력: 주문 목록 (주문 ID, 날짜, 상품, 금액, 상태)
        
        예시: get_order_history("C12345")
        """
    ),
]

# 3. 테스트 질문들
test_questions = [
    "고객 C12345의 이메일 주소를 알려줘",
    "제품 P67890의 가격은 얼마야?",
    "고객 C12345가 지금까지 뭘 샀는지 보여줘",
]

# 4. 실험 함수
def test_tool_selection(tools, questions):
    """Tool 선택 테스트"""
    
    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )
    
    results = []
    
    for question in questions:
        print(f"\n{'='*80}")
        print(f"질문: {question}")
        print(f"{'='*80}\n")
        
        try:
            response = agent.run(question)
            results.append({"question": question, "success": True, "response": response})
        except Exception as e:
            results.append({"question": question, "success": False, "error": str(e)})
    
    return results

# 5. 모호한 Tool 테스트
print("\n" + "="*80)
print("모호한 Tool 테스트")
print("="*80)

ambiguous_results = test_tool_selection(ambiguous_tools, test_questions)

# 6. 명확한 Tool 테스트
print("\n" + "="*80)
print("명확한 Tool 테스트")
print("="*80)

clear_results = test_tool_selection(clear_tools, test_questions)

# 7. 결과 비교
print("\n" + "="*80)
print("결과 비교")
print("="*80)

print(f"\n모호한 Tool 성공률: {sum(r['success'] for r in ambiguous_results)}/{len(ambiguous_results)}")
print(f"명확한 Tool 성공률: {sum(r['success'] for r in clear_results)}/{len(clear_results)}")

# 8. 상세 분석
for i, (amb, clear) in enumerate(zip(ambiguous_results, clear_results)):
    print(f"\n질문 {i+1}: {test_questions[i]}")
    print(f"  모호한 Tool: {'성공' if amb['success'] else '실패'}")
    print(f"  명확한 Tool: {'성공' if clear['success'] else '실패'}")
```

**예상 결과**

```
모호한 Tool 테스트:
질문: 고객 C12345의 이메일 주소를 알려줘

Thought: 고객 정보를 가져와야 하는데... get_data? fetch_info? retrieve_records?
Action: get_data
(잘못된 Tool 선택 가능성 높음)

---

명확한 Tool 테스트:
질문: 고객 C12345의 이메일 주소를 알려줘

Thought: 고객 프로필 정보가 필요하다. get_customer_profile을 사용하자.
Action: get_customer_profile
Action Input: C12345
(정확한 Tool 선택)

---

결과:
모호한 Tool 성공률: 1/3 (33%)
명확한 Tool 성공률: 3/3 (100%)
```

---

### 실습 3-2: Gateway Pattern 구현

**목표**: 10개의 CRUD Tool을 1개의 Gateway Tool로 통합합니다.

**단계별 구현**

```python
from typing import Literal, Dict, Any
from pydantic import BaseModel, Field

# 1. 개별 Tool 함수들 (실제 구현)
def _create_user(name: str, email: str) -> Dict:
    return {"id": "U001", "name": name, "email": email, "status": "created"}

def _get_user(user_id: str) -> Dict:
    return {"id": user_id, "name": "홍길동", "email": "hong@example.com"}

def _update_user(user_id: str, **updates) -> Dict:
    return {"id": user_id, "updated_fields": list(updates.keys())}

def _delete_user(user_id: str) -> Dict:
    return {"id": user_id, "status": "deleted"}

def _list_users(limit: int = 10) -> Dict:
    return {"users": [{"id": f"U{i:03d}"} for i in range(1, limit+1)]}

# 2. Gateway Tool 정의
class UserManagementArgs(BaseModel):
    """사용자 관리 Gateway Tool 인자"""
    
    action: Literal["create", "get", "update", "delete", "list"] = Field(
        description="수행할 작업"
    )
    
    params: Dict[str, Any] = Field(
        description="action에 따라 필요한 파라미터",
        default={}
    )

def manage_users(action: str, params: Dict[str, Any]) -> Dict:
    """
    사용자 관리 Gateway Tool
    
    모든 사용자 관련 작업을 통합한 Tool입니다.
    
    Actions:
    - "create": 새 사용자 생성
      params: {"name": str, "email": str}
      예시: manage_users("create", {"name": "홍길동", "email": "hong@example.com"})
    
    - "get": 사용자 정보 조회
      params: {"user_id": str}
      예시: manage_users("get", {"user_id": "U001"})
    
    - "update": 사용자 정보 업데이트
      params: {"user_id": str, **update_fields}
      예시: manage_users("update", {"user_id": "U001", "email": "new@example.com"})
    
    - "delete": 사용자 삭제
      params: {"user_id": str}
      예시: manage_users("delete", {"user_id": "U001"})
    
    - "list": 사용자 목록 조회
      params: {"limit": int} (선택, 기본값 10)
      예시: manage_users("list", {"limit": 5})
    """
    
    if action == "create":
        return _create_user(**params)
    elif action == "get":
        return _get_user(**params)
    elif action == "update":
        return _update_user(**params)
    elif action == "delete":
        return _delete_user(**params)
    elif action == "list":
        return _list_users(**params)
    else:
        raise ValueError(f"Unknown action: {action}")

# 3. LangChain Tool로 래핑
from langchain.tools import StructuredTool

gateway_tool = StructuredTool.from_function(
    func=manage_users,
    name="manage_users",
    description=manage_users.__doc__,
    args_schema=UserManagementArgs
)

# 4. Agent 생성 및 테스트
from langchain.agents import initialize_agent, AgentType
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

agent = initialize_agent(
    tools=[gateway_tool],
    llm=llm,
    agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# 5. 테스트 질문들
test_queries = [
    "홍길동이라는 사용자를 생성해줘. 이메일은 hong@example.com이야.",
    "사용자 U001의 정보를 조회해줘.",
    "사용자 U001의 이메일을 new@example.com으로 변경해줘.",
    "사용자 목록을 5개만 보여줘.",
]

for query in test_queries:
    print(f"\n{'='*80}")
    print(f"질문: {query}")
    print(f"{'='*80}\n")
    
    response = agent.run(query)
    print(f"\n답변: {response}\n")
```

**예상 결과**

```
질문: 홍길동이라는 사용자를 생성해줘. 이메일은 hong@example.com이야.

Thought: 사용자를 생성해야 한다. manage_users Tool을 action="create"로 사용하자.
Action: manage_users
Action Input: {
    "action": "create",
    "params": {
        "name": "홍길동",
        "email": "hong@example.com"
    }
}
Observation: {"id": "U001", "name": "홍길동", "email": "hong@example.com", "status": "created"}

답변: 사용자 홍길동(hong@example.com)을 생성했습니다. 사용자 ID는 U001입니다.
```

---

### 실습 3-3: SKILL.md 작성

**목표**: Jira CLI 사용법을 SKILL.md로 문서화하고, Agent가 읽어서 명령어를 생성하도록 합니다.

**SKILL.md 작성**

```markdown
# Jira CLI Skill

## Overview
Jira CLI를 사용하여 Jira 이슈를 생성, 조회, 업데이트하는 방법을 설명합니다.

## Installation
npm install -g jira-cli

## Authentication
Jira CLI를 사용하기 전에 인증이 필요합니다:

export JIRA_HOST="https://your-company.atlassian.net"
export JIRA_TOKEN="your-api-token"

## Commands

### 1. Create Issue
새로운 Jira 이슈를 생성합니다.

Syntax:
jira create issue --project PROJECT --type TYPE --title "TITLE" --description "DESCRIPTION"

Parameters:
- --project: 프로젝트 키 (예: MYPROJ, TEAM)
- --type: 이슈 타입 (Bug, Feature, Task, Story)
- --title: 이슈 제목
- --description: 이슈 상세 설명

Example:
jira create issue --project MYPROJ --type Bug --title "Login button not working" --description "Users cannot click the login button on mobile devices"

### 2. Get Issue
특정 이슈의 정보를 조회합니다.

Syntax:
jira get issue ISSUE-KEY

Example:
jira get issue MYPROJ-42

### 3. Update Issue
기존 이슈를 업데이트합니다.

Syntax:
jira update issue ISSUE-KEY [OPTIONS]

Options:
- --title "NEW_TITLE": 제목 변경
- --description "NEW_DESC": 설명 변경
- --status STATUS: 상태 변경 (TODO, In Progress, Done)
- --assignee USER: 담당자 지정

Example:
jira update issue MYPROJ-42 --status "In Progress" --assignee "john@example.com"

### 4. List Issues
프로젝트의 이슈 목록을 조회합니다.

Syntax:
jira list issues --project PROJECT [OPTIONS]

Options:
- --status STATUS: 특정 상태의 이슈만 조회
- --assignee USER: 특정 담당자의 이슈만 조회
- --limit N: 최대 N개만 조회 (기본값: 10)

Example:
jira list issues --project MYPROJ --status "In Progress" --limit 5

### 5. Add Comment
이슈에 댓글을 추가합니다.

Syntax:
jira add comment ISSUE-KEY --message "COMMENT"

Example:
jira add comment MYPROJ-42 --message "Fixed the bug in the latest commit"

## Error Handling
명령어 실행 중 오류가 발생하면:
1. 인증 정보 확인 (JIRA_TOKEN)
2. 프로젝트 키 확인
3. 권한 확인

## Tips
- 이슈 키는 항상 "PROJECT-NUMBER" 형식 (예: MYPROJ-42)
- 상태 값은 프로젝트 워크플로우에 따라 다를 수 있음
- 자세한 도움말: jira help
```

**SKILL.md를 사용하는 Agent 구현**

```python
from openai import OpenAI
client = OpenAI()

# 1. SKILL.md 읽기
with open("jira_skill.md", "r", encoding="utf-8") as f:
    jira_skill_doc = f.read()

# 2. Agent 구현
def jira_agent(user_request: str) -> str:
    """
    사용자 요청을 받아 Jira CLI 명령어를 생성하는 Agent
    """
    
    prompt = f"""
당신은 Jira CLI를 사용하는 Agent입니다.

다음은 Jira CLI 사용 설명서입니다:

{jira_skill_doc}

사용자 요청:
{user_request}

위 요청을 수행하기 위한 Jira CLI 명령어를 생성하세요.
명령어만 출력하세요 (설명 없이).
"""
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    
    command = response.choices[0].message.content.strip()
    
    # 코드 블록 제거
    if "```" in command:
        command = command.split("```")[1].strip()
        if command.startswith("bash"):
            command = command[4:].strip()
    
    return command

# 3. 테스트
test_requests = [
    "MYPROJ 프로젝트에 'Fix login bug'라는 제목의 버그 이슈를 생성해줘",
    "MYPROJ-42 이슈의 정보를 조회해줘",
    "MYPROJ-42 이슈의 상태를 'Done'으로 변경해줘",
    "MYPROJ 프로젝트에서 'In Progress' 상태인 이슈 5개를 보여줘",
]

for request in test_requests:
    print(f"\n{'='*80}")
    print(f"요청: {request}")
    print(f"{'='*80}")
    
    command = jira_agent(request)
    print(f"\n생성된 명령어:")
    print(command)
    
    # 실제 환경에서는 여기서 명령어를 실행
    # result = subprocess.run(command, shell=True, capture_output=True, text=True)
    # print(f"\n실행 결과:\n{result.stdout}")
```

**예상 결과**

```
요청: MYPROJ 프로젝트에 'Fix login bug'라는 제목의 버그 이슈를 생성해줘

생성된 명령어:
jira create issue --project MYPROJ --type Bug --title "Fix login bug" --description "Login bug needs to be fixed"

---

요청: MYPROJ-42 이슈의 상태를 'Done'으로 변경해줘

생성된 명령어:
jira update issue MYPROJ-42 --status "Done"
```

---

### 실습 3-4: Code Executor Pattern

**목표**: Raw data만 제공하고 Agent가 Python 코드를 작성하여 분석하도록 합니다.

**단계별 구현**

```python
from openai import OpenAI
import subprocess
import tempfile
import json

client = OpenAI()

# 1. Raw Data 제공 Tool
def download_aws_billing_data() -> str:
    """
    AWS 청구 데이터를 CSV 형식으로 다운로드합니다.
    
    Returns:
        CSV 형식의 청구 데이터 (문자열)
    """
    # 실제로는 AWS API 호출
    # 여기서는 샘플 데이터 반환
    return """service,cost_usd,date
EC2,150.50,2024-11
S3,25.30,2024-11
RDS,80.20,2024-11
Lambda,10.50,2024-11
CloudFront,35.80,2024-11"""

# 2. Code Executor Tool
def execute_python_code(code: str, data: str) -> str:
    """
    Python 코드를 안전하게 실행합니다.
    
    Args:
        code: 실행할 Python 코드
        data: 코드에서 사용할 데이터 (CSV 문자열)
    
    Returns:
        실행 결과 (문자열)
    """
    # 임시 파일에 데이터 저장
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write(data)
        data_file = f.name
    
    # 코드에 데이터 파일 경로 주입
    full_code = f"""
import pandas as pd

# 데이터 로드
df = pd.read_csv("{data_file}")

# 사용자 코드 실행
{code}
"""
    
    # 임시 파일에 코드 저장
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write(full_code)
        code_file = f.name
    
    # 코드 실행
    try:
        result = subprocess.run(
            ["python", code_file],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            return result.stdout
        else:
            return f"오류: {result.stderr}"
    except Exception as e:
        return f"실행 오류: {str(e)}"

# 3. Agent 구현
def analyze_aws_costs(user_question: str) -> str:
    """
    사용자 질문에 답하기 위한 Python 코드를 생성하고 실행
    """
    
    # 1단계: Raw Data 다운로드
    raw_data = download_aws_billing_data()
    print("AWS 청구 데이터 다운로드 완료\n")
    print(raw_data[:200] + "...\n")
    
    # 2단계: LLM에게 분석 코드 생성 요청
    prompt = f"""
다음은 AWS 청구 데이터입니다 (CSV 형식):

{raw_data}

이 데이터는 pandas DataFrame (변수명: df)으로 로드되어 있습니다.

질문: {user_question}

이 질문에 답하는 Python 코드를 작성하세요.
- pandas를 사용하세요
- 반드시 print()로 결과를 출력하세요
- 코드만 출력하세요 (import 문 제외, df는 이미 로드됨)

코드:
"""
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    
    code = response.choices[0].message.content.strip()
    
    # 코드 블록 제거
    if "```" in code:
        code = code.split("```python")[1].split("```")[0].strip()
    
    print(f"생성된 코드:\n{code}\n")
    
    # 3단계: 코드 실행
    result = execute_python_code(code, raw_data)
    
    return result

# 4. 테스트
questions = [
    "AWS 비용 총합은 얼마인가요?",
    "가장 비용이 많이 나간 서비스는 무엇인가요?",
    "각 서비스별 비용을 내림차순으로 정렬해서 보여주세요",
    "EC2와 RDS 비용의 합은 얼마인가요?",
]

for question in questions:
    print(f"\n{'='*80}")
    print(f"질문: {question}")
    print(f"{'='*80}\n")
    
    result = analyze_aws_costs(question)
    
    print(f"결과:\n{result}\n")
```

**예상 결과**

```
질문: AWS 비용 총합은 얼마인가요?

AWS 청구 데이터 다운로드 완료
service,cost_usd,date
EC2,150.50,2024-11
S3,25.30,2024-11
...

생성된 코드:
total_cost = df['cost_usd'].sum()
print(f"총 비용: ${total_cost:.2f}")

결과:
총 비용: $302.30

---

질문: 가장 비용이 많이 나간 서비스는 무엇인가요?

생성된 코드:
max_cost_service = df.loc[df['cost_usd'].idxmax()]
print(f"가장 비용이 많이 나간 서비스: {max_cost_service['service']} (${max_cost_service['cost_usd']:.2f})")

결과:
가장 비용이 많이 나간 서비스: EC2 ($150.50)
```

---

### 실습 3-5: Multi-Turn Tool Selection

**목표**: Tool이 많을 때 Multi-Turn으로 카테고리를 먼저 선택하고, 그 다음에 구체적인 Tool을 선택하도록 합니다.

**단계별 구현**

```python
from openai import OpenAI
from typing import Literal

client = OpenAI()

# 1. Tool 카테고리 정의
TOOL_CATEGORIES = {
    "user_management": {
        "description": "사용자 계정 생성, 조회, 수정, 삭제",
        "tools": ["create_user", "get_user", "update_user", "delete_user"]
    },
    "order_management": {
        "description": "주문 조회, 생성, 취소, 상태 업데이트",
        "tools": ["create_order", "get_order", "cancel_order", "update_order_status"]
    },
    "product_management": {
        "description": "제품 정보 조회, 재고 관리, 가격 업데이트",
        "tools": ["get_product", "update_stock", "update_price", "list_products"]
    },
    "analytics": {
        "description": "매출 분석, 사용자 통계, 리포트 생성",
        "tools": ["get_sales_report", "get_user_stats", "generate_report"]
    }
}

# 2. Multi-Turn Agent 구현
class MultiTurnAgent:
    def __init__(self):
        self.conversation_history = []
        self.selected_category = None
    
    def select_category(self, user_request: str) -> str:
        """1단계: 카테고리 선택"""
        
        categories_text = "\n".join([
            f"- {cat}: {info['description']}"
            for cat, info in TOOL_CATEGORIES.items()
        ])
        
        prompt = f"""
사용자 요청을 분석하여 적절한 카테고리를 선택하세요.

사용 가능한 카테고리:
{categories_text}

사용자 요청: {user_request}

가장 적합한 카테고리 하나를 선택하세요 (카테고리 이름만 출력):
"""
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        
        category = response.choices[0].message.content.strip()
        self.selected_category = category
        
        return category
    
    def select_tool(self, user_request: str) -> str:
        """2단계: 선택된 카테고리 내에서 Tool 선택"""
        
        if not self.selected_category:
            raise ValueError("카테고리가 먼저 선택되어야 합니다")
        
        tools = TOOL_CATEGORIES[self.selected_category]["tools"]
        tools_text = "\n".join(f"- {tool}" for tool in tools)
        
        prompt = f"""
카테고리 '{self.selected_category}'에서 사용 가능한 Tool:
{tools_text}

사용자 요청: {user_request}

가장 적합한 Tool 하나를 선택하세요 (Tool 이름만 출력):
"""
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        
        tool = response.choices[0].message.content.strip()
        
        return tool
    
    def process_request(self, user_request: str):
        """전체 프로세스"""
        
        print(f"사용자 요청: {user_request}\n")
        
        # Turn 1: 카테고리 선택
        print("=== Turn 1: 카테고리 선택 ===")
        category = self.select_category(user_request)
        print(f"선택된 카테고리: {category}\n")
        
        # Turn 2: Tool 선택
        print("=== Turn 2: Tool 선택 ===")
        tool = self.select_tool(user_request)
        print(f"선택된 Tool: {tool}\n")
        
        return category, tool

# 3. 테스트
agent = MultiTurnAgent()

test_requests = [
    "사용자 'john@example.com'의 정보를 조회해줘",
    "주문 ORD-12345를 취소해줘",
    "제품 P001의 재고를 100개로 업데이트해줘",
    "이번 달 매출 리포트를 생성해줘",
]

for request in test_requests:
    print(f"\n{'='*80}")
    category, tool = agent.process_request(request)
    print(f"최종 결과: {category} → {tool}")
    print(f"{'='*80}\n")
    
    # 다음 요청을 위해 상태 초기화
    agent.selected_category = None
```

**예상 결과**

```
사용자 요청: 사용자 'john@example.com'의 정보를 조회해줘

=== Turn 1: 카테고리 선택 ===
사용 가능한 카테고리:
- user_management: 사용자 계정 생성, 조회, 수정, 삭제
- order_management: 주문 조회, 생성, 취소, 상태 업데이트
- product_management: 제품 정보 조회, 재고 관리, 가격 업데이트
- analytics: 매출 분석, 사용자 통계, 리포트 생성

선택된 카테고리: user_management

=== Turn 2: Tool 선택 ===
카테고리 'user_management'에서 사용 가능한 Tool:
- create_user
- get_user
- update_user
- delete_user

선택된 Tool: get_user

최종 결과: user_management → get_user
```

**분석**

Multi-Turn의 장점:
1. Turn 1에서 4개 카테고리 중 선택 (25% → 100% 확률)
2. Turn 2에서 4개 Tool 중 선택 (25% → 100% 확률)
3. 전체 16개 Tool 중 직접 선택: 6.25%
4. Multi-Turn: 거의 100%

---

## 참고 자료

### 필수 자료

1. **ReAct 논문**
   - "ReAct: Synergizing Reasoning and Acting in Language Models"
   - Yao et al., 2022
   - https://arxiv.org/abs/2210.03629

2. **Claude Skills 문서**
   - Anthropic 공식 블로그
   - https://www.anthropic.com/news/claude-skills

3. **MCP Specification**
   - Model Context Protocol 공식 문서
   - https://modelcontextprotocol.io/

### 권장 자료

4. **OpenAI Function Calling 가이드**
   - https://platform.openai.com/docs/guides/function-calling

5. **Anthropic Tool Use 가이드**
   - https://docs.anthropic.com/claude/docs/tool-use

6. **Miller's Law**
   - "The Magical Number Seven, Plus or Minus Two"
   - George A. Miller, 1956

7. **LangChain Tools 문서**
   - https://python.langchain.com/docs/modules/agents/tools/

### 심화 자료

8. **Devin 아키텍처 분석**
   - Cognition AI의 Coding Agent

9. **Cursor Composer**
   - Multi-file editing agent

10. **Agent Scripting 패턴**
    - CLI 기반 Agent 설계 패턴

---

## 학습 체크리스트

### 이론 이해

- [ ] ReAct 패러다임의 Thought-Action-Observation 사이클을 설명할 수 있다
- [ ] Tool Context가 왜 중요해졌는지 이해한다 (Coding Agent 발달)
- [ ] MCP 폭발 문제를 설명할 수 있다
- [ ] Tool 개수와 선택 확률의 관계를 이해한다
- [ ] Miller's Law (7±2 법칙)를 Tool 설계에 적용할 수 있다
- [ ] Claude Skills와 MCP의 차이를 명확히 구분할 수 있다
- [ ] 에이전트 자율성 3단계를 이해한다
- [ ] Tool Description 최적화 원칙을 안다
- [ ] Gateway Pattern의 장단점을 이해한다

### 실습 완료

- [ ] 실습 3-1: Tool Selection 실험 완료
- [ ] 실습 3-2: Gateway Pattern 구현 완료
- [ ] 실습 3-3: SKILL.md 작성 완료
- [ ] 실습 3-4: Code Executor Pattern 구현 완료
- [ ] 실습 3-5: Multi-Turn Tool Selection 구현 완료

### 심화 학습

- [ ] 실제 프로젝트에 Skills 패턴 적용
- [ ] 복잡한 Gateway Tool 설계
- [ ] Hierarchical Tool Organization 구현
- [ ] Tool 선택 정확도 메트릭 측정

---

**다음 문서**: [04_multi_agent_context_engineering.md](./04_multi_agent_context_engineering.md)

**이전 문서**: [02_tabular_context_engineering.md](./02_tabular_context_engineering.md)

