# Module 3: 도구 사용 컨텍스트 엔지니어링 - 이론

## 학습 목표

1. **ReAct 루프**: 추론(Reasoning) + 행동(Acting) 사이클 이해하기
2. **MCP vs. Skills**: 2024년 에이전트 도구 아키텍처의 패러다임 전환
3. **도구 설명 베스트 프랙티스**: 도구를 발견 가능하고 사용 가능하게 만들기
4. **어떤 추상화를 언제 사용할지**: MCP, Skills, 또는 둘 다

---

## 1. ReAct: 추론 + 행동

**원본 논문**: Yao et al., 2022 - "ReAct: Synergizing Reasoning and Acting"

### 루프

```
1. 생각: "ACME의 Q4 매출을 찾아야 해"
2. 행동: search_database(query="ACME Q4 revenue")
3. 관찰: "Q4 매출: $387.5M"
4. 생각: "찾았어. 이제 답할 수 있어."
5. 최종 답변: "ACME의 2023년 Q4 매출은 3억 8,750만 달러였습니다."
```

**핵심 인사이트**: 도구 컨텍스트 = "행동" 단계를 안내하는 지침

---

## 2. 도구 컨텍스트 문제 (2023-2024)

### MCP의 폭발적 성장

**문제**: MCP(Model Context Protocol)로 도구를 만들기가 너무 쉬워졌습니다. *너무* 쉬워졌어요.

```python
# MCP 이전 (수동 LangChain 도구)
@tool
def get_user(user_id: int) -> dict:
    """ID로 사용자 가져오기"""
    return db.query(f"SELECT * FROM users WHERE id={user_id}")

# MCP 이후 (REST API에서 자동 생성)
#  결과: 단일 Slack API에 50개 이상의 도구
# - send_message
# - delete_message
# - update_message
# - archive_channel
# - unarchive_channel
# - ... (45개 더)
```

**결과**: 도구 선택 정확도 급락

**수학**:
- 5개 도구 → 약 90% 선택 정확도
- 50개 도구 → 약 40% 선택 정확도 (LLM 혼란)

**해결책**: 도구 추상화 재고

---

## 3. MCP vs. Skills: 패러다임 전환

### 3단계 자율성 모델

task.md (61-66행)에서:

| 레벨 | 추상화 | 예시 | 에이전트 제어 |
|-------|-------------|---------|---------------|
| **1** | 단일 프롬프트 | "이 문서 요약해줘" | 최저 (1회 실행) |
| **2** | 도구 호출 (MCP) | `send_slack_message(channel, text)` | 중간 (메뉴에서 선택) |
| **3** | 스크립팅 (Skills) | `slack` CLI 접근, 명령어 조합 | **최고 (코드 작성)** |

**핵심 인사이트**: Skills = 경직된 API 래퍼 대신 "에이전트에게 원시 환경(CLI, 스크립트) 접근 권한 부여"

---

### MCP: 데이터 게이트웨이 (최대 1-3개 도구)

**task.md 74-86행에서:**

**나쁜 MCP**:
```python
# REST API를 미러링하는 50개 도구
@mcp.tool() def send_message(...): ...
@mcp.tool() def delete_message(...): ...
@mcp.tool() def update_message(...): ...
# ... 47개 더
```

**좋은 MCP**:
```python
# 1-3개의 고수준 게이트웨이
@mcp.tool()
def execute_code_in_environment(code: str) -> dict:
    """Slack SDK가 사용 가능한 샌드박스 환경에서 Python 코드 실행."""
    # 에이전트가 작성: slack_client.send_message(channel='#general', text='Hello')
    return sandbox.run(code)

@mcp.tool()
def download_raw_data(filters: dict) -> str:
    """Slack에서 데이터 다운로드 (메시지, 사용자, 채널)."""
    # CSV/JSON 경로 반환
    return slack_api.export(filters)
```

**MCP의 새로운 역할**:
- **인증** 처리 (API 키, OAuth)
- **보안 경계** 관리 (에이전트가 접근할 수 있는/없는 것)
- **고수준 게이트웨이** 제공 (execute_code, download_data)
- 모든 REST 엔드포인트를 미러링하지 않음

---

### Skills: 스크립팅 레이어

**task.md 59-71행에서:**

**Skill이란?**
- CLI, 스크립트, API를 문서화하는 마크다운 파일(`.md`)
- 에이전트가 **skill을 읽고** 환경 사용법을 학습
- 에이전트가 **코드/명령어를 동적으로 작성**

