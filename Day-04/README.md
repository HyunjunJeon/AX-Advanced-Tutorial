# Day-04: GraphRAG, Tool Calling, MCP & Agent-to-Agent

**Samsung SDS 2025 LangGraph Advanced Tutorial - Day 04**

이 디렉토리는 **GraphRAG (Knowledge Graph)**,  **Tool Calling 최적화**, **MCP (Model Context Protocol)**, **A2A (Agent-to-Agent 프로토콜)**을 다루는 고급 에이전트 통합 학습 자료입니다.

## 목차

- [프로젝트 개요](#프로젝트-개요)
- [학습 목표](#학습-목표)
- [디렉토리 구조](#디렉토리-구조)
- [노트북 & 스크립트 실행 순서](#노트북--스크립트-실행-순서)
- [핵심 개념](#핵심-개념)
- [실습 프로젝트 가이드](#실습-프로젝트-가이드)
- [환경 설정](#환경-설정)
- [주요 아키텍처 패턴](#주요-아키텍처-패턴)
- [Troubleshooting](#troubleshooting)

---

## 프로젝트 개요

Day-04는 **4개의 핵심 주제**를 다루며, 각 주제는 독립적으로 학습 가능합니다:

### 1. GraphRAG (Neo4j Knowledge Graph)
- **노트북**: `01_01_graphrag_basic.ipynb`, `01_02_graphrag_law_usage.ipynb`
- **핵심**: 문서를 Knowledge Graph로 변환 → 관계 기반 검색

### 2. Tool Calling 최적화
- **파일**: `02_01_fc_vs_so.md`, `02_02_slm_tool_calling_demo.py`
- **핵심**: Function Calling vs Structured Output, SLM의 Tool Calling 한계

### 3. MCP (Model Context Protocol)
- **파일**: `03_02_make_mcp_server.py`, `04_context_optimization_with_mcp.py`, `05_01_be_good_mcp_server_architecture.md`, `06_langchain_mcp_adapters_client.py`
- **핵심**: Tool, Resource, Prompt 3대 개념 + LangChain 통합

### 4. A2A (Agent-to-Agent) & 대규모 프로젝트
- **디렉토리**: `a2a/`, `SerenaMCP/`
- **핵심**: LangGraph + MCP 통합, LSP 기반 코드 에이전트

**난이도**: 고급 ~ 전문가
**예상 학습 시간**: 10-14시간
**전제 조건**:
- Day-01~Day-03 완료
- Neo4j 기초 지식 (선택)
- Docker 사용 경험

---

## 학습 목표

### Phase 1: GraphRAG (Neo4j 기반)
- ✅ Neo4j + LangChain 통합
- ✅ 문서 → Knowledge Graph 변환 (Entity, Relationship 추출)
- ✅ Cypher 쿼리로 관계 기반 검색
- ✅ Vector RAG vs GraphRAG 비교

### Phase 2: Tool Calling 최적화
- ✅ Function Calling과 Structured Output의 본질적 동일성 이해
- ✅ SLM (Small Language Model)의 Tool Calling 한계
- ✅ SO Fallback 패턴 구현 (신뢰성 향상)
- ✅ 실무 Tool Calling 의사결정 가이드

### Phase 3: MCP (Model Context Protocol)
- ✅ MCP 3대 개념: Tool, Resource, Prompt
- ✅ FastMCP로 MCP 서버 구현
- ✅ 좋은 MCP 서버 설계 원칙 4가지
- ✅ LangChain MCP Adapters로 기존 Agent와 통합

### Phase 4: A2A & SerenaMCP
- ✅ A2A 프로토콜 개념 및 LangGraph 통합
- ✅ SerenaMCP: LSP 기반 프로덕션 MCP 서버
- ✅ 25개 언어 지원 코드 에이전트 (Python, TypeScript, Go 등)

---

## 디렉토리 구조

```
Day-04/
├── 01_01_graphrag_basic.ipynb                  # GraphRAG 기초
├── 01_02_graphrag_law_usage.ipynb              # GraphRAG 실무 (법률 문서)
├── 02_01_fc_vs_so.md                           # FC vs SO 비교
├── 02_02_slm_tool_calling_demo.py              # SLM Tool Calling 한계 데모
├── 03_02_make_mcp_server.py                    # 기본 MCP 서버 구현
├── 04_context_optimization_with_mcp.py         # MCP 컨텍스트 최적화
├── 05_01_be_good_mcp_server_architecture.md    # 좋은 MCP 서버 설계 원칙
├── 05_02_mcp_sample.py                         # MCP 샘플 코드
├── 05_mcp_server_boiler_plate.py               # MCP 서버 보일러플레이트
├── 06_langchain_mcp_adapters_client.py         # LangChain MCP 통합
├── 1_download_neo4j_image.sh                   # Neo4j Docker 이미지 다운로드
├── 2_docker_image_load.sh                      # Docker 이미지 로드
├── 3_neo4j_docker_run.sh                       # Neo4j 실행 스크립트
├── openrouter_llm.py                           # LLM 헬퍼 모듈
├── law/markdown/                               # 근로기준법 Markdown (Upstage 파싱)
├── a2a/                                        # A2A 프로토콜 실습
│   ├── examples/                               # A2A 예제 (step1~step4)
│   ├── src/                                    # A2A 소스 코드
│   │   ├── lg_agents/                          # LangGraph Agents
│   │   ├── mcp_servers/                        # MCP 서버 (Arxiv, Serper, Tavily)
│   │   └── a2a_integration/                    # A2A + LangGraph 통합
│   └── docker/                                 # A2A Docker 설정
├── SerenaMCP/                                  # 프로덕션급 MCP 서버
│   ├── src/serena/                             # Serena 코어
│   │   ├── agent.py                            # Agent 구현
│   │   ├── mcp.py                              # MCP 서버
│   │   └── tools/                              # 코드 편집 도구
│   ├── src/solidlsp/                           # LSP 클라이언트 (25개 언어)
│   └── docs/                                   # 아키텍처 문서
├── 03_01_MCP_이론.pdf                          # MCP 개념 PDF
├── 07_A2A_이론.pdf                             # A2A 프로토콜 PDF
├── crewai_master_from_kt.pdf                   # CrewAI 참고 자료
├── the-state-of-ai-in-2025-agents-innovation-and-transformation.pdf
└── .env                                        # API 키 설정
```

---

## 노트북 & 스크립트 실행 순서

### 🚀 Quick Start (핵심만 빠르게 - 4시간)

Day-04는 **모듈식 구조**로, 관심 있는 주제만 선택 학습 가능:

```bash
# GraphRAG 기초 (Neo4j 필수)
01_01_graphrag_basic.ipynb                      # 90분

# MCP 서버 구현 (가장 실용적)
03_02_make_mcp_server.py                        # 60분
05_01_be_good_mcp_server_architecture.md        # 30분 (읽기)

# Tool Calling 최적화 (선택)
02_01_fc_vs_so.md                               # 20분 (읽기)
02_02_slm_tool_calling_demo.py                  # 40분
```

### 📚 Full Learning Path (체계적 학습 - 10-14시간)

#### Track 1: GraphRAG (Neo4j 기반) - 3시간

| 순서 | 파일 | 주요 학습 내용 | 소요 시간 |
|------|------|----------------|-----------|
| 1 | Neo4j 설치 (`3_neo4j_docker_run.sh`) | Neo4j Docker 컨테이너 실행 | 10분 |
| 2 | `01_01_graphrag_basic.ipynb` | Entity/Relationship 추출, Cypher 쿼리 | 90분 |
| 3 | `01_02_graphrag_law_usage.ipynb` | 법률 문서로 Knowledge Graph 구축 | 90분 |

**체크포인트**:
- [ ] Neo4j Browser (http://localhost:7474)에 접속 가능
- [ ] 문서를 Knowledge Graph로 변환 완료
- [ ] Cypher 쿼리로 "근로시간과 관련된 조항" 검색 성공

#### Track 2: Tool Calling 최적화 - 2시간

| 순서 | 파일 | 주요 학습 내용 | 소요 시간 |
|------|------|----------------|-----------|
| 1 | `02_01_fc_vs_so.md` | FC와 SO의 본질적 동일성, 실무 의사결정 | 20분 |
| 2 | `02_02_slm_tool_calling_demo.py` | SLM의 Tool Calling 실패 사례, SO Fallback 패턴 | 60분 |

**핵심 인사이트**:
```
LLM 입장에서는 모든 것이 Structured Output!
Function Calling은 사용자 편의를 위한 Message wrapper일 뿐.
```

**체크포인트**:
- [ ] FC와 SO의 차이점 3가지 설명 가능
- [ ] SLM이 Tool Calling에서 실패하는 이유 이해
- [ ] SO Fallback 패턴 구현 완료

#### Track 3: MCP (Model Context Protocol) - 4시간

| 순서 | 파일 | 주요 학습 내용 | 소요 시간 |
|------|------|----------------|-----------|
| 1 | `03_01_MCP_이론.pdf` | MCP 개념, Tool/Resource/Prompt | 30분 |
| 2 | `03_02_make_mcp_server.py` | FastMCP로 MCP 서버 구현 | 90분 |
| 3 | `05_01_be_good_mcp_server_architecture.md` | 좋은 MCP 서버 설계 원칙 4가지 | 30분 |
| 4 | `04_context_optimization_with_mcp.py` | 컨텍스트 최적화 (토큰 절감) | 60분 |
| 5 | `06_langchain_mcp_adapters_client.py` | LangChain MCP Adapters로 통합 | 30분 |

**MCP 핵심 개념**:
```python
# Tool: 상태 변경 가능, 사용자 승인 필요
@mcp.tool()
def send_email(to: str, subject: str): ...

# Resource: 읽기 전용, 컨텍스트 제공
@mcp.resource("file://{path}")
def read_file(path: str): ...

# Prompt: 재사용 가능한 템플릿
@mcp.prompt("code-review")
def code_review_prompt(language: str): ...
```

**체크포인트**:
- [ ] MCP 서버 구현 및 stdio transport로 통신 성공
- [ ] Tool, Resource, Prompt 각각 1개 이상 구현
- [ ] 좋은 MCP 서버 설계 원칙 4가지 암기

#### Track 4: A2A & SerenaMCP (선택, 심화) - 4-6시간

| 순서 | 파일/디렉토리 | 주요 학습 내용 | 소요 시간 |
|------|---------------|----------------|-----------|
| 1 | `07_A2A_이론.pdf` | A2A 프로토콜 개념, LangGraph 통합 | 40분 |
| 2 | `a2a/examples/step1_mcp_langgraph.py` | LangGraph + MCP 연동 | 60분 |
| 3 | `a2a/examples/step2_langgraph_a2a_client.py` | A2A 클라이언트 호출 | 60분 |
| 4 | `a2a/examples/step3_multiagent_systems.py` | 멀티 에이전트 시스템 비교 | 60분 |
| 5 | `SerenaMCP/README.md` | SerenaMCP 아키텍처 이해 | 40분 |
| 6 | `SerenaMCP/scripts/demo_run_tools.py` | LSP 기반 코드 편집 데모 | 60분 |

**A2A 핵심 패턴**:
```python
# LangGraph Agent를 A2A 서버로 노출
from a2a_integration import A2ALGAgentExecutor

agent = create_langgraph_agent(...)
a2a_executor = A2ALGAgentExecutor(agent)
a2a_executor.start_server()  # A2A 프로토콜로 노출

# 다른 Agent가 A2A 클라이언트로 호출
from a2a_integration import A2ALGUtils

response = await A2ALGUtils.call_a2a_agent(
    server_url="http://localhost:8000",
    task="Analyze this code"
)
```

**체크포인트**:
- [ ] LangGraph Agent를 A2A 서버로 노출
- [ ] A2A 클라이언트로 원격 Agent 호출 성공
- [ ] SerenaMCP를 Claude Code/Desktop과 연동

---

## 핵심 개념

### 1. GraphRAG: Vector RAG를 넘어

**Vector RAG의 한계**:
```
문제: "근로시간 제한과 관련된 모든 조항을 찾아라"
Vector RAG: 유사도만 기반 → 관계 파악 불가
GraphRAG: 관계 기반 탐색 → "근로시간" ←관련→ "휴게시간", "연장근로"
```

**Knowledge Graph 구조** (Neo4j):
```cypher
# Entity (노드)
(doc:Document {title: "근로기준법 제50조"})
(concept:Concept {name: "근로시간"})

# Relationship (엣지)
(doc)-[:MENTIONS]->(concept)
(concept)-[:RELATED_TO]->(:Concept {name: "휴게시간"})

# Cypher 쿼리
MATCH (c:Concept {name: "근로시간"})-[:RELATED_TO*1..2]-(related)
RETURN related
```

**GraphRAG의 장점**:
- ✅ 관계 기반 탐색 (A와 관련된 모든 B 찾기)
- ✅ 추론 가능 (A → B → C 체인)
- ✅ 지식 구조 시각화 (Neo4j Browser)

**GraphRAG의 단점**:
- ❌ Entity/Relationship 추출 비용 (LLM 호출)
- ❌ Neo4j 서버 관리 필요
- ❌ Vector RAG보다 복잡한 설정

**실무 가이드라인**:
```
Vector RAG를 쓸 때:
- 단순 유사도 검색 (FAQ, 문서 검색)
- 빠른 프로토타입
- 관계가 중요하지 않은 경우

GraphRAG를 쓸 때:
- 관계 탐색 중요 (법률, 의학, 금융)
- 복잡한 추론 필요
- 지식 구조 시각화 필요
```

### 2. Function Calling vs Structured Output

**핵심 인사이트**: LLM 입장에서는 **모든 것이 Structured Output**!

**Function Calling (FC)**:
```python
# 사용자가 보는 것
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string"}
                }
            }
        }
    }
]

response = llm.invoke(messages, tools=tools)
# response.tool_calls = [{"name": "get_weather", "args": {"city": "Seoul"}}]
```

**Structured Output (SO)**:
```python
# LLM이 실제로 하는 것
class WeatherQuery(BaseModel):
    city: str

response = llm.with_structured_output(WeatherQuery).invoke(messages)
# response = WeatherQuery(city="Seoul")
```

**본질**:
- FC는 **Message wrapper** + **편의 기능**
- 내부적으로는 JSON Schema를 기반으로 SO로 변환
- LLM은 항상 JSON Schema를 보고 Structured Output 생성

**실무 의사결정**:
| 상황 | 추천 |
|------|------|
| OpenAI/Anthropic (안정적 FC 지원) | FC 사용 (편리함) |
| SLM/불안정 모델 (Qwen, Gemma 등) | SO Fallback 패턴 |
| Fine-tuning 모델 | SO (더 신뢰성 높음) |
| 레거시 LLM (FC 미지원) | SO만 가능 |

**SLM Tool Calling의 문제**:
```python
# SLM (Small Language Model)의 Tool Calling 실패 사례
response = slm.invoke("서울 날씨 알려줘", tools=[get_weather])

# 예상 (FC):
# tool_calls = [{"name": "get_weather", "args": {"city": "Seoul"}}]

# 실제 (SLM):
# tool_calls = [{"name": "get_weather", "args": {}}]  # city 누락!
# 또는 JSON 파싱 오류, 잘못된 function name 등
```

**SO Fallback 패턴**:
```python
def call_tool_with_fallback(llm, messages, tool_schema):
    try:
        # 1) Function Calling 시도
        response = llm.invoke(messages, tools=[tool_schema])
        return response.tool_calls[0]
    except (ToolCallError, JSONDecodeError):
        # 2) Structured Output Fallback
        schema = tool_schema_to_pydantic(tool_schema)
        response = llm.with_structured_output(schema).invoke(messages)
        return {"name": tool_schema["function"]["name"], "args": response.dict()}
```

### 3. MCP (Model Context Protocol)

**MCP의 3대 개념**:

#### Tool (도구)
- **목적**: LLM이 실행 가능한 함수
- **특징**: 상태 변경 가능 (Side effects 허용)
- **승인**: 사용자 승인 필요 (Human-in-the-loop)
- **예시**: API 호출, 파일 쓰기, 이메일 전송, 계산

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("MyServer")

@mcp.tool()
def send_email(to: str, subject: str, body: str) -> dict:
    """이메일 전송 (상태 변경)"""
    # 실제 이메일 전송 로직
    return {"status": "sent", "to": to}
```

#### Resource (리소스)
- **목적**: LLM에게 컨텍스트 제공
- **특징**: 읽기 전용 (Side effects 없음)
- **승인**: 사용자 승인 불필요
- **URI**: `file://`, `https://`, `custom://` 등
- **예시**: 파일 내용, DB 스키마, API 문서

```python
@mcp.resource("file://{path}")
def read_file(path: str) -> str:
    """파일 내용 읽기 (읽기 전용)"""
    return Path(path).read_text()

@mcp.resource("https://api.example.com/schema")
def api_schema() -> dict:
    """API 스키마 제공"""
    return {"endpoints": [...], "models": [...]}
```

#### Prompt (프롬프트)
- **목적**: 재사용 가능한 프롬프트 템플릿
- **특징**: 변수 포함, LLM이 선택 사용
- **예시**: 코드 리뷰, 문서 작성, 분석 템플릿

```python
@mcp.prompt("code-review")
def code_review_prompt(language: str, code: str) -> str:
    return f"""
# Code Review ({language})

Please review the following code:

```{language}
{code}
```

Focus on:
1. Code quality
2. Best practices
3. Potential bugs
"""
```

**MCP vs LangChain Tools**:
| 특징 | LangChain Tools | MCP |
|------|-----------------|-----|
| **범위** | Python Agent만 | 모든 LLM 클라이언트 (Claude, ChatGPT 등) |
| **표준화** | LangChain 종속 | 표준 프로토콜 (Anthropic 주도) |
| **Resource** | 없음 | 있음 (컨텍스트 제공) |
| **Prompt** | 별도 관리 | MCP 내장 |
| **통신** | 직접 호출 | stdio / SSE / WebSocket |

### 4. 좋은 MCP 서버 설계 4원칙

Day-04의 `05_01_be_good_mcp_server_architecture.md`에서 제시하는 **프로덕션급 MCP 서버 설계 원칙**:

#### 원칙 1: 간결하고 직관적인 도구 정의
```
- 도구 이름/설명: 1문장
- 필수 파라미터: ≤3개
- 네이밍: service_action_target (예: slack_send_message)
- 선행 도구 명시: "이 도구를 호출하기 전에 X 도구를 먼저 호출하세요"
```

**나쁜 예**:
```python
@mcp.tool()
def process_data(
    data: str,
    format: str,  # json/xml/csv
    encoding: str = "utf-8",
    compression: str = None,  # gzip/bzip2/None
    validate: bool = True,
    transform: dict = None,  # 복잡한 변환 규칙
):
    """데이터 처리 (복잡한 옵션 과다)"""
    ...
```

**좋은 예**:
```python
@mcp.tool()
def parse_json(data: str) -> dict:
    """JSON 문자열을 파싱합니다."""
    return json.loads(data)

@mcp.tool()
def parse_csv(data: str) -> list[dict]:
    """CSV 문자열을 파싱합니다."""
    return list(csv.DictReader(StringIO(data)))
```

#### 원칙 2: LLM 호출 최소화 (식별자 전략)
```
문제: Slack 채널 이름 → ID 변환에 2번 호출 필요
1) list_channels() → 전체 채널 목록
2) send_message(channel_id="C12345")

해결: 채널 이름/ID 모두 수용, 내부에서 변환
```

```python
# 나쁜 예 (2단계 호출)
@mcp.tool()
def list_channels() -> list[dict]:
    return [{"id": "C123", "name": "general"}, ...]

@mcp.tool()
def send_message(channel_id: str, text: str):
    ...

# 좋은 예 (1단계 호출, 내부 변환)
@mcp.tool()
def send_message(channel: str, text: str):
    """채널 이름 또는 ID로 메시지 전송"""
    if channel.startswith("C"):  # ID
        channel_id = channel
    else:  # 이름 → ID 변환 (내부 처리)
        channel_id = get_channel_id_by_name(channel)
    slack_client.send(channel_id, text)
```

#### 원칙 3: 토큰 절감 (입출력 간결화)
```
- 입력: 필수만, 스마트 기본값 (duration=60)
- 출력: HATEOAS/메타데이터 제거, 핵심만
- 포맷 통일: Markdown으로 표준화 (Slack Block Kit → MD)
- 효과: 약 50% 토큰 절감
```

**나쁜 예**:
```json
{
  "message": {
    "id": "msg-123",
    "channel": {"id": "C123", "name": "general", "created_at": "..."},
    "user": {"id": "U123", "name": "alice", "email": "...", "avatar": "..."},
    "text": "Hello",
    "timestamp": "2025-01-27T10:00:00Z",
    "thread_ts": null,
    "reactions": [],
    "_links": {"self": "...", "channel": "..."}
  }
}
```

**좋은 예**:
```json
{
  "status": "sent",
  "channel": "general",
  "text": "Hello",
  "url": "https://slack.com/archives/C123/p1234567890"
}
```

#### 원칙 4: 명확하고 친절한 출력 메시지
```
오류: 타입 + 구체 메시지 + 수정 제안
성공: URL + next_actions (다음 가능한 행동)
부분 성공: 성공/실패 항목 분리
진행형: 상태 + 진척도 + 예상 완료 시각
```

```python
# 나쁜 예
return {"error": "Failed"}

# 좋은 예
return {
    "error": {
        "type": "PermissionDenied",
        "message": "채널 '#private'에 접근할 수 없습니다.",
        "field": "channel",
        "suggestion": "채널 관리자에게 초대를 요청하거나 다른 채널을 선택하세요.",
        "alternative_tools": ["list_accessible_channels"]
    }
}

# 성공 메시지
return {
    "status": "success",
    "resource_id": "msg-123",
    "url": "https://slack.com/archives/C123/p1234567890",
    "next_actions": [
        "react_to_message(message_id='msg-123')",
        "create_thread(message_id='msg-123')"
    ]
}
```

### 5. A2A (Agent-to-Agent) 프로토콜

**A2A의 목적**: Agent 간 표준화된 통신

**기존 문제**:
```
Agent A (LangGraph) → Agent B (CrewAI) 호출?
→ 각자 다른 API 형식, 수동 통합 필요
```

**A2A 솔루션**:
```
Agent A (LangGraph + A2A Server) ←→ Agent B (A2A Client)
→ 표준 프로토콜로 통신
```

**A2A 핵심 패턴**:
```python
# Agent를 A2A 서버로 노출
from a2a_integration import A2ALGAgentExecutor

langgraph_agent = create_react_agent(llm, tools)
a2a_executor = A2ALGAgentExecutor(langgraph_agent)
a2a_executor.start_server(port=8000)  # A2A 서버 시작

# 다른 Agent가 A2A 클라이언트로 호출
from a2a_integration import A2ALGUtils

response = await A2ALGUtils.call_a2a_agent(
    server_url="http://localhost:8000",
    task="Analyze the stock market trends for 2025",
    context={"industry": "tech"}
)
```

**A2A의 장점**:
- ✅ Agent 간 표준화된 인터페이스
- ✅ LangGraph, CrewAI, Autogen 등 다양한 프레임워크 호환
- ✅ MCP와 결합 가능 (MCP 서버를 A2A로 노출)

---

## 실습 프로젝트 가이드

### 프로젝트 1: 법률 Knowledge Graph 구축

**목표**: 근로기준법 3개 문서를 Knowledge Graph로 변환

**단계**:
1. Neo4j 실행: `./3_neo4j_docker_run.sh`
2. `01_02_graphrag_law_usage.ipynb` 실행
3. Neo4j Browser (http://localhost:7474)에서 시각화
4. Cypher 쿼리로 "연차휴가와 관련된 모든 조항" 검색

**Cypher 쿼리 예시**:
```cypher
// 특정 개념과 관련된 문서 찾기
MATCH (c:Concept {name: "연차휴가"})-[:MENTIONED_IN]-(doc:Document)
RETURN doc.title, doc.content

// 2단계 관계 탐색
MATCH (c1:Concept {name: "근로시간"})-[:RELATED_TO*1..2]-(c2:Concept)
RETURN c2.name, COUNT(*) AS frequency
ORDER BY frequency DESC
LIMIT 10
```

### 프로젝트 2: 프로덕션급 MCP 서버 구현

**목표**: Slack Bot MCP 서버 구축 (메시지 전송 + 채널 목록)

**요구사항**:
- [x] Tool: `send_message(channel, text)` - 채널 이름/ID 모두 수용
- [x] Resource: `slack://channels` - 채널 목록 제공
- [x] 식별자 전략: 내부에서 이름 → ID 변환
- [x] 오류 메시지: 권한 없음, 채널 없음 등 명확한 안내

**구현 템플릿** (`05_mcp_server_boiler_plate.py` 참고):
```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("SlackBot")

@mcp.tool()
def send_message(channel: str, text: str) -> dict:
    """Slack 메시지 전송 (채널 이름 또는 ID)"""
    # 식별자 전략: 이름 → ID 변환
    if not channel.startswith("C"):
        channel_id = get_channel_id(channel)
        if not channel_id:
            return {
                "error": {
                    "type": "ChannelNotFound",
                    "message": f"채널 '{channel}'을 찾을 수 없습니다.",
                    "suggestion": "list_channels 도구로 사용 가능한 채널을 확인하세요."
                }
            }
    else:
        channel_id = channel

    # 메시지 전송
    result = slack_client.send(channel_id, text)

    return {
        "status": "sent",
        "channel": channel,
        "url": f"https://slack.com/archives/{channel_id}/...",
        "next_actions": ["react_to_message", "create_thread"]
    }

@mcp.resource("slack://channels")
def list_channels() -> str:
    """사용 가능한 Slack 채널 목록 (Markdown)"""
    channels = slack_client.list_channels()
    return "\n".join([f"- {c['name']} (#{c['id']})" for c in channels])
```

### 프로젝트 3: A2A Deep Research 시스템

**목표**: 여러 Agent를 A2A로 연결하여 복잡한 리서치 수행

**아키텍처**:
```
Supervisor Agent (LangGraph + A2A Client)
  ├─> Arxiv Search Agent (A2A Server)
  ├─> Web Search Agent (A2A Server)
  └─> Report Writer Agent (A2A Server)
```

**실행**:
```bash
cd a2a/examples

# Step 1: MCP + LangGraph 연동
python step1_mcp_langgraph.py

# Step 2: A2A 클라이언트로 원격 Agent 호출
python step2_langgraph_a2a_client.py

# Step 3: 멀티 에이전트 시스템 비교
python step3_multiagent_systems.py
```

---

## 환경 설정

### 1. Python 환경

```bash
# 의존성 설치
cd /path/to/samsung_sds_2025_11
uv sync

# Day-04 이동
cd Day-04
```

### 2. 환경 변수 (.env)

```bash
# OpenRouter API
OPENROUTER_API_KEY=sk-or-v1-xxxxx
OPENROUTER_API_BASE=https://openrouter.ai/api/v1

# Neo4j (GraphRAG용)
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=password123

# MCP 서버 (선택)
SLACK_TOKEN=xoxb-xxxxx  # Slack Bot Token
SERPER_API_KEY=xxxxx    # Serper (웹 검색)
TAVILY_API_KEY=xxxxx    # Tavily (웹 검색)
ARXIV_API_KEY=xxxxx     # Arxiv (논문 검색)

# LangSmith (선택)
LANGSMITH_API_KEY=lsv2_pt_xxxxx
LANGSMITH_PROJECT=day4-graphrag-mcp
```

### 3. Neo4j 설치 및 실행

```bash
# Docker로 Neo4j 실행 (권장)
./3_neo4j_docker_run.sh

# 또는 수동 실행
docker run -d \
  --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/password123 \
  neo4j:latest

# 접속 확인
# Browser: http://localhost:7474
# Bolt: bolt://localhost:7687
```

### 4. SerenaMCP 설치 (선택)

```bash
cd SerenaMCP

# 의존성 설치
pip install -e .

# MCP 서버 실행
python scripts/mcp_server.py

# Claude Desktop 설정에 추가
# ~/.config/claude/claude_desktop_config.json
{
  "mcpServers": {
    "serena": {
      "command": "python",
      "args": ["/path/to/SerenaMCP/scripts/mcp_server.py"],
      "env": {"PYTHON_PATH": "/path/to/your/project"}
    }
  }
}
```

---

## 주요 아키텍처 패턴

### Pattern 1: GraphRAG 파이프라인

```python
from langchain_neo4j import Neo4jGraph, GraphCypherQAChain
from langchain_openai import ChatOpenAI

# 1) Neo4j 연결
graph = Neo4jGraph(
    url="bolt://localhost:7687",
    username="neo4j",
    password="password123"
)

# 2) 문서 → Knowledge Graph 변환
from langchain.chains import create_extraction_chain

extraction_chain = create_extraction_chain(
    llm=ChatOpenAI(),
    schema={
        "entities": ["Person", "Organization", "Concept"],
        "relationships": ["WORKS_FOR", "MENTIONS", "RELATED_TO"]
    }
)

entities = extraction_chain.run(document)

# 3) Neo4j에 저장
for entity in entities:
    graph.query(f"""
        MERGE (e:Entity {{name: '{entity.name}', type: '{entity.type}'}})
    """)

# 4) Cypher QA Chain으로 검색
cypher_chain = GraphCypherQAChain.from_llm(
    llm=ChatOpenAI(),
    graph=graph
)

answer = cypher_chain.run("근로시간과 관련된 모든 조항을 찾아라")
```

### Pattern 2: SO Fallback (신뢰성 향상)

```python
from pydantic import BaseModel
from langchain_core.utils.function_calling import convert_to_openai_tool

class WeatherQuery(BaseModel):
    city: str
    units: str = "metric"

def call_tool_with_fallback(llm, message, tool_schema):
    """FC 실패 시 SO로 Fallback"""
    try:
        # 1) Function Calling 시도
        response = llm.invoke(
            message,
            tools=[convert_to_openai_tool(WeatherQuery)]
        )
        if response.tool_calls:
            return response.tool_calls[0]
    except Exception as e:
        logger.warning(f"FC failed: {e}, fallback to SO")

    # 2) Structured Output Fallback
    response = llm.with_structured_output(WeatherQuery).invoke(message)
    return {
        "name": "get_weather",
        "args": response.dict()
    }
```

### Pattern 3: MCP Resource로 컨텍스트 주입

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("CodebaseContext")

@mcp.resource("codebase://schema")
def get_codebase_schema() -> str:
    """코드베이스 구조를 Markdown으로 제공"""
    return """
# Project Structure

- `src/`: 소스 코드
  - `agents/`: Agent 구현
  - `tools/`: MCP Tools
- `tests/`: 테스트
- `docs/`: 문서
"""

@mcp.resource("codebase://file/{path}")
def get_file_content(path: str) -> str:
    """파일 내용 읽기"""
    return Path(path).read_text()

# LLM이 Resource를 자동으로 로드하여 컨텍스트로 사용
# 사용자는 별도로 파일을 복사-붙여넣을 필요 없음
```

---

## Troubleshooting

### 문제 1: Neo4j 연결 실패

**증상**:
```
ServiceUnavailable: Failed to establish connection
```

**해결**:
```bash
# Docker 컨테이너 상태 확인
docker ps | grep neo4j

# 재시작
docker restart neo4j

# 로그 확인
docker logs neo4j

# 포트 충돌 확인
lsof -i :7474
lsof -i :7687
```

### 문제 2: MCP 서버 stdio 통신 오류

**증상**:
```
JSON-RPC parse error: Unexpected token
```

**해결**:
```python
# 로깅을 stderr로 전환 (stdout은 MCP 통신용)
import sys
import logging

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stderr,  # 중요!
    format="%(asctime)s - %(message)s"
)

# print() 사용 금지 (stdout 오염)
# print("Debug message")  # 잘못됨
logger.info("Debug message")  # 올바름
```

### 문제 3: SerenaMCP LSP 초기화 느림

**증상**:
- Java/Kotlin LSP 시작에 1-2분 소요
- 첫 실행 시 의존성 다운로드

**해결**:
```bash
# LSP 사전 초기화 (백그라운드)
python -c "from serena.tools import init_lsp; init_lsp('python')"

# 또는 경량 언어만 사용 (Python, TypeScript)
export SERENA_ENABLED_LSP="python,typescript"
```

### 문제 4: A2A 서버 포트 충돌

**증상**:
```
OSError: [Errno 48] Address already in use
```

**해결**:
```bash
# 사용 중인 프로세스 찾기
lsof -i :8000

# 종료
kill -9 <PID>

# 또는 다른 포트 사용
A2A_PORT=8001 python step1_mcp_langgraph.py
```

### 문제 5: GraphRAG Entity 추출 실패

**증상**:
- Entity/Relationship이 비어 있음
- Cypher 쿼리 결과 없음

**해결**:
```python
# 1) LLM 모델 업그레이드 (gpt-4.1 이상)
llm = ChatOpenAI(model="openai/gpt-4.1")

# 2) Prompt 개선 (예시 추가)
extraction_prompt = """
다음 문서에서 Entity와 Relationship을 추출하세요.

예시:
문서: "근로기준법 제50조는 근로시간을 규정한다."
Entity: [{"name": "근로기준법 제50조", "type": "Document"}, {"name": "근로시간", "type": "Concept"}]
Relationship: [{"source": "근로기준법 제50조", "target": "근로시간", "type": "REGULATES"}]

문서: {document}
"""

# 3) 청크 크기 조정 (너무 크면 추출 품질 저하)
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,  # 작게 조정
    chunk_overlap=50
)
```

---

## 참고 자료

### 공식 문서
- [Neo4j Documentation](https://neo4j.com/docs/)
- [MCP Official Spec](https://modelcontextprotocol.io/)
- [FastMCP GitHub](https://github.com/jlowin/fastmcp)
- [LangChain Neo4j Integration](https://python.langchain.com/docs/integrations/graphs/neo4j_cypher)

### Day-04 PDF 자료
- `03_01_MCP_이론.pdf`: MCP 개념 및 아키텍처
- `07_A2A_이론.pdf`: A2A 프로토콜 상세
- `crewai_master_from_kt.pdf`: CrewAI 참고 (Multi-Agent)
- `the-state-of-ai-in-2025-agents-innovation-and-transformation.pdf`: AI Agent 트렌드

### 프로젝트 README
- `SerenaMCP/README.md`: SerenaMCP 아키텍처 및 사용법
- `a2a/examples/code_index.md`: A2A 예제 가이드

### 다음 단계
- **Day-05**: Evaluation & Observability (Langfuse, RAGAS, DeepEval)
- **Day-06**: Fine-tuning & DeepAgent
- **Day-07**: vLLM Deployment & Optimization

---

## 요약: Day-04의 핵심 메시지

### 1. GraphRAG vs Vector RAG

```
Vector RAG: 유사도 기반 → 빠르지만 관계 파악 불가
GraphRAG: 관계 기반 → 느리지만 추론 및 탐색 가능

실무: 간단한 검색은 Vector, 복잡한 추론은 Graph
```

### 2. Function Calling의 본질

```
FC = Message wrapper + 편의 기능
내부적으로는 모두 Structured Output!
SLM은 SO Fallback 패턴 필수
```

### 3. MCP 서버 설계 원칙

```
1. 간결한 도구 정의 (파라미터 ≤3개)
2. LLM 호출 최소화 (식별자 전략)
3. 토큰 절감 (Markdown 통일, 50% 절감)
4. 명확한 출력 (오류 메시지 + 수정 제안)
```

### 4. A2A로 Agent 생태계 구축

```
LangGraph + A2A Server → 다른 프레임워크와 통신
표준 프로토콜로 Agent 재사용성 극대화
```

---

**Happy Graph Building & MCP Serving! 🔗🤖**
