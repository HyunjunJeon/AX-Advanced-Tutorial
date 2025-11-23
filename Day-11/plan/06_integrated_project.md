# 통합 프로젝트: AI 기반 데이터 분석 에이전트 시스템

## 목차

1. [프로젝트 개요](#프로젝트-개요)
2. [시스템 요구사항](#시스템-요구사항)
3. [시스템 아키텍처](#시스템-아키텍처)
4. [4가지 주제 통합 방법](#4가지-주제-통합-방법)
5. [구현 단계별 가이드](#구현-단계별-가이드)
6. [테스트 시나리오](#테스트-시나리오)
7. [평가 기준](#평가-기준)
8. [확장 아이디어](#확장-아이디어)
9. [트러블슈팅 가이드](#트러블슈팅-가이드)

---

## 프로젝트 개요

### 제목

**"AI 기반 데이터 분석 에이전트 시스템"**

### 목표

사용자가 자연어로 질문하면, Multi-Agent 시스템이 협업하여 데이터를 분석하고 시각화하며 리포트를 생성하는 통합 시스템을 구축합니다.

### 핵심 기능

1. **자연어 질의**: "지난 분기 매출 상위 5개 제품의 트렌드를 분석해줘"
2. **자동 데이터 수집**: 관련 데이터셋 찾기 및 로드
3. **데이터 분석**: 통계 분석, 트렌드 파악
4. **시각화**: 차트 및 그래프 생성
5. **리포트 생성**: 분석 결과를 자연어 리포트로 작성

### 기대 효과

- Context Engineering 4가지 주제 실전 적용
- 실무에서 바로 활용 가능한 시스템 구축
- Multi-Agent 협업 경험

### 예상 소요 시간

- **Phase 1**: 기본 구조 (2시간)
- **Phase 2**: Text Context (1.5시간)
- **Phase 3**: Tabular Context (1.5시간)
- **Phase 4**: Tool Use (1.5시간)
- **Phase 5**: Multi-Agent (1.5시간)
- **총 8시간**

---

## 시스템 요구사항

### 기술 스택

**필수 라이브러리**

```python
# Core
langchain >= 0.1.0
langchain-openai >= 0.0.5
langgraph >= 0.0.20
openai >= 1.0.0

# Text Context
chonkie >= 0.1.0
sentence-transformers >= 2.2.0
chromadb >= 0.4.0

# Tabular Context
pandas >= 2.0.0
sqlalchemy >= 2.0.0
sqlparse >= 0.4.4

# Visualization
matplotlib >= 3.7.0
seaborn >= 0.12.0

# Development
jupyter >= 1.0.0
python-dotenv >= 1.0.0
```

### 하드웨어 요구사항

**최소**
- CPU: 4코어
- RAM: 8GB
- 디스크: 10GB

**권장**
- CPU: 8코어
- RAM: 16GB
- 디스크: 20GB

### API 키

- OpenAI API Key (필수)
- Anthropic API Key (선택)

---

## 시스템 아키텍처

### 전체 구조도

```
[사용자]
    ↓
[User Interface Agent]
    - 자연어 질문 파싱
    - 의도 파악
    ↓
[Coordinator Agent] ← Main Agent
    - 작업 계획 수립
    - SubAgent 조율
    - 결과 통합
    ↓ (병렬 실행)
    ├─→ [Data Collection Agent]
    │      - 관련 데이터셋 검색 (Text Context)
    │      - 테이블 메타데이터 분석 (Tabular Context)
    │      - 데이터 로드 (Tool Use)
    │
    ├─→ [Analysis Agent]
    │      - 데이터 분석 (Tabular Context)
    │      - pandas/SQL 코드 생성 (Tool Use)
    │      - 통계 계산
    │
    ├─→ [Visualization Agent]
    │      - 차트 생성 (Tool Use)
    │      - 이미지 저장 (File System)
    │
    └─→ [Report Agent]
           - 분석 결과 해석 (Text Context)
           - 자연어 리포트 생성
           - 마크다운 문서 작성
    ↓
[Coordinator Agent]
    - 결과 취합
    - 품질 검증
    ↓
[사용자에게 반환]
```

### 컴포넌트 설명

**1. User Interface Agent**
- 역할: 사용자 입력 처리
- 입력: 자연어 질문
- 출력: 구조화된 요청

**2. Coordinator Agent (Main)**
- 역할: 전체 워크플로우 조율
- 책임: SubAgent 호출, 결과 통합
- Shared State 관리

**3. Data Collection Agent**
- 역할: 데이터 수집 및 준비
- Text Context: VectorDB에서 관련 데이터셋 검색
- Tabular Context: 테이블 메타데이터 분석
- Tool: CSV 로드, SQL 쿼리

**4. Analysis Agent**
- 역할: 데이터 분석
- Tabular Context: pandas/SQL 활용
- Tool: Code Executor, SQL Tool
- 출력: 분석 결과 (숫자, 통계)

**5. Visualization Agent**
- 역할: 데이터 시각화
- Tool: matplotlib, seaborn
- File System: 이미지 저장
- 출력: 차트 파일 경로

**6. Report Agent**
- 역할: 리포트 생성
- Text Context: 자연어 생성
- 입력: 분석 결과, 차트 경로
- 출력: 마크다운 리포트

---

## 4가지 주제 통합 방법

### Text Context 활용

**1. 데이터셋 검색**

사용자 질문: "매출 데이터를 분석해줘"

```python
# VectorDB에 데이터셋 메타데이터 저장
vectorstore.add_texts([
    "월별 매출 데이터 (2024년 1-10월), CSV 형식, /data/sales_2024.csv",
    "제품별 판매량 데이터 (2023-2024), CSV 형식, /data/products.csv",
])

# 검색
results = vectorstore.similarity_search("매출 데이터", k=1)
# → "월별 매출 데이터..." 반환
```

**2. 대화 히스토리 관리**

```python
# 단기 메모리: 최근 5턴
short_term_memory = ConversationBufferWindowMemory(k=5)

# 장기 메모리: 사용자 선호도
long_term_memory = VectorStoreRetrieverMemory(
    retriever=vectorstore.as_retriever()
)

# "지난번에 분석했던 매출 데이터 다시 보여줘"
# → 장기 메모리에서 검색
```

**3. 리포트 생성**

```python
# 분석 결과를 자연어로 설명
report = f"""
# 매출 분석 리포트

## 주요 발견사항
- 총 매출: {total_sales:,}원
- 가장 많이 팔린 제품: {top_product}
- 전월 대비 증가율: {growth_rate:.1f}%

## 상세 분석
(Text Context로 자연어 생성)
"""
```

### Tabular Context 활용

**1. 테이블 메타데이터**

```python
table_metadata = {
    "name": "sales_2024",
    "description": "2024년 월별 매출 데이터",
    "columns": [
        {"name": "month", "type": "DATE", "description": "월"},
        {"name": "product", "type": "TEXT", "description": "제품명"},
        {"name": "sales", "type": "INTEGER", "description": "매출액 (원)"},
    ],
    "file_path": "/data/sales_2024.csv"
}
```

**2. Text-to-SQL**

```python
# 자연어 질문
question = "각 제품의 총 매출을 계산해줘"

# LLM이 SQL 생성
sql = """
SELECT product, SUM(sales) as total_sales
FROM sales_2024
GROUP BY product
ORDER BY total_sales DESC
"""

# 실행
results = execute_sql(sql)
```

**3. Code Interpreter**

```python
# pandas 코드 생성 및 실행
code = """
df = pd.read_csv('/data/sales_2024.csv')
monthly_trend = df.groupby('month')['sales'].sum()
print(monthly_trend)
"""

result = execute_python_code(code)
```

### Tool Use 활용

**1. Tool 정의**

```python
tools = [
    # 데이터 로드
    Tool(
        name="load_csv",
        func=lambda path: pd.read_csv(path),
        description="CSV 파일을 로드합니다. 입력: file_path"
    ),
    
    # SQL 실행
    Tool(
        name="execute_sql",
        func=execute_sql_tool,
        description="SQL 쿼리를 실행합니다. 입력: query"
    ),
    
    # pandas 코드 실행
    Tool(
        name="execute_pandas",
        func=execute_pandas_tool,
        description="pandas 코드를 실행합니다. 입력: code"
    ),
    
    # 차트 생성
    Tool(
        name="create_chart",
        func=create_chart_tool,
        description="데이터를 시각화합니다. 입력: data, chart_type"
    ),
]
```

**2. Gateway Pattern**

```python
def data_tool_gateway(action: str, params: dict) -> dict:
    """
    데이터 관련 작업 통합 Tool
    
    Actions:
    - "load": CSV/Excel 로드
    - "query": SQL 쿼리
    - "analyze": pandas 분석
    - "visualize": 차트 생성
    """
    if action == "load":
        return load_data(**params)
    elif action == "query":
        return execute_query(**params)
    # ...
```

### Multi-Agent 활용

**1. Shared State**

```python
from typing import TypedDict, List, Optional

class AnalysisState(TypedDict):
    """모든 Agent가 공유하는 State"""
    
    # 사용자 요청
    user_question: str
    parsed_intent: dict
    
    # 데이터
    dataset_path: Optional[str]
    dataframe: Optional[str]  # JSON 직렬화
    
    # 분석 결과
    analysis_results: dict
    
    # 시각화
    chart_paths: List[str]
    
    # 리포트
    report_content: Optional[str]
    
    # 메타
    current_agent: str
    completed_agents: List[str]
```

**2. SubAgent 정의**

```python
def data_collection_agent(state: AnalysisState) -> AnalysisState:
    """데이터 수집 SubAgent"""
    
    # 최소 컨텍스트만 받음
    question = state["user_question"]
    
    # 작업 수행
    dataset_path = search_dataset(question)
    df = pd.read_csv(dataset_path)
    
    # State 업데이트
    state["dataset_path"] = dataset_path
    state["dataframe"] = df.to_json()
    state["completed_agents"].append("data_collection")
    
    return state
```

**3. Agent 협업**

```python
from langgraph.graph import StateGraph

# Graph 생성
workflow = StateGraph(AnalysisState)

# Node 추가
workflow.add_node("coordinator", coordinator_agent)
workflow.add_node("data_collection", data_collection_agent)
workflow.add_node("analysis", analysis_agent)
workflow.add_node("visualization", visualization_agent)
workflow.add_node("report", report_agent)

# Edge 정의 (순서)
workflow.set_entry_point("coordinator")
workflow.add_edge("coordinator", "data_collection")
workflow.add_edge("data_collection", "analysis")
workflow.add_edge("analysis", "visualization")
workflow.add_edge("visualization", "report")
workflow.add_edge("report", "coordinator")

# 컴파일
app = workflow.compile()
```

---

## 구현 단계별 가이드

### Phase 1: 기본 구조 구축 (2시간)

**목표**: LangGraph로 Multi-Agent 골격 구현

**단계**

1. **프로젝트 구조 생성**
```
project/
├── agents/
│   ├── __init__.py
│   ├── coordinator.py
│   ├── data_collection.py
│   ├── analysis.py
│   ├── visualization.py
│   └── report.py
├── tools/
│   ├── __init__.py
│   ├── data_tools.py
│   └── viz_tools.py
├── data/
├── outputs/
├── main.py
└── requirements.txt
```

2. **State 정의**
```python
# agents/__init__.py
from typing import TypedDict, List, Optional

class AnalysisState(TypedDict):
    user_question: str
    dataset_path: Optional[str]
    analysis_results: Optional[dict]
    chart_paths: List[str]
    report_content: Optional[str]
```

3. **Agent 골격 작성**
```python
# agents/coordinator.py
def coordinator_agent(state: AnalysisState) -> AnalysisState:
    print(f"Coordinator: 작업 시작 - {state['user_question']}")
    return state

# agents/data_collection.py
def data_collection_agent(state: AnalysisState) -> AnalysisState:
    print(f"Data Collection: 데이터 수집")
    # TODO: 구현
    return state

# 나머지 Agent도 유사하게
```

4. **Graph 구성**
```python
# main.py
from langgraph.graph import StateGraph
from agents import AnalysisState, coordinator_agent, data_collection_agent

workflow = StateGraph(AnalysisState)
workflow.add_node("coordinator", coordinator_agent)
workflow.add_node("data_collection", data_collection_agent)
# ...

app = workflow.compile()

# 테스트
result = app.invoke({
    "user_question": "매출 데이터 분석해줘",
    "chart_paths": [],
})
```

**체크포인트**
- [ ] 프로젝트 구조 생성 완료
- [ ] State 정의 완료
- [ ] 5개 Agent 골격 완료
- [ ] LangGraph 연결 완료
- [ ] 기본 실행 테스트 성공

### Phase 2: Text Context 통합 (1.5시간)

**목표**: 데이터셋 검색 및 대화 관리

**단계**

1. **VectorDB 설정**
```python
# tools/text_tools.py
from langchain_openai import OpenAIEmbeddings
from langchain.vectorstores import Chroma

embeddings = OpenAIEmbeddings()
vectorstore = Chroma(
    collection_name="datasets",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# 데이터셋 메타데이터 등록
vectorstore.add_texts([
    "2024년 월별 매출 데이터, /data/sales_2024.csv",
    "제품별 판매량 데이터, /data/products.csv",
])
```

2. **Data Collection Agent 구현**
```python
def data_collection_agent(state: AnalysisState) -> AnalysisState:
    question = state["user_question"]
    
    # VectorDB 검색
    results = vectorstore.similarity_search(question, k=1)
    dataset_info = results[0].page_content
    
    # 파일 경로 추출
    import re
    match = re.search(r'/data/\w+\.csv', dataset_info)
    dataset_path = match.group(0) if match else None
    
    state["dataset_path"] = dataset_path
    return state
```

3. **메모리 설정**
```python
# agents/coordinator.py
from langchain.memory import ConversationBufferWindowMemory

memory = ConversationBufferWindowMemory(k=5)

def coordinator_agent(state: AnalysisState) -> AnalysisState:
    # 대화 저장
    memory.save_context(
        {"input": state["user_question"]},
        {"output": "작업 시작"}
    )
    return state
```

**체크포인트**
- [ ] VectorDB 설정 완료
- [ ] 데이터셋 메타데이터 등록
- [ ] 데이터셋 검색 기능 구현
- [ ] 메모리 통합 완료

### Phase 3: Tabular Context 통합 (1.5시간)

**목표**: 테이블 분석 및 SQL/pandas 실행

**단계**

1. **Analysis Agent 구현**
```python
# agents/analysis.py
import pandas as pd
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

def analysis_agent(state: AnalysisState) -> AnalysisState:
    dataset_path = state["dataset_path"]
    question = state["user_question"]
    
    # CSV 로드
    df = pd.read_csv(dataset_path)
    
    # pandas 코드 생성
    prompt = f"""
    다음 데이터프레임(df)이 로드되어 있습니다:
    {df.head().to_string()}
    
    질문: {question}
    
    이 질문에 답하는 pandas 코드를 작성하세요 (print로 결과 출력):
    """
    
    code = llm.invoke(prompt).content
    
    # 코드 실행
    local_vars = {"pd": pd, "df": df}
    exec(code, {}, local_vars)
    
    # 결과 저장
    state["analysis_results"] = {"code": code, "df_json": df.to_json()}
    
    return state
```

2. **테이블 메타데이터 생성**
```python
# tools/data_tools.py
def generate_table_metadata(csv_path):
    df = pd.read_csv(csv_path)
    
    metadata = {
        "path": csv_path,
        "shape": df.shape,
        "columns": [
            {
                "name": col,
                "dtype": str(df[col].dtype),
                "sample": df[col].iloc[0]
            }
            for col in df.columns
        ]
    }
    
    return metadata
```

**체크포인트**
- [ ] Analysis Agent 구현 완료
- [ ] pandas 코드 생성 및 실행
- [ ] 테이블 메타데이터 생성
- [ ] 분석 결과 State에 저장

### Phase 4: Tool Use 구현 (1.5시간)

**목표**: Tool 정의 및 시각화

**단계**

1. **Visualization Agent 구현**
```python
# agents/visualization.py
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def visualization_agent(state: AnalysisState) -> AnalysisState:
    df_json = state["analysis_results"]["df_json"]
    df = pd.read_json(df_json)
    
    # 차트 생성
    plt.figure(figsize=(10, 6))
    df.plot(kind='bar')
    plt.title("매출 분석")
    
    # 저장
    chart_path = f"./outputs/chart_{state['user_question'][:10]}.png"
    plt.savefig(chart_path)
    plt.close()
    
    state["chart_paths"].append(chart_path)
    
    return state
```

2. **Tool 등록**
```python
# tools/__init__.py
from langchain.tools import Tool

tools = [
    Tool(
        name="load_csv",
        func=lambda path: pd.read_csv(path),
        description="CSV 파일 로드"
    ),
    Tool(
        name="create_chart",
        func=create_chart_tool,
        description="데이터 시각화"
    ),
]
```

**체크포인트**
- [ ] Visualization Agent 구현
- [ ] 차트 생성 및 저장
- [ ] Tool 정의 완료

### Phase 5: Multi-Agent 최종 통합 (1.5시간)

**목표**: Agent 협업 및 리포트 생성

**단계**

1. **Report Agent 구현**
```python
# agents/report.py
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

def report_agent(state: AnalysisState) -> AnalysisState:
    question = state["user_question"]
    analysis = state["analysis_results"]
    charts = state["chart_paths"]
    
    prompt = f"""
    다음 분석 결과를 바탕으로 리포트를 작성하세요:
    
    질문: {question}
    분석 코드: {analysis["code"]}
    차트: {charts}
    
    마크다운 형식으로 작성하세요.
    """
    
    report = llm.invoke(prompt).content
    
    state["report_content"] = report
    
    # 파일 저장
    with open("./outputs/report.md", "w") as f:
        f.write(report)
    
    return state
```

2. **Coordinator 최종 구현**
```python
# agents/coordinator.py
def coordinator_agent(state: AnalysisState) -> AnalysisState:
    # 시작 시
    if "completed_agents" not in state:
        print(f"작업 시작: {state['user_question']}")
        state["completed_agents"] = []
        return state
    
    # 완료 시
    if len(state["completed_agents"]) >= 4:
        print("모든 작업 완료!")
        print(f"리포트: {state['report_content'][:100]}...")
    
    return state
```

**체크포인트**
- [ ] Report Agent 구현
- [ ] 리포트 생성 완료
- [ ] Coordinator 통합 완료
- [ ] 전체 시스템 테스트

---

## 테스트 시나리오

### 시나리오 1: 월별 매출 분석

**질문**
"2024년 월별 매출 트렌드를 분석하고 시각화해줘"

**예상 결과**
1. Data Collection: sales_2024.csv 로드
2. Analysis: 월별 합계 계산
3. Visualization: 선 그래프 생성
4. Report: 마크다운 리포트 생성

**성공 기준**
- [ ] 올바른 데이터셋 선택
- [ ] 정확한 통계 계산
- [ ] 차트 생성 및 저장
- [ ] 자연어 리포트 생성

### 시나리오 2: 제품별 판매량 비교

**질문**
"가장 많이 팔린 상위 5개 제품과 판매량을 보여줘"

**예상 결과**
1. Data Collection: products.csv 로드
2. Analysis: GROUP BY + ORDER BY
3. Visualization: 바 차트
4. Report: 상위 5개 제품 설명

**성공 기준**
- [ ] SQL 쿼리 정확성
- [ ] 상위 5개 정확히 추출
- [ ] 차트 가독성
- [ ] 리포트 완성도

### 시나리오 3: 복합 질문

**질문**
"지난 3개월간 매출이 감소한 제품을 찾고, 원인을 분석해줘"

**예상 결과**
1. Data Collection: 여러 데이터셋 조합
2. Analysis: 시계열 분석 + 감소 패턴 탐지
3. Visualization: 여러 차트
4. Report: 종합 분석 리포트

**성공 기준**
- [ ] 복잡한 쿼리 생성
- [ ] 트렌드 분석 정확성
- [ ] 다중 차트 생성
- [ ] 인사이트 도출

---

## 평가 기준

### 기능적 요구사항 (60점)

1. **자연어 이해** (10점)
   - [ ] 사용자 질문 정확히 파싱
   - [ ] 의도 파악

2. **데이터 수집** (10점)
   - [ ] 관련 데이터셋 검색
   - [ ] 데이터 로드

3. **데이터 분석** (15점)
   - [ ] pandas/SQL 코드 생성
   - [ ] 정확한 계산
   - [ ] 에러 처리

4. **시각화** (10점)
   - [ ] 차트 생성
   - [ ] 적절한 차트 타입 선택
   - [ ] 가독성

5. **리포트 생성** (15점)
   - [ ] 자연어 설명
   - [ ] 마크다운 형식
   - [ ] 완성도

### 비기능적 요구사항 (40점)

6. **성능** (10점)
   - [ ] 응답 시간 < 30초
   - [ ] Token 효율성

7. **안정성** (10점)
   - [ ] 에러 처리
   - [ ] 복구 메커니즘

8. **코드 품질** (10점)
   - [ ] PEP 8 준수
   - [ ] Type Hints
   - [ ] 주석

9. **확장성** (10점)
   - [ ] 새로운 Agent 추가 용이
   - [ ] 새로운 Tool 추가 용이

---

## 확장 아이디어

### 1. 실시간 데이터 스트리밍

**기능**: 실시간 데이터를 지속적으로 분석

**구현**:
- Apache Kafka 또는 Redis Stream 연동
- Streaming Analysis Agent 추가
- 대시보드 실시간 업데이트

### 2. 예측 모델 통합

**기능**: 머신러닝 모델로 미래 예측

**구현**:
- sklearn, XGBoost 통합
- Prediction Agent 추가
- 시계열 예측 (ARIMA, Prophet)

### 3. 대시보드 생성

**기능**: 인터랙티브 웹 대시보드

**구현**:
- Streamlit 또는 Dash 사용
- 실시간 차트 업데이트
- 사용자 인터랙션

### 4. 자동 리포트 스케줄링

**기능**: 정기적으로 자동 리포트 생성

**구현**:
- Celery 또는 APScheduler 사용
- 이메일 발송 (SMTP)
- 슬랙 알림

### 5. 음성 인터페이스

**기능**: 음성으로 질문하고 답변 받기

**구현**:
- Whisper (음성 인식)
- TTS (음성 합성)
- 음성 대화 Agent

---

## 트러블슈팅 가이드

### 일반적인 문제

**문제 1: LangGraph 실행 오류**
```
TypeError: StateGraph() missing required argument
```
**해결**: TypedDict로 State 정의 확인

**문제 2: pandas 코드 실행 실패**
```
NameError: name 'df' is not defined
```
**해결**: exec() 시 local_vars에 df 포함

**문제 3: 차트가 생성되지 않음**
```
RuntimeError: No display found
```
**해결**: matplotlib backend 설정
```python
import matplotlib
matplotlib.use('Agg')
```

**문제 4: API Rate Limit**
```
RateLimitError: Rate limit exceeded
```
**해결**: 
- time.sleep() 추가
- Tier 업그레이드

**문제 5: Token 초과**
```
InvalidRequestError: max_tokens exceeded
```
**해결**:
- 데이터 샘플링
- Contextual Chunk 크기 줄이기

### 디버깅 팁

1. **verbose=True 활용**
```python
workflow = StateGraph(AnalysisState)
# ...
app = workflow.compile(debug=True)
```

2. **로깅 추가**
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

3. **State 출력**
```python
def coordinator_agent(state):
    print(f"Current State: {state}")
    return state
```

---

## 다음 단계

### 프로덕션 배포 고려사항

1. **보안**
   - API 키 환경변수 관리
   - 입력 검증 및 Sanitization
   - SQL Injection 방지

2. **모니터링**
   - Prometheus + Grafana
   - Agent 실행 로그
   - 성능 메트릭

3. **스케일링**
   - Agent 병렬 실행
   - 부하 분산
   - 캐싱

4. **CI/CD**
   - GitHub Actions
   - 자동 테스트
   - 자동 배포

---

**완료!**

축하합니다! Context Engineering의 4가지 주제를 모두 통합한 시스템을 구축했습니다.

**이전 문서**: [05_references.md](./05_references.md)