**예시: Slack Skill**

`skills/slack/SKILL.md`:
```markdown
---
name: slack-operations
description: CLI와 SDK를 사용한 Slack 상호작용
allowed-clis:
  - slack
prerequisites:
  - SLACK_TOKEN 환경 변수 설정
---

# Slack Operations Skill

`execute_code_in_environment` MCP 도구를 사용하여 Slack SDK 코드 실행.

## 메시지 전송
```python
from slack_sdk import WebClient
client = WebClient(token=os.environ['SLACK_TOKEN'])
client.chat_postMessage(channel='#general', text='Hello!')
```

## 채널 목록
```bash
slack conversations list
```

## 메시지 검색
```python
result = client.search_messages(query='project update')
print(result['messages'])
```
```

**에이전트 워크플로우**:
1. 사용자: "#general에 'Hello' 보내줘"
2. 에이전트가 `slack/SKILL.md` 읽음
3. 에이전트가 `execute_code_in_environment(code="client.chat_postMessage(...)")` 호출
4. MCP가 샌드박스에서 코드 실행

**왜 강력한가**:
- 에이전트가 **모든 Slack 작업 조합 가능** (사전 정의된 도구에 제한되지 않음)
- Skills는 **코드 변경 없이 진화** (단지 .md 업데이트)
- 1개의 MCP 도구(`execute_code`)가 50개 이상의 도구 정의를 대체

---

### MCP vs. Skills 사용 시기

| 사용 사례 | MCP 사용 | Skills 사용 |
|----------|---------|------------|
| **상태유지 시스템** (Playwright, 브라우저 자동화) | (영구 세션이 있는 MCP) |  |
| **인증 경계** (OAuth, API 키) | (MCP가 인증 처리) | (MCP가 게이트웨이 제공, Skill이 사용법 문서화) |
| **상태없는 CLI** (aws, jira, kubectl) | (1-2개 게이트웨이 도구) | (SKILL.md에 문서화) |
| **복잡한 워크플로우** (다단계 API 호출) | (도구가 너무 많음) | (에이전트가 단계 조합) |

**task.md의 실제 예시**:

> "Playwright (복잡하고 상태유지) 외에는 MCP 사용을 중단하고, Jira나 AWS 같은 상태없는 도구는 모두 간단한 CLI로 마이그레이션했습니다."

**번역**: Playwright(상태유지)만 MCP 사용. Jira/AWS(상태없음)는 CLI 접근이 가능한 Skills 사용.

---

## 4. 도구 설명 베스트 프랙티스

### Anthropic의 가이드라인 (2024)

