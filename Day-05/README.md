# Day-05: Evaluation & Observability - RAGAS, Langfuse, DeepEval

**Samsung SDS 2025 LangGraph Advanced Tutorial - Day 05**

이 디렉토리는 **RAG/Agent 평가**, **Observability (관찰 가능성)**, **Synthetic Dataset 생성**, **LLM Judge Bias 완화**를 다루는 프로덕션 운영 핵심 학습 자료입니다.

## 목차

- [프로젝트 개요](#프로젝트-개요)
- [학습 목표](#학습-목표)
- [디렉토리 구조](#디렉토리-구조)
- [노트북 실행 순서](#노트북-실행-순서)
- [핵심 개념](#핵심-개념)
- [실습 프로젝트 가이드](#실습-프로젝트-가이드)
- [환경 설정](#환경-설정)
- [주요 아키텍처 패턴](#주요-아키텍처-패턴)
- [Troubleshooting](#troubleshooting)

---

## 프로젝트 개요

Day-05는 **프로덕션 운영의 핵심**인 **평가**와 **관찰 가능성**에 집중합니다:

### 1. RAG 평가 (RAGAS)
- **노트북**: `01_ragas_evaluation.ipynb`
- **핵심**: Faithfulness, Answer Relevancy, Context Precision/Recall

### 2. Observability (Langfuse)
- **노트북**: `02_langfuse_langgraph_integration.ipynb`
- **스크립트**: `langfuse_conn.py`, `langfuse_integration_langgraph.py`, `langfuse_evaluate_langgraph_agents.py`
- **핵심**: Trace, Span, Generation 추적, Prompt 관리

### 3. AI Agent 평가 (DeepEval)
- **노트북**: `03_deepeval.ipynb`
- **핵심**: Tool Correctness, Agent Goal Success, Hallucination 감지

### 4. Synthetic Dataset 생성
- **노트북**: `04_persona_dataset.ipynb`
- **파일**: `persona_definitions.yaml`, `persona_based_dataset.jsonl`
- **핵심**: Persona 기반 고품질 테스트 데이터 생성

### 5. LLM Judge Bias 완화
- **노트북**: `05_llm_judge_bias_mitigation.ipynb`
- **핵심**: Position Bias, Length Bias 감지 및 완화

### 6. DeepResearch 프로젝트
- **디렉토리**: `DeepResearch/`
- **핵심**: Langfuse 통합 실전 예제, LangGraph 프로젝트 구조

**난이도**: 중급 ~ 고급
**예상 학습 시간**: 8-10시간
**전제 조건**:
- Day-01~Day-04 완료
- RAG 시스템 구축 경험
- Docker 사용 경험 (Langfuse 로컬 설치)

---

## 학습 목표

### Phase 1: RAG 평가 (RAGAS)
- ✅ RAGAS 4대 메트릭 이해: Faithfulness, Answer Relevancy, Context Precision, Context Recall
- ✅ RAG 파이프라인 평가 데이터셋 생성
- ✅ LLM-as-a-Judge 패턴 구현
- ✅ 평가 결과 분석 및 RAG 시스템 개선

### Phase 2: Observability (Langfuse)
- ✅ Trace, Span, Generation 개념 이해
- ✅ LangGraph Agent에 Langfuse 통합
- ✅ Prompt 버전 관리 및 성능 비교
- ✅ Langfuse UI에서 실시간 모니터링
- ✅ 비용 추적 및 토큰 사용량 분석

### Phase 3: AI Agent 평가 (DeepEval)
- ✅ DeepEval 14+ 메트릭 활용
- ✅ Tool Correctness: Agent가 올바른 도구를 선택했는가?
- ✅ Agent Goal Success: Agent가 목표를 달성했는가?
- ✅ Synthetic Dataset 자동 생성

### Phase 4: Synthetic Dataset
- ✅ Persona 기반 데이터셋 설계 (Junior Dev, Senior Engineer, Non-Tech Manager 등)
- ✅ 고품질 질문-답변 쌍 생성
- ✅ 다양성 확보 (기술 수준, 커뮤니케이션 스타일, 질문 패턴)

### Phase 5: LLM Judge Bias 완화
- ✅ Position Bias: 답변 순서에 따른 편향
- ✅ Length Bias: 답변 길이에 따른 편향
- ✅ Bias 완화 기법: Shuffling, Calibration

---

## 디렉토리 구조

```
Day-05/
├── 01_ragas_evaluation.ipynb                       # RAGAS로 RAG 평가
├── 02_langfuse_langgraph_integration.ipynb         # Langfuse + LangGraph 통합
├── 03_deepeval.ipynb                               # DeepEval로 Agent 평가
├── 04_persona_dataset.ipynb                        # Persona 기반 데이터셋 생성
├── 05_llm_judge_bias_mitigation.ipynb              # LLM Judge Bias 완화
├── langfuse_conn.py                                # Langfuse 연결 헬퍼
├── langfuse_integration_langgraph.py               # Langfuse + LangGraph 통합 코드
├── langfuse_evaluate_langgraph_agents.py           # LangGraph Agent 평가
├── langfuse_base_synthetic_datasets.py             # Synthetic Dataset 생성
├── langfuse_prompt_management_performance_benchmark.py  # Prompt 성능 벤치마크
├── langfuse-docker-compose.yml                     # Langfuse 로컬 설치 (Docker)
├── persona_definitions.yaml                        # Persona 정의 (6개)
├── persona_based_dataset.jsonl                     # 생성된 데이터셋
├── openrouter_llm.py                               # LLM 헬퍼 모듈
├── deepagent_based_research_agent.py               # DeepAgent 리서치 에이전트
├── stateful_deepagent.ipynb                        # Stateful DeepAgent 예제
├── DeepResearch/                                   # DeepResearch 프로젝트
│   ├── src/
│   │   ├── deep_researcher.py                      # 핵심 Agent 구현
│   │   ├── state.py                                # StateGraph 정의
│   │   ├── prompts.py                              # 프롬프트 템플릿
│   │   ├── evaluation.py                           # 평가 로직
│   │   └── utils.py                                # 유틸리티
│   └── langgraph.json                              # LangGraph 프로젝트 설정
├── langgraph_project_structure.md                 # LangGraph 프로젝트 구조 가이드
├── Agent Tools & Interoperability with MCP.pdf     # MCP 연동 참고 자료
├── Context Engineering- Sessions, Memory.pdf       # 컨텍스트 엔지니어링
└── .env                                            # API 키 설정
```

---

## 노트북 실행 순서

### 🚀 Quick Start (핵심만 빠르게 - 3시간)

```bash
# RAG 평가 기초
01_ragas_evaluation.ipynb                           # 60분

# Observability 기초
02_langfuse_langgraph_integration.ipynb             # 90분

# DeepEval 맛보기 (선택)
03_deepeval.ipynb                                   # 40분
```

### 📚 Full Learning Path (체계적 학습 - 8-10시간)

#### Track 1: RAG 평가 (RAGAS) - 2시간

| 순서 | 파일 | 주요 학습 내용 | 소요 시간 |
|------|------|----------------|-----------|
| 1 | `01_ragas_evaluation.ipynb` | RAGAS 4대 메트릭, RAG 평가 데이터셋, LLM-as-a-Judge | 90분 |

**RAGAS 핵심 메트릭**:
```python
from ragas import evaluate
from ragas.metrics import (
    faithfulness,          # 답변이 컨텍스트에 근거하는가?
    answer_relevancy,      # 답변이 질문과 관련 있는가?
    context_precision,     # 컨텍스트가 정확한가?
    context_recall         # 필요한 컨텍스트를 모두 검색했는가?
)

result = evaluate(
    dataset=eval_dataset,
    metrics=[faithfulness, answer_relevancy, context_precision, context_recall]
)
```

**체크포인트**:
- [ ] RAGAS 4대 메트릭 이해 및 설명 가능
- [ ] RAG 평가 데이터셋 (question, context, answer, ground_truth) 생성
- [ ] 평가 결과 분석 및 RAG 시스템 개선 방향 도출

#### Track 2: Observability (Langfuse) - 3시간

| 순서 | 파일 | 주요 학습 내용 | 소요 시간 |
|------|------|----------------|-----------|
| 1 | Langfuse 로컬 설치 (`langfuse-docker-compose.yml`) | Docker로 Langfuse 실행 | 10분 |
| 2 | `langfuse_conn.py` | Langfuse 연결 헬퍼 | 10분 |
| 3 | `02_langfuse_langgraph_integration.ipynb` | LangGraph + Langfuse 통합 | 90분 |
| 4 | `langfuse_prompt_management_performance_benchmark.py` | Prompt 버전 관리 및 성능 비교 | 30분 |
| 5 | `DeepResearch/` 프로젝트 분석 | 실전 Langfuse 통합 예제 | 40분 |

**Langfuse 핵심 개념**:
```python
from langfuse import Langfuse

langfuse = Langfuse()

# Trace: 전체 요청 추적
with langfuse.start_as_current_span(name="rag-query") as trace:
    # Span: 개별 단계 추적
    with trace.start_as_current_observation(
        as_type="span",
        name="retrieval"
    ) as retrieval_span:
        docs = retriever.invoke(query)
        retrieval_span.update(output=docs)

    # Generation: LLM 호출 추적
    with trace.start_as_current_observation(
        as_type="generation",
        name="generation",
        model="gpt-4",
        input=query
    ) as gen:
        response = llm.invoke(query)
        gen.update(
            output=response,
            usage_details={"prompt_tokens": 100, "completion_tokens": 50},
            cost_details={"total_cost": 0.002}
        )
        gen.score(name="relevance", value=0.95)
```

**체크포인트**:
- [ ] Langfuse 로컬 인스턴스 실행 (http://localhost:3000)
- [ ] Trace, Span, Generation 개념 이해 및 구현
- [ ] Langfuse UI에서 실시간 트레이스 확인
- [ ] Prompt 버전 관리 및 A/B 테스트

#### Track 3: AI Agent 평가 (DeepEval) - 2시간

| 순서 | 파일 | 주요 학습 내용 | 소요 시간 |
|------|------|----------------|-----------|
| 1 | `03_deepeval.ipynb` | DeepEval 14+ 메트릭, Tool Correctness, Agent Goal Success | 90분 |
| 2 | `langfuse_evaluate_langgraph_agents.py` | DeepEval + Langfuse 통합 | 30분 |

**DeepEval 핵심 메트릭**:
```python
from deepeval import evaluate
from deepeval.metrics import (
    AnswerRelevancyMetric,
    FaithfulnessMetric,
    HallucinationMetric,
    ToolCorrectnessMetric,  # Agent 전용
    AgentGoalSuccessMetric  # Agent 전용
)

# RAG 평가
rag_metrics = [
    AnswerRelevancyMetric(),
    FaithfulnessMetric(),
    HallucinationMetric()
]

# Agent 평가
agent_metrics = [
    ToolCorrectnessMetric(expected_tools=["search", "calculator"]),
    AgentGoalSuccessMetric(goal="Find the latest stock price")
]

evaluate(test_cases, metrics=agent_metrics)
```

**체크포인트**:
- [ ] DeepEval 설치 및 기본 메트릭 실행
- [ ] Tool Correctness로 Agent 도구 선택 평가
- [ ] Agent Goal Success로 목표 달성 여부 평가
- [ ] Hallucination 메트릭으로 환각 감지

#### Track 4: Synthetic Dataset 생성 - 2시간

| 순서 | 파일 | 주요 학습 내용 | 소요 시간 |
|------|------|----------------|-----------|
| 1 | `04_persona_dataset.ipynb` | Persona 기반 데이터셋 생성 | 60분 |
| 2 | `persona_definitions.yaml` | 6개 Persona 정의 분석 | 20분 |
| 3 | `langfuse_base_synthetic_datasets.py` | Langfuse 기반 Synthetic Dataset | 40분 |

**Persona 예시** (6개 정의):
1. **Junior Developer**: 초급 개발자, 상세한 가이드 필요
2. **Senior Engineer**: 시니어 엔지니어, 간결한 답변 선호
3. **Non-Technical Manager**: 비기술 관리자, 비즈니스 영향도 중심
4. **DevOps Engineer**: DevOps 엔지니어, 인프라/자동화 중심
5. **QA Tester**: QA 테스터, 재현 단계 중시
6. **Security Admin**: 보안 관리자, 권한/규정 준수 중심

**Persona 기반 질문 생성**:
```python
from langchain_openai import ChatOpenAI
import yaml

# Persona 정의 로드
personas = yaml.safe_load(Path("persona_definitions.yaml").read_text())

# Persona별 질문 생성
for persona in personas["personas"]:
    questions = llm.invoke(f"""
    {persona['role_description']} 페르소나로 IT Helpdesk 질문 5개 생성.

    특징:
    - 기술 수준: {persona['characteristics']['expertise_level']}
    - 커뮤니케이션: {persona['characteristics']['communication_style']}
    - 선호: {persona['characteristics']['detail_preference']}

    예시:
    {persona['example_questions'][:2]}
    """)
```

**체크포인트**:
- [ ] 6개 Persona 이해 및 특징 구분
- [ ] Persona별 질문 100개 이상 생성
- [ ] 다양성 검증 (기술 수준, 커뮤니케이션 스타일)

#### Track 5: LLM Judge Bias 완화 - 1시간

| 순서 | 파일 | 주요 학습 내용 | 소요 시간 |
|------|------|----------------|-----------|
| 1 | `05_llm_judge_bias_mitigation.ipynb` | Position Bias, Length Bias 감지 및 완화 | 60분 |

**Position Bias (순서 편향)**:
```python
# 문제: LLM Judge가 첫 번째 답변을 선호하는 경향
candidates = ["Answer A", "Answer B"]

# Naive 방식 (Biased)
score_A_first = judge.invoke([A, B])  # A가 더 높은 점수
score_B_first = judge.invoke([B, A])  # B가 더 높은 점수? (Position Bias!)

# Bias 완화: Shuffling + Aggregation
scores = []
for _ in range(5):  # 5번 반복
    shuffled = random.shuffle(candidates)
    scores.append(judge.invoke(shuffled))
final_score = aggregate(scores)  # 평균 또는 투표
```

**Length Bias (길이 편향)**:
```python
# 문제: LLM Judge가 긴 답변을 선호하는 경향
short_answer = "Yes."  # 짧고 정확
long_answer = "Yes, absolutely. Here are 10 reasons why..." # 길고 장황

# Bias 완화: Length Normalization
def normalize_by_length(score, length):
    return score / (1 + 0.1 * log(length))  # 길이에 따라 패널티
```

**체크포인트**:
- [ ] Position Bias 감지 및 Shuffling으로 완화
- [ ] Length Bias 감지 및 정규화로 완화
- [ ] Bias 완화 전후 비교 분석

---

## 핵심 개념

### 1. RAGAS: RAG 평가의 표준

**RAGAS의 4대 메트릭**:

#### 1) Faithfulness (충실도)
```
질문: "근로기준법에서 근로시간은 최대 몇 시간인가?"
컨텍스트: "근로기준법 제50조: 근로시간은 1주 40시간을 초과할 수 없다."
답변: "근로시간은 1주 60시간입니다."  ← 잘못됨 (Faithfulness = 0)

평가: 답변이 컨텍스트에 근거하는가?
```

**계산 방식**:
```python
faithfulness = (컨텍스트에서 지지되는 문장 수) / (답변 전체 문장 수)
```

#### 2) Answer Relevancy (답변 관련성)
```
질문: "VPN 연결 방법을 알려주세요."
답변: "VPN은 Virtual Private Network의 약자입니다. 역사적으로..."
← 질문과 무관 (Answer Relevancy 낮음)

답변: "VPN 클라이언트를 다운로드하고, 회사 이메일로 로그인하세요."
← 질문에 직접 답변 (Answer Relevancy 높음)

평가: 답변이 질문과 관련 있는가?
```

**계산 방식** (LLM-as-a-Judge):
```python
# LLM이 답변으로부터 역으로 질문 생성
generated_questions = llm.generate_questions(answer)

# 원본 질문과 생성된 질문들의 유사도
relevancy = cosine_similarity(original_question, generated_questions).mean()
```

#### 3) Context Precision (컨텍스트 정확도)
```
질문: "연차휴가는 몇 일인가?"
검색된 컨텍스트:
[1] "연차휴가는 1년 근무 시 15일" ← Relevant (정답 포함)
[2] "근로시간은 1주 40시간" ← Irrelevant
[3] "휴게시간은 1시간" ← Irrelevant

Context Precision = 관련 있는 컨텍스트 비율 = 1/3 = 0.33

평가: 검색된 컨텍스트가 정확한가? (노이즈 비율)
```

#### 4) Context Recall (컨텍스트 재현율)
```
Ground Truth: "연차휴가는 1년 근무 시 15일, 3년 근무 시 16일"
검색된 컨텍스트: "연차휴가는 1년 근무 시 15일"  ← 일부만 검색

Context Recall = Ground Truth에서 검색된 비율 = 0.5

평가: 필요한 컨텍스트를 모두 검색했는가?
```

**RAGAS vs 전통적 메트릭**:
| 메트릭 | RAGAS | 전통적 메트릭 (BLEU, ROUGE) |
|--------|-------|----------------------------|
| **평가 대상** | RAG 파이프라인 전체 | 텍스트 유사도만 |
| **컨텍스트** | 고려함 | 고려 안 함 |
| **의미** | 의미 기반 (LLM 사용) | 단어 일치 기반 |
| **RAG 특화** | ✅ | ❌ |

### 2. Langfuse: Observability의 핵심

**Langfuse의 3대 개념**:

#### 1) Trace (추적)
```
전체 요청의 최상위 단위
예: "사용자가 '근로시간 제한' 질문 → 답변 생성까지"

Trace
  ├─ Retrieval Span
  ├─ Reranking Span
  └─ Generation
```

#### 2) Span (구간)
```
Trace 내부의 개별 작업 단위
예: Retrieval, Reranking, Prompt 구성 등

Span 정보:
- 시작/종료 시각
- 입력/출력 데이터
- 메타데이터 (chunk 수, 검색 시간 등)
```

#### 3) Generation (생성)
```
LLM 호출 특화 Span
추가 정보:
- 모델명 (gpt-4, claude-sonnet-4.5)
- 토큰 사용량 (prompt_tokens, completion_tokens)
- 비용 (total_cost)
- 응답 시간 (latency)
```

**Langfuse 코드 예시**:
```python
from langfuse import Langfuse

langfuse = Langfuse()

# Trace 시작
with langfuse.start_as_current_span(name="rag-pipeline") as trace:
    # Span 1: Retrieval
    with trace.start_as_current_observation(
        as_type="span",
        name="vector-search",
        input={"query": "근로시간 제한"}
    ) as retrieval:
        docs = retriever.invoke(query)
        retrieval.update(
            output={"docs": docs, "count": len(docs)},
            metadata={"similarity_threshold": 0.7}
        )

    # Generation: LLM 호출
    with trace.start_as_current_observation(
        as_type="generation",
        name="answer-generation",
        model="openai/gpt-4.1",
        input={"query": query, "context": docs}
    ) as gen:
        response = llm.invoke(prompt)
        gen.update(
            output=response,
            usage_details={"prompt_tokens": 1500, "completion_tokens": 300},
            cost_details={"total_cost": 0.027}  # $0.027
        )

        # 스코어링 (NUMERIC, BOOLEAN, CATEGORICAL)
        gen.score(name="answer_quality", value=0.92, data_type="NUMERIC")
        gen.score(name="hallucination_free", value=True, data_type="BOOLEAN")
```

**Langfuse UI 기능**:
- **Traces 탭**: 모든 요청 추적, 필터링, 검색
- **Prompt 관리**: 버전 관리, A/B 테스트, 성능 비교
- **Analytics**: 토큰 사용량, 비용, 레이턴시 분석
- **Scoring**: 자동/수동 스코어링, 메트릭 대시보드

### 3. DeepEval: AI Agent 평가 특화

**DeepEval vs RAGAS**:
| 특징 | RAGAS | DeepEval |
|------|-------|----------|
| **주력** | RAG 파이프라인 평가 | AI Agent 평가 |
| **메트릭 수** | 4개 (RAG 특화) | 14+ (범용) |
| **Agent 메트릭** | 없음 | ✅ Tool Correctness, Agent Goal Success |
| **Synthetic Dataset** | 제한적 | ✅ 자동 생성 기능 |
| **통합** | LangChain, LlamaIndex | LangChain, LangGraph, Autogen |

**DeepEval Agent 메트릭**:

#### 1) Tool Correctness (도구 정확성)
```python
from deepeval.metrics import ToolCorrectnessMetric
from deepeval.test_case import LLMTestCase

# 예상되는 도구 호출
expected_tools = ["search_web", "calculate"]

# 실제 Agent 실행 결과
actual_tools = ["search_web", "calculator"]  # 'calculator' 오타!

metric = ToolCorrectnessMetric(expected_tools=expected_tools)
test_case = LLMTestCase(
    input="2025년 S&P 500 평균값을 계산하세요",
    actual_tools_used=actual_tools
)

score = metric.measure(test_case)
# Tool Correctness = 0.5 (1/2개 정확)
```

#### 2) Agent Goal Success (목표 달성)
```python
from deepeval.metrics import AgentGoalSuccessMetric

goal = "사용자 이메일로 결과를 전송"
actual_output = "계산 완료. 결과: 4500.23"  # 이메일 전송 안 함!

metric = AgentGoalSuccessMetric(goal=goal)
test_case = LLMTestCase(
    input="계산 후 이메일로 보내주세요",
    actual_output=actual_output
)

score = metric.measure(test_case)
# Agent Goal Success = 0 (목표 미달성)
```

#### 3) Hallucination (환각 감지)
```python
from deepeval.metrics import HallucinationMetric

context = "근로기준법 제50조: 1주 40시간"
output = "근로기준법에 따르면 1주 60시간입니다."  # 환각!

metric = HallucinationMetric()
test_case = LLMTestCase(
    input="근로시간 제한은?",
    actual_output=output,
    context=[context]
)

score = metric.measure(test_case)
# Hallucination Score = HIGH (환각 감지)
```

### 4. Synthetic Dataset: 고품질 테스트 데이터 생성

**Persona 기반 데이터 생성의 장점**:

1. **다양성 확보**: 6가지 Persona → 다양한 커뮤니케이션 스타일
2. **현실성**: 실제 사용자 행동 패턴 반영
3. **확장성**: Persona 추가로 무한 확장
4. **테스트 커버리지**: 모든 사용자 유형 대응 검증

**Persona 예시**:
```yaml
- name: "Junior Developer"
  characteristics:
    expertise_level: "초급"
    communication_style: "정중하고 학습 지향적"
    detail_preference: "상세한 단계별 설명"

  behaviors:
    - "질문 전에 구글링이나 문서를 먼저 확인"
    - "매우 정중한 어조 사용 (죄송합니다, 감사합니다)"
    - "자신의 이해 수준을 명시 (제가 초보라서...)"

  example_questions:
    - "안녕하세요, 개발 환경에서 데이터베이스 연결이 안 되는데 config 파일을 어디서 수정해야 하나요?"
    - "Git 저장소에 푸시 권한이 없다고 나오는데, 어떻게 권한을 요청하나요?"
```

**Persona별 생성 예시**:
| Persona | 질문 스타일 | 예시 |
|---------|-------------|------|
| Junior Developer | 정중, 학습 지향 | "Git 푸시 권한을 어떻게 요청하나요?" |
| Senior Engineer | 직접적, 간결 | "Prod 환경 API latency 3초. CloudWatch 정상. 원인?" |
| Non-Tech Manager | 비즈니스 영향 | "팀원 5명 라이선스 신청, 다음 주까지 필요. 절차는?" |
| DevOps Engineer | 인프라 중심 | "K8s pod OOMKilled. memory limit 4Gi, 사용량 2Gi. 원인?" |
| QA Tester | 재현 단계 중심 | "로그인 실패 재현: Chrome 120, Windows 11. 로그 필요?" |
| Security Admin | 권한/규정 | "프로덕션 DB 읽기 권한 신청. SOC2 규정 승인 프로세스?" |

### 5. LLM Judge Bias 완화

**Position Bias (순서 편향)**:
```python
# 실험: LLM Judge가 답변 순서에 영향받는가?
answers = [
    "Answer A: 짧지만 정확",
    "Answer B: 길고 상세하지만 일부 오류"
]

# Test 1: A 먼저
result_1 = judge.invoke([A, B])  # A wins

# Test 2: B 먼저
result_2 = judge.invoke([B, A])  # B wins?!

# Position Bias 존재!
```

**완화 방법 1: Shuffling**:
```python
def unbiased_judge(candidates, n_trials=5):
    scores = {c: 0 for c in candidates}

    for _ in range(n_trials):
        shuffled = random.shuffle(candidates)
        winner = judge.invoke(shuffled)
        scores[winner] += 1

    return max(scores, key=scores.get)  # 가장 많이 승리한 답변
```

**완화 방법 2: Pairwise Comparison (쌍별 비교)**:
```python
# 모든 쌍을 비교하여 순서 편향 제거
def pairwise_judge(candidates):
    scores = {c: 0 for c in candidates}

    for i, c1 in enumerate(candidates):
        for c2 in candidates[i+1:]:
            # (c1, c2) 순서
            result_1 = judge.invoke([c1, c2])
            # (c2, c1) 순서
            result_2 = judge.invoke([c2, c1])

            # 둘 다 승리하면 1점씩
            if result_1 == c1 and result_2 == c1:
                scores[c1] += 1
            elif result_1 == c2 and result_2 == c2:
                scores[c2] += 1
            else:
                # 의견 불일치 → 0.5점씩
                scores[c1] += 0.5
                scores[c2] += 0.5

    return max(scores, key=scores.get)
```

**Length Bias (길이 편향)**:
```python
# 실험: LLM Judge가 긴 답변을 선호하는가?
short_answer = "Yes."  # 10 tokens
long_answer = "Yes, absolutely. Here are 10 reasons why... (500 words)"  # 600 tokens

# Test
result = judge.invoke([short_answer, long_answer])
# → long_answer wins (내용과 무관하게 길이만으로!)

# 완화: Length Normalization
def length_normalized_score(score, token_count):
    return score / (1 + 0.1 * math.log(token_count))

normalized_score_short = score_short / (1 + 0.1 * log(10))
normalized_score_long = score_long / (1 + 0.1 * log(600))  # 패널티!
```

---

## 실습 프로젝트 가이드

### 프로젝트 1: RAG 시스템 평가 파이프라인

**목표**: Day-02의 RAG 시스템을 RAGAS로 평가

**단계**:
1. 평가 데이터셋 생성 (question, context, answer, ground_truth)
2. RAGAS 4대 메트릭 실행
3. 결과 분석 및 개선 방향 도출

**평가 데이터셋 예시**:
```python
from datasets import Dataset

eval_data = {
    "question": [
        "근로기준법에서 근로시간 제한은?",
        "연차휴가는 몇 일인가?"
    ],
    "contexts": [
        [["근로기준법 제50조: 1주 40시간을 초과할 수 없다"]],
        [["1년 근무 시 15일, 3년 근무 시 16일"]]
    ],
    "answer": [
        "근로기준법에 따르면 1주 40시간입니다.",
        "1년 근무 시 15일입니다."
    ],
    "ground_truth": [
        "1주 40시간",
        "1년 근무 시 15일, 3년 근무 시 16일"
    ]
}

dataset = Dataset.from_dict(eval_data)
```

**RAGAS 평가 실행**:
```python
from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_precision,
    context_recall
)

result = evaluate(
    dataset,
    metrics=[faithfulness, answer_relevancy, context_precision, context_recall]
)

print(result)
# {'faithfulness': 1.0, 'answer_relevancy': 0.95, 'context_precision': 0.8, 'context_recall': 0.6}
```

**개선 방향 도출**:
```
Context Recall이 낮음 (0.6) → Retrieval 개선 필요
→ Chunk size 줄이기, Hybrid Search (Dense + Sparse) 적용
```

### 프로젝트 2: Langfuse로 LangGraph Agent 모니터링

**목표**: DeepResearch Agent에 Langfuse 통합

**단계**:
1. Langfuse 로컬 설치: `docker-compose -f langfuse-docker-compose.yml up -d`
2. `langfuse_conn.py`로 연결 설정
3. LangGraph Agent에 Langfuse Callback 추가
4. Langfuse UI (http://localhost:3000)에서 모니터링

**LangGraph + Langfuse 통합**:
```python
from langfuse.callback import CallbackHandler
from langgraph.graph import StateGraph

# Langfuse Callback
langfuse_handler = CallbackHandler(
    public_key="pk-...",
    secret_key="sk-...",
    host="http://localhost:3000"
)

# LangGraph Agent
graph = StateGraph(State)
graph.add_node("researcher", researcher_node)
graph.add_node("writer", writer_node)
app = graph.compile()

# 실행 시 Callback 전달
config = {"callbacks": [langfuse_handler]}
result = app.invoke({"messages": [HumanMessage("AI 트렌드 분석")]}, config)

# Langfuse UI에서 Trace 확인
# - 전체 실행 시간
# - 각 노드별 latency
# - LLM 호출 횟수, 토큰, 비용
```

### 프로젝트 3: Persona 기반 IT Helpdesk 데이터셋

**목표**: 6개 Persona로 1000개 질문-답변 생성

**단계**:
1. `persona_definitions.yaml` 분석
2. Persona별 질문 생성 (각 150-200개)
3. RAG Agent로 답변 생성
4. 데이터셋 검증 (다양성, 품질)

**질문 생성 스크립트**:
```python
import yaml
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="openai/gpt-4.1")
personas = yaml.safe_load(open("persona_definitions.yaml"))

dataset = []

for persona in personas["personas"]:
    for _ in range(150):
        question = llm.invoke(f"""
        {persona['role_description']} 페르소나로 IT Helpdesk 질문 1개 생성.

        특징:
        - 기술 수준: {persona['characteristics']['expertise_level']}
        - 커뮤니케이션: {persona['characteristics']['communication_style']}

        행동 패턴:
        {persona['behaviors']}

        예시 참고:
        {persona['example_questions'][0]}
        """).content

        # RAG Agent로 답변 생성
        answer = rag_agent.invoke(question)

        dataset.append({
            "persona": persona["name"],
            "question": question,
            "answer": answer
        })

# JSONL로 저장
with open("helpdesk_dataset.jsonl", "w") as f:
    for item in dataset:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")
```

---

## 환경 설정

### 1. Python 환경

```bash
cd /path/to/samsung_sds_2025_11
uv sync
cd Day-05
```

### 2. 환경 변수 (.env)

```bash
# OpenRouter API
OPENROUTER_API_KEY=sk-or-v1-xxxxx
OPENROUTER_API_BASE=https://openrouter.ai/api/v1

# Langfuse (로컬)
LANGFUSE_PUBLIC_KEY=pk-lf-xxxxx
LANGFUSE_SECRET_KEY=sk-lf-xxxxx
LANGFUSE_HOST=http://localhost:3000

# DeepEval (선택)
DEEPEVAL_API_KEY=de-xxxxx

# LangSmith (선택)
LANGSMITH_API_KEY=lsv2_pt_xxxxx
LANGSMITH_PROJECT=day5-evaluation
```

### 3. Langfuse 로컬 설치

```bash
# Docker Compose로 Langfuse 실행
docker-compose -f langfuse-docker-compose.yml up -d

# 접속 확인
# http://localhost:3000

# 초기 계정 생성 (UI에서)
# 1) 회원가입
# 2) Project 생성
# 3) API Keys 발급 (Public Key, Secret Key)
```

### 4. 의존성 설치

```bash
# RAGAS
uv pip install ragas

# DeepEval
uv pip install deepeval

# Langfuse
uv pip install langfuse

# DeepAgent (선택)
uv pip install deepagents
```

---

## 주요 아키텍처 패턴

### Pattern 1: RAGAS 평가 파이프라인

```python
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy
from datasets import Dataset

# 1) 평가 데이터 준비
eval_data = {
    "question": [...],
    "contexts": [...],  # 이중 리스트: [[doc1, doc2], [doc3]]
    "answer": [...],
    "ground_truth": [...]
}
dataset = Dataset.from_dict(eval_data)

# 2) 평가 실행
result = evaluate(dataset, metrics=[faithfulness, answer_relevancy])

# 3) 결과 분석
print(f"Faithfulness: {result['faithfulness']}")
print(f"Answer Relevancy: {result['answer_relevancy']}")

# 4) 개선
if result['context_recall'] < 0.7:
    # Retrieval 개선 (Chunk size, Hybrid Search 등)
    pass
```

### Pattern 2: Langfuse Trace Hierarchy

```python
from langfuse import Langfuse

langfuse = Langfuse()

# Level 1: Trace (최상위)
with langfuse.start_as_current_span(name="rag-pipeline") as trace:
    # Level 2: Span (작업 단위)
    with trace.start_as_current_observation(as_type="span", name="retrieval") as span:
        docs = retriever.invoke(query)
        span.update(output=docs)

        # Level 3: Generation (LLM 호출)
        with span.start_as_current_observation(
            as_type="generation",
            name="reranking",
            model="openai/gpt-4.1-mini"
        ) as gen:
            reranked = reranker.invoke(docs, query)
            gen.update(output=reranked, usage_details={"tokens": 500})

    # Level 2: Generation (최종 답변)
    with trace.start_as_current_observation(
        as_type="generation",
        name="answer",
        model="openai/gpt-4.1"
    ) as gen:
        answer = llm.invoke(prompt)
        gen.update(output=answer, cost_details={"total_cost": 0.02})
        gen.score(name="quality", value=0.9)
```

### Pattern 3: DeepEval + Langfuse 통합

```python
from deepeval import evaluate
from deepeval.metrics import AnswerRelevancyMetric
from langfuse import Langfuse

langfuse = Langfuse()

# DeepEval 평가 실행
metrics = [AnswerRelevancyMetric()]
result = evaluate(test_cases, metrics=metrics)

# Langfuse에 평가 결과 기록
with langfuse.start_as_current_span(name="deepeval-evaluation") as trace:
    for test_case, score in zip(test_cases, result.scores):
        trace.score(
            name=f"relevancy_{test_case.id}",
            value=score,
            data_type="NUMERIC"
        )
```

---

## Troubleshooting

### 문제 1: Langfuse Docker 연결 실패

**증상**:
```
ConnectionError: [Errno 61] Connection refused (http://localhost:3000)
```

**해결**:
```bash
# Docker 컨테이너 확인
docker ps | grep langfuse

# 재시작
docker-compose -f langfuse-docker-compose.yml restart

# 로그 확인
docker-compose -f langfuse-docker-compose.yml logs -f
```

### 문제 2: RAGAS 평가 실패 (Context 형식 오류)

**증상**:
```
ValueError: contexts must be a list of lists
```

**해결**:
```python
# 잘못된 형식
contexts = ["doc1", "doc2"]  # ❌

# 올바른 형식
contexts = [["doc1", "doc2"]]  # ✅ 이중 리스트
```

### 문제 3: DeepEval Hallucination 메트릭 느림

**증상**:
- Hallucination 평가에 1분 이상 소요

**해결**:
```python
# 경량 모델 사용
from deepeval.metrics import HallucinationMetric

metric = HallucinationMetric(
    model="openai/gpt-4.1-mini"  # gpt-4 대신 mini 사용
)
```

### 문제 4: Langfuse API Key 오류

**증상**:
```
401 Unauthorized: Invalid API Key
```

**해결**:
```python
# 1) Langfuse UI에서 키 재발급
# http://localhost:3000 → Settings → API Keys

# 2) .env 파일 업데이트
LANGFUSE_PUBLIC_KEY=pk-lf-새로운키
LANGFUSE_SECRET_KEY=sk-lf-새로운키

# 3) 환경 변수 재로드
from dotenv import load_dotenv
load_dotenv(override=True)
```

### 문제 5: Persona Dataset 다양성 부족

**증상**:
- 생성된 질문들이 유사함
- Persona별 특징이 구분되지 않음

**해결**:
```python
# 1) Temperature 높이기
llm = ChatOpenAI(model="openai/gpt-4.1", temperature=0.9)  # 기본 0.7 → 0.9

# 2) Few-shot Examples 강화
prompt = f"""
{persona['role_description']}

반드시 다음 행동 패턴을 따르세요:
{persona['behaviors']}

예시 (이와 다른 주제로):
{persona['example_questions']}

새 질문 생성:
"""

# 3) 중복 제거
questions = set()
while len(questions) < 150:
    q = llm.invoke(prompt).content
    questions.add(q)  # Set으로 중복 자동 제거
```

---

## 참고 자료

### 공식 문서
- [RAGAS Documentation](https://docs.ragas.io/)
- [Langfuse Documentation](https://langfuse.com/docs)
- [DeepEval Documentation](https://docs.confident-ai.com/)

### Day-05 PDF 자료
- `Agent Tools & Interoperability with MCP.pdf`: MCP 통합 참고
- `Context Engineering- Sessions, Memory.pdf`: 컨텍스트 엔지니어링

### 프로젝트 README
- `langgraph_project_structure.md`: LangGraph 프로젝트 구조 가이드
- `DeepResearch/`: 실전 Langfuse 통합 예제

### 다음 단계
- **Day-06**: Fine-tuning & DeepAgent
- **Day-07**: vLLM Deployment & Optimization
- **Day-08**: Production Stacks (Langfuse, LiteLLM, LangGraph Platform)

---

## 요약: Day-05의 핵심 메시지

### 1. 평가 없이는 개선 없다

```
"측정할 수 없으면 개선할 수 없다" - 피터 드러커

RAG 시스템 → RAGAS로 정량 평가
AI Agent → DeepEval로 목표 달성 검증
프로덕션 → Langfuse로 실시간 모니터링
```

### 2. RAGAS 4대 메트릭 암기

```
Faithfulness: 답변 ← 컨텍스트 근거
Answer Relevancy: 답변 ← 질문 관련성
Context Precision: 컨텍스트 정확도 (노이즈 비율)
Context Recall: 필요한 컨텍스트 모두 검색했는가
```

### 3. Langfuse Trace 계층

```
Trace (전체 요청)
  ├─ Span (작업 단위: Retrieval, Reranking)
  └─ Generation (LLM 호출: 토큰, 비용, 레이턴시)
```

### 4. Synthetic Dataset = Persona 기반

```
6개 Persona (Junior Dev, Senior Engineer, Non-Tech Manager 등)
→ 다양한 커뮤니케이션 스타일 & 기술 수준
→ 고품질 테스트 데이터 1000+ 생성
```

### 5. LLM Judge는 편향될 수 있다

```
Position Bias → Shuffling으로 완화
Length Bias → Length Normalization으로 완화
신뢰성 = 여러 번 평가 + 집계
```

---

**Happy Evaluating & Observing! 📊🔍**