**출처**: [Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

### 규칙 1: 사람을 위해 작성 (개발자 온보딩 수준)

**나쁨**:
```python
@tool
def query_db(sql: str) -> list:
    """데이터베이스 쿼리."""
    pass
```

**좋음**:
```python
@tool
def query_db(sql: str) -> list:
    """프로덕션 데이터베이스에서 SQL SELECT 쿼리 실행.

    사용 시기: 사용자가 데이터베이스 테이블에 저장된 데이터를 요청할 때.
    사용하지 말 것: 파일 시스템 데이터, API 데이터, 계산.

    예시:
    - query_db("SELECT revenue FROM quarterly_reports WHERE quarter='Q2'")
    - query_db("SELECT * FROM users WHERE country='USA' LIMIT 10")

    제약사항:
    - SELECT만 가능 (UPDATE/DELETE 불가)
    - 최대 1000행 반환
    - 30초 타임아웃

    반환값: 행당 하나의 딕셔너리 리스트.
    """
    pass
```

**이유**: **인간 개발자**가 도구 사용 시기를 결정할 수 없다면, LLM도 할 수 없습니다.

---

### 규칙 2: 중복되는 도구 구분하기

**나쁨**:
```python
@tool
def search_documents(...): """문서 검색."""

@tool
def find_files(...): """파일 찾기."""
```
→ 에이전트 혼란: "문서가 파일인가? 각각 언제 사용하지?"

**좋음**:
```python
@tool
def search_document_contents(query: str) -> list:
    """문서 텍스트 내부 검색 (의미론적 검색).
    사용 시기: 'AI에 관한 문서 찾기', '매출 데이터 검색'
    사용하지 말 것: 파일명으로 찾기 (대신 find_files_by_name 사용)
    """

@tool
def find_files_by_name(pattern: str) -> list:
    """파일명 패턴으로 파일 찾기 (glob 매칭).
    사용 시기: '모든 .pdf 파일 찾기', 'quarterly_report_2023.xlsx 찾기'
    사용하지 말 것: 문서 내용 검색 (대신 search_document_contents 사용)
    """
```

---

### 규칙 3: 사전조건 명시

**나쁨**:
```python
@tool
def send_email(to: str, subject: str, body: str):
    """이메일 전송."""
```

**좋음**:
```python
@tool
def send_email(to: str, subject: str, body: str):
    """SMTP를 통해 이메일 전송.

    사전조건:
    1. 수신자가 존재하는지 확인하기 위해 먼저 list_contacts() 호출 필수
    2. 외부 도메인으로 전송 금지 (@company.com만 가능)

    사용 시기: 사용자가 명시적으로 이메일 전송 요청 시
    사용하지 말 것: 알림 (대신 send_notification 사용)
    """
```

---

### 규칙 4: 도구 개수 제한 (5-7개 최적)

**연구**: LLM은 **5-7개 도구**가 컨텍스트에 있을 때 최고 성능

**20개 이상 도구가 있다면**, 다음 중 하나 사용:

1. **게이트웨이 패턴** (MCP + Skills)
   ```python
   @mcp.tool()
   def execute_cli_command(command: str) -> str:
       """CLI 명령 실행. 예시는 skills/aws.md 참조."""
   ```

2. **동적 도구 로딩** (작업에 따라 도구 로드)
   ```python
   if task_type == "data_analysis":
       tools = [pandas_tool, matplotlib_tool, sql_tool]
   elif task_type == "email":
       tools = [send_email, list_contacts, search_inbox]
   ```

3. **계층적 에이전트** (전문 서브 에이전트)
   ```python
   orchestrator → data_agent (5개 데이터 도구 보유)
                → email_agent (5개 이메일 도구 보유)
   ```

---

## 5. 프로덕션 아키텍처

### 권장 패턴 (2024-2025)

```python
# MCP 레이어: 1-3개의 고수준 게이트웨이
@mcp.tool()
def execute_code(code: str, language: str = "python") -> dict:
    """샌드박스 환경에서 코드 실행.

    환경에서 사용 가능:
    - Python: pandas, requests, slack_sdk, boto3 (AWS)
    - Bash: aws, jira, kubectl CLI

    사용 예시는 skills/ 디렉토리 참조.
    """
    return sandbox.run(code, language)

@mcp.tool()
def download_data(source: str, filters: dict) -> str:
    """외부 소스에서 데이터 다운로드.

    소스: 'slack', 'jira', 's3', 'database'
    반환값: 다운로드된 파일 경로 (CSV/JSON)
    """
    return data_gateway.download(source, filters)

# Skills 레이어: 문서화
# skills/aws/SKILL.md - AWS CLI 사용 예시
# skills/slack/SKILL.md - Slack SDK 사용 예시
# skills/jira/SKILL.md - Jira CLI 사용 예시
```

**에이전트 워크플로우**:
1. skill 읽기: `skills/aws/SKILL.md`
2. 코드 작성: `boto3.client('s3').list_buckets()`
3. 실행: `execute_code(code=...)`

**이점**:
- 50개 이상 대신 2개의 MCP 도구
- 에이전트가 모든 작업 조합 가능
- 코드 배포 없이 Skills 진화
- 토큰 효율적 (skills는 필요시 읽음)

---

## 6. 외부 리소스

### 연구 & 블로그

1. **[Anthropic: Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)**
   - 도구 설명 베스트 프랙티스
   - 실제 예시

2. **[PromptHub: Prompt Engineering for AI Agents](https://www.prompthub.us/blog/prompt-engineering-for-ai-agents)**
   - 도구 선택 패턴

3. **[Claude Skills Documentation](https://docs.anthropic.com/en/docs/agents)**
   - 공식 Skills 아키텍처

---

## 다음: 실습

→ **02_mcp_refactoring_practice.ipynb**: 10개의 나쁜 도구를 3개의 좋은 MCP 도구로 리팩토링

→ **03_skills_practice.ipynb**: AWS SKILL.md + Skills 게이트웨이 생성

**참고 자료**:
- Day-04/03_02_make_mcp_server.py (FastMCP 예시)
- Day-04/05_01_be_good_mcp_server_architecture.md (4가지 MCP 설계 원칙)
- Day-03/skills/ (SKILL.md 템플릿)
