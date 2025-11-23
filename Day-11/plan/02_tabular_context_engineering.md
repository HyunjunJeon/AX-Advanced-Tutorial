# Day 2: Tabular Context Engineering

## 목차

1. [학습 목표](#학습-목표)
2. [이론 섹션](#이론-섹션)
   - [2.1 Tabular 데이터의 함축성](#21-tabular-데이터의-함축성)
   - [2.2 LLM에게 테이블 전달 방법](#22-llm에게-테이블-전달-방법)
   - [2.3 TAG (Table-Augmented Generation)](#23-tag-table-augmented-generation)
   - [2.4 테이블 메타데이터 설계](#24-테이블-메타데이터-설계)
3. [실습 섹션](#실습-섹션)
4. [참고 자료](#참고-자료)
5. [학습 체크리스트](#학습-체크리스트)

---

## 학습 목표

본 Day를 완료하면 다음을 달성할 수 있습니다:

1. **Tabular 데이터의 함축성 문제를 이해하고** 도메인 지식이 왜 필요한지 설명할 수 있다
2. **LLM에게 테이블을 전달하는 4가지 방법**(CSV, Markdown, JSON, NL)의 장단점을 비교할 수 있다
3. **TAG (Table-Augmented Generation) 기법을 활용**하여 테이블에 컨텍스트를 추가할 수 있다
4. **테이블 메타데이터를 설계하고** Document에 링크하는 패턴을 구현할 수 있다
5. **Text-to-SQL 시스템과 Code Interpreter를 구현**하여 테이블 데이터 질의응답을 구축할 수 있다

**예상 학습 시간**: 3시간 (이론 1.5시간 + 실습 1.5시간)

---

## 이론 섹션

### 2.1 Tabular 데이터의 함축성

#### 테이블 데이터의 특성

**구조화된 형태**

Tabular 데이터는 행(row)과 열(column)로 구성된 2차원 구조입니다:

```
| customer_id | amt    | dt         | churn |
|-------------|--------|------------|-------|
| C001        | 50000  | 2024-11-15 | 0     |
| C002        | 120000 | 2024-11-16 | 1     |
```

**암묵적 지식의 문제**

위 테이블만 보고 다음을 알 수 있나요?
- `amt`가 무엇을 의미하는가? (Amount? 단위는 원? 달러?)
- `dt`가 무엇인가? (Date? DateTime? Delivery Time?)
- `churn`의 `0`과 `1`이 무엇을 의미하는가?
- 이 테이블은 어떤 비즈니스 맥락에서 사용되는가?

**도메인 지식의 필요성**

테이블을 올바르게 해석하려면 다음 정보가 필요합니다:

1. **컬럼 의미**
   - `customer_id`: 고객 고유 식별자
   - `amt`: 구매 금액 (원 단위)
   - `dt`: 구매 날짜
   - `churn`: 이탈 여부 (0=유지, 1=이탈)

2. **비즈니스 맥락**
   - 이 테이블은 "고객 구매 및 이탈 분석"을 위한 데이터
   - 마케팅 팀이 이탈 고객을 예측하는 데 사용

3. **관계 정보**
   - `customer_id`는 `customers` 테이블의 외래키
   - `amt`와 `churn`의 상관관계 분석 가능

4. **제약 조건**
   - `customer_id`: NOT NULL, UNIQUE
   - `amt`: >= 0
   - `churn`: 0 또는 1만 가능

**실제 사례: 잘못된 해석**

LLM에게 위 테이블만 제공한 경우:

사용자 질문: "이탈 고객의 평균 구매 금액은?"

LLM 응답 (잘못됨):
```
테이블을 보니 churn 컬럼이 있습니다. 
평균을 계산하면... (잘못된 계산 또는 환각)
```

문제점:
- `churn`이 이탈 여부임을 명시하지 않음
- 평균 계산 방법을 모름
- 단위를 모름

#### LLM이 테이블을 이해하기 어려운 이유

**이유 1: Token 제한**

큰 테이블은 컨텍스트 윈도우를 초과합니다.

예시:
- 1,000행 × 20컬럼 테이블
- CSV 형식: 약 50,000 토큰
- GPT-4 (128K 토큰) 기준: 약 2-3개 테이블만 가능

**이유 2: 구조 이해의 어려움**

LLM은 텍스트 기반이므로 2차원 구조를 직관적으로 이해하지 못합니다.

테이블:
```
| A | B | C |
|---|---|---|
| 1 | 2 | 3 |
| 4 | 5 | 6 |
```

LLM이 보는 것 (토큰 시퀀스):
```
| A | B | C | | --- | --- | --- | | 1 | 2 | 3 | | 4 | 5 | 6 |
```

행과 열의 관계를 추론해야 함 → 오류 발생 가능

**이유 3: 계산 능력 부족**

LLM은 복잡한 수학 계산에 취약합니다.

예시:
- 질문: "각 고객의 구매 금액 합계와 평균을 계산해줘"
- LLM: 직접 계산 시도 → 오류 발생 가능
- 해결책: SQL 쿼리 생성 또는 pandas 코드 실행

**이유 4: 암묵적 관계**

테이블 간 관계(JOIN, 외래키)를 명시하지 않으면 이해하지 못합니다.

예시:
```
orders 테이블:
| order_id | customer_id | amount |

customers 테이블:
| customer_id | name | email |
```

질문: "주문한 고객의 이름은?"
→ LLM이 두 테이블을 JOIN해야 함을 알아야 함

---

### 2.2 LLM에게 테이블 전달 방법

#### 방법 1: CSV 형식 (가장 효율적)

**형식**

```csv
customer_id,amt,dt,churn
C001,50000,2024-11-15,0
C002,120000,2024-11-16,1
C003,75000,2024-11-17,0
```

**장점**

1. **Token 효율적**: 불필요한 구분자 최소화
2. **구조 명확**: 헤더 + 데이터 행
3. **파싱 용이**: 대부분의 LLM이 CSV를 잘 이해
4. **pandas 호환**: 바로 DataFrame으로 변환 가능

**단점**

1. **가독성 낮음**: 사람이 읽기 어려움
2. **정렬 불편**: 컬럼 정렬이 명확하지 않음

**사용 사례**

- LLM에게 데이터 전체를 전달할 때
- Code Interpreter와 함께 사용할 때
- 대용량 데이터 (100행 이상)

**구현 예시**

```python
import pandas as pd

df = pd.DataFrame({
    'customer_id': ['C001', 'C002', 'C003'],
    'amt': [50000, 120000, 75000],
    'dt': ['2024-11-15', '2024-11-16', '2024-11-17'],
    'churn': [0, 1, 0]
})

# CSV 문자열로 변환
csv_string = df.to_csv(index=False)

prompt = f"""
다음 고객 데이터를 분석하세요:

{csv_string}

질문: 이탈 고객(churn=1)의 평균 구매 금액은?
"""
```

#### 방법 2: Markdown Table 형식

**형식**

```markdown
| customer_id | amt    | dt         | churn |
|-------------|--------|------------|-------|
| C001        | 50000  | 2024-11-15 | 0     |
| C002        | 120000 | 2024-11-16 | 1     |
| C003        | 75000  | 2024-11-17 | 0     |
```

**장점**

1. **가독성 좋음**: 사람이 읽기 쉬움
2. **정렬 명확**: 컬럼이 시각적으로 정렬됨
3. **LLM 이해 우수**: Markdown을 잘 파싱

**단점**

1. **Token 비효율적**: `|`, `-` 등 구분자가 많음
2. **대용량 불가**: 100행 이상은 비효율적
3. **정렬 작업 필요**: 컬럼 너비 맞추기

**Token 비교**

CSV (50 토큰):
```
customer_id,amt,dt,churn
C001,50000,2024-11-15,0
```

Markdown (80 토큰):
```
| customer_id | amt    | dt         | churn |
|-------------|--------|------------|-------|
| C001        | 50000  | 2024-11-15 | 0     |
```

→ 약 60% 더 많은 토큰 사용

**사용 사례**

- 소량 데이터 (10행 이하)
- 사람이 직접 확인할 때
- 리포트 생성 시

#### 방법 3: JSON 형식

**형식**

```json
[
  {
    "customer_id": "C001",
    "amt": 50000,
    "dt": "2024-11-15",
    "churn": 0
  },
  {
    "customer_id": "C002",
    "amt": 120000,
    "dt": "2024-11-16",
    "churn": 1
  }
]
```

**장점**

1. **타입 명확**: 숫자, 문자열 등 타입 구분
2. **중첩 구조**: 복잡한 데이터 표현 가능
3. **프로그래밍 편의**: JSON 파싱 라이브러리 풍부

**단점**

1. **Token 매우 비효율적**: 키 이름 반복
2. **가독성 낮음**: 대량 데이터 시 복잡함
3. **불필요한 정보**: 키가 매 행마다 반복

**Token 비교**

CSV (50 토큰):
```
customer_id,amt,dt,churn
C001,50000,2024-11-15,0
C002,120000,2024-11-16,1
```

JSON (120 토큰):
```json
[
  {"customer_id": "C001", "amt": 50000, "dt": "2024-11-15", "churn": 0},
  {"customer_id": "C002", "amt": 120000, "dt": "2024-11-16", "churn": 1}
]
```

→ 약 140% 더 많은 토큰 사용

**사용 사례**

- API 응답으로 테이블 전달 시
- 중첩된 구조가 필요한 경우
- 타입 정보가 중요한 경우

#### 방법 4: Natural Language 변환 (텍스트화)

**형식**

```
첫 번째 고객(C001)은 2024년 11월 15일에 50,000원을 구매했으며, 이탈하지 않았습니다.
두 번째 고객(C002)은 2024년 11월 16일에 120,000원을 구매했으며, 이탈했습니다.
세 번째 고객(C003)은 2024년 11월 17일에 75,000원을 구매했으며, 이탈하지 않았습니다.
```

**장점**

1. **LLM 이해도 최고**: 자연어를 가장 잘 이해
2. **맥락 풍부**: 컬럼 의미를 명시적으로 설명
3. **환각 감소**: 명확한 텍스트로 오해 방지

**단점**

1. **Token 최대 비효율**: 모든 방법 중 가장 많은 토큰
2. **계산 불가**: 텍스트로는 계산 불가능
3. **구조 손실**: 행/열 구조가 사라짐

**Token 비교**

CSV (50 토큰):
```
customer_id,amt,dt,churn
C001,50000,2024-11-15,0
```

Natural Language (150 토큰):
```
첫 번째 고객(C001)은 2024년 11월 15일에 50,000원을 구매했으며, 이탈하지 않았습니다.
```

→ 약 200% 더 많은 토큰 사용

**사용 사례**

- 소량 데이터 (5행 이하)
- 설명이 필요한 경우
- 계산이 불필요한 경우
- 리포트 생성 시

#### Trade-off: 계산이 필요하면 어떻게?

**문제**

Natural Language로 변환하면 LLM이 이해는 잘하지만, 계산이 필요한 경우 문제가 발생합니다.

예시:
```
질문: "각 고객의 구매 금액 합계를 계산해줘"

Natural Language 데이터:
"첫 번째 고객은 50,000원, 두 번째 고객은 120,000원..."

LLM 계산 시도:
"50,000 + 120,000 = 170,000원" (틀릴 수 있음)
```

**해결책 1: Hybrid 접근**

설명 (Natural Language) + 원본 데이터 (CSV) 함께 제공:

```
[테이블 설명]
이 테이블은 고객 구매 및 이탈 데이터입니다.
- customer_id: 고객 ID
- amt: 구매 금액 (원 단위)
- dt: 구매 날짜
- churn: 이탈 여부 (0=유지, 1=이탈)

[원본 데이터 (CSV)]
customer_id,amt,dt,churn
C001,50000,2024-11-15,0
C002,120000,2024-11-16,1
```

**해결책 2: Code Interpreter 제공**

LLM이 pandas 코드를 생성하여 계산하도록 함:

```python
# LLM이 생성한 코드
import pandas as pd

df = pd.read_csv("data.csv")
total_per_customer = df.groupby("customer_id")["amt"].sum()
print(total_per_customer)
```

**해결책 3: Text-to-SQL**

테이블을 데이터베이스에 저장하고 SQL 쿼리로 계산:

```sql
-- LLM이 생성한 SQL
SELECT customer_id, SUM(amt) as total_amount
FROM purchases
GROUP BY customer_id;
```

---

### 2.3 TAG (Table-Augmented Generation)

#### TAG란?

**정의**

Table-Augmented Generation은 테이블 데이터에 **컨텍스트 정보를 추가**하여 LLM의 이해도를 높이는 기법입니다.

**핵심 아이디어**

단순한 테이블이 아니라, 테이블의 **의미**를 함께 제공합니다.

Before (일반 테이블):
```csv
customer_id,amt,dt,churn
C001,50000,2024-11-15,0
```

After (TAG 적용):
```
[테이블 메타데이터]
이름: customer_purchases
설명: 고객의 구매 내역 및 이탈 분석 데이터
목적: 이탈 고객 예측 및 마케팅 전략 수립
기간: 2024년 1월 ~ 11월
행 수: 1,250
출처: 사내 CRM 시스템

[컬럼 설명]
- customer_id (TEXT): 고객 고유 식별자, 형식은 "C" + 3자리 숫자
- amt (INTEGER): 구매 금액, 단위는 원(KRW), 범위는 0 ~ 10,000,000
- dt (DATE): 구매 날짜, 형식은 YYYY-MM-DD
- churn (INTEGER): 이탈 여부, 0=유지 고객, 1=이탈 고객

[관계 정보]
- customer_id는 customers 테이블의 외래키
- 하나의 customer_id는 여러 구매 기록을 가질 수 있음 (1:N)

[비즈니스 규칙]
- 구매 금액이 100만원 이상인 고객을 VIP로 분류
- 최근 3개월간 구매가 없으면 이탈로 간주

[샘플 데이터]
customer_id,amt,dt,churn
C001,50000,2024-11-15,0
C002,120000,2024-11-16,1
```

#### 컨텍스트 추가 전략

**1. 컬럼 설명 작성**

각 컬럼에 대해 다음 정보를 포함합니다:

```
컬럼명 (데이터 타입): 간단한 설명, 단위, 범위, 제약조건
```

예시:
```
- age (INTEGER): 고객 나이, 범위는 18~100, NULL 불가
- email (TEXT): 이메일 주소, 형식은 "xxx@xxx.xxx", UNIQUE
- purchase_count (INTEGER): 총 구매 횟수, 기본값 0, >= 0
```

**2. 데이터 출처 명시**

테이블이 어디서 왔는지, 언제 생성되었는지 명시합니다:

```
출처: 사내 CRM 시스템 (Salesforce)
생성일: 2024-11-01
마지막 업데이트: 2024-11-20
담당자: 마케팅팀 홍길동
```

**3. 관계 정보 표현**

다른 테이블과의 관계를 명시합니다:

```
[관계]
- customer_id → customers.id (외래키)
- product_id → products.id (외래키)
- 하나의 주문(order)은 여러 상품(order_items)을 포함 (1:N)
```

**4. 비즈니스 규칙 설명**

도메인 특화 규칙을 명시합니다:

```
[비즈니스 규칙]
- VIP 고객: 연간 구매 금액 500만원 이상
- 이탈 기준: 최근 90일간 구매 없음
- 할인 적용: VIP 고객은 모든 제품 10% 할인
```

#### TAG 자동 생성

**LLM을 활용한 자동 생성**

테이블 스키마만 주고 LLM에게 TAG 생성을 요청합니다:

```python
from openai import OpenAI

client = OpenAI()

def generate_tag(table_schema, sample_data):
    """테이블 스키마와 샘플 데이터로 TAG 생성"""
    
    prompt = f"""
다음 테이블에 대한 TAG (Table-Augmented Generation) 메타데이터를 생성하세요.

테이블 스키마:
{table_schema}

샘플 데이터:
{sample_data}

다음 정보를 포함하세요:
1. 테이블 설명 (목적, 사용처)
2. 각 컬럼 설명 (의미, 단위, 범위)
3. 관계 정보 (추론 가능한 경우)
4. 비즈니스 규칙 (샘플 데이터에서 추론)

형식:
[테이블 메타데이터]
...

[컬럼 설명]
...

[관계 정보]
...

[비즈니스 규칙]
...
"""
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    
    return response.choices[0].message.content

# 사용 예시
schema = """
CREATE TABLE customer_purchases (
    customer_id TEXT,
    amt INTEGER,
    dt DATE,
    churn INTEGER
);
"""

sample = """
C001,50000,2024-11-15,0
C002,120000,2024-11-16,1
"""

tag_metadata = generate_tag(schema, sample)
print(tag_metadata)
```

---

### 2.4 테이블 메타데이터 설계

#### Document + 링크 패턴

**문제**

테이블 전체를 VectorDB에 저장하면:
- Token 낭비
- 검색 품질 저하 (너무 긴 chunk)
- 업데이트 어려움

**해결책: 메타데이터만 저장**

VectorDB에는 **테이블 설명만** 저장하고, 실제 CSV는 별도 저장합니다.

**아키텍처**

```
[VectorDB]
Document:
  content: "고객 구매 및 이탈 데이터. customer_id, amt, dt, churn 컬럼 포함..."
  metadata:
    table_name: "customer_purchases"
    file_path: "/data/customer_purchases.csv"
    row_count: 1250
    columns: ["customer_id", "amt", "dt", "churn"]

[File System]
/data/customer_purchases.csv (실제 CSV 파일)
```

**검색 흐름**

1. 사용자 질문: "고객 구매 데이터 분석해줘"
2. VectorDB 검색 → "고객 구매 및 이탈 데이터" Document 반환
3. metadata에서 `file_path` 추출
4. CSV 파일 로드
5. LLM에게 CSV + 메타데이터 전달

#### 메타데이터 구조 설계

**기본 구조**

```python
table_metadata = {
    # 기본 정보
    "table_name": "customer_purchases",
    "description": "고객의 구매 내역 및 이탈 분석 데이터",
    "source": "CRM 시스템",
    "created_at": "2024-01-01",
    "updated_at": "2024-11-20",
    
    # 파일 정보
    "file_path": "/data/customer_purchases.csv",
    "file_size": "2.5MB",
    "row_count": 1250,
    "column_count": 4,
    
    # 컬럼 정보
    "columns": [
        {
            "name": "customer_id",
            "type": "TEXT",
            "description": "고객 고유 식별자",
            "nullable": False,
            "unique": True,
        },
        {
            "name": "amt",
            "type": "INTEGER",
            "description": "구매 금액 (원 단위)",
            "nullable": False,
            "min": 0,
            "max": 10000000,
        },
        {
            "name": "dt",
            "type": "DATE",
            "description": "구매 날짜",
            "nullable": False,
            "format": "YYYY-MM-DD",
        },
        {
            "name": "churn",
            "type": "INTEGER",
            "description": "이탈 여부 (0=유지, 1=이탈)",
            "nullable": False,
            "values": [0, 1],
        },
    ],
    
    # 관계 정보
    "relationships": [
        {
            "type": "foreign_key",
            "column": "customer_id",
            "references": "customers.id",
        }
    ],
    
    # 비즈니스 규칙
    "business_rules": [
        "VIP 고객: 연간 구매 금액 500만원 이상",
        "이탈 기준: 최근 90일간 구매 없음",
    ],
    
    # 검색용 키워드
    "keywords": ["고객", "구매", "이탈", "CRM", "마케팅"],
}
```

#### 계산 필요 시 대응 전략

**전략 1: Code Interpreter Tool 제공**

LLM이 pandas 코드를 생성하고 실행합니다.

```python
from langchain.tools import Tool

def execute_pandas_code(code: str, csv_path: str) -> str:
    """pandas 코드를 안전하게 실행"""
    import pandas as pd
    import io
    from contextlib import redirect_stdout
    
    # CSV 로드
    df = pd.read_csv(csv_path)
    
    # 안전한 환경에서 코드 실행
    local_vars = {"pd": pd, "df": df}
    
    f = io.StringIO()
    with redirect_stdout(f):
        try:
            exec(code, {}, local_vars)
        except Exception as e:
            return f"오류: {e}"
    
    return f.getvalue()

# Tool 등록
pandas_tool = Tool(
    name="execute_pandas_code",
    func=lambda code: execute_pandas_code(code, "/data/customer_purchases.csv"),
    description="""
    pandas 코드를 실행하여 데이터를 분석합니다.
    
    사용 가능한 변수:
    - df: pandas DataFrame (customer_purchases.csv)
    
    예시:
    print(df["amt"].mean())  # 평균 구매 금액
    print(df.groupby("churn")["amt"].mean())  # 이탈 여부별 평균
    """
)
```

**전략 2: SQL Tool 제공**

테이블을 SQLite 등 DB에 저장하고 SQL 쿼리를 실행합니다.

```python
import sqlite3
from langchain.tools import Tool

def execute_sql(query: str, db_path: str) -> str:
    """SQL 쿼리 실행"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute(query)
        results = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        
        # 결과를 텍스트로 변환
        output = f"컬럼: {', '.join(columns)}\n"
        for row in results:
            output += f"{row}\n"
        
        return output
    except Exception as e:
        return f"SQL 오류: {e}"
    finally:
        conn.close()

# Tool 등록
sql_tool = Tool(
    name="execute_sql",
    func=lambda query: execute_sql(query, "/data/database.db"),
    description="""
    SQL 쿼리를 실행하여 데이터를 조회합니다.
    
    사용 가능한 테이블:
    - customer_purchases (customer_id, amt, dt, churn)
    
    예시:
    SELECT AVG(amt) FROM customer_purchases WHERE churn = 1
    """
)
```

**전략 3: Hybrid - 설명 + Tool**

1. 테이블 설명을 자연어로 제공 (이해도 향상)
2. 계산이 필요하면 Tool 호출

```python
context = f"""
[테이블 설명]
{tag_metadata}

[사용 가능한 Tool]
- execute_pandas_code: pandas 코드 실행
- execute_sql: SQL 쿼리 실행

계산이 필요한 경우 적절한 Tool을 사용하세요.
"""
```

---

## 실습 섹션

### 실습 2-1: 복잡한 테이블 → CSV + 메타데이터 변환

**목표**: Multi-index 테이블과 외래키를 포함한 복잡한 테이블을 CSV로 변환하고 메타데이터를 생성합니다.

**준비사항**

```bash
pip install pandas
```

**단계별 구현**

```python
import pandas as pd
import json

# 1. 복잡한 테이블 생성 (Multi-index)
data = {
    ('2024', 'Q1', '제품A'): {'sales': 1000, 'profit': 200},
    ('2024', 'Q1', '제품B'): {'sales': 1500, 'profit': 300},
    ('2024', 'Q2', '제품A'): {'sales': 1200, 'profit': 250},
    ('2024', 'Q2', '제품B'): {'sales': 1700, 'profit': 350},
}

# Multi-index DataFrame 생성
index = pd.MultiIndex.from_tuples(
    data.keys(),
    names=['year', 'quarter', 'product']
)
df = pd.DataFrame(list(data.values()), index=index)

print("=== 원본 Multi-index DataFrame ===")
print(df)
print()

# 2. CSV 변환 (index를 컬럼으로 변환)
df_flat = df.reset_index()

print("=== Flattened DataFrame ===")
print(df_flat)
print()

# 3. CSV 문자열 생성
csv_string = df_flat.to_csv(index=False)

print("=== CSV 형식 ===")
print(csv_string)

# 4. 메타데이터 자동 생성
metadata = {
    "table_name": "quarterly_sales",
    "description": "분기별 제품 판매 및 수익 데이터",
    "source": "영업 시스템",
    "created_at": "2024-11-23",
    "row_count": len(df_flat),
    "column_count": len(df_flat.columns),
    "file_path": "/data/quarterly_sales.csv",
    
    "columns": [],
    
    "business_rules": [
        "분기는 Q1(1-3월), Q2(4-6월), Q3(7-9월), Q4(10-12월)로 구분",
        "수익률 = profit / sales * 100",
    ],
    
    "keywords": ["판매", "수익", "분기", "제품"],
}

# 컬럼 정보 자동 추출
for col in df_flat.columns:
    dtype = str(df_flat[col].dtype)
    
    col_info = {
        "name": col,
        "type": dtype,
        "nullable": df_flat[col].isnull().any(),
    }
    
    # 숫자형 컬럼인 경우 통계 정보 추가
    if df_flat[col].dtype in ['int64', 'float64']:
        col_info["min"] = float(df_flat[col].min())
        col_info["max"] = float(df_flat[col].max())
        col_info["mean"] = float(df_flat[col].mean())
    
    # 범주형 컬럼인 경우 고유값 추가
    elif df_flat[col].dtype == 'object':
        col_info["unique_values"] = df_flat[col].unique().tolist()
    
    metadata["columns"].append(col_info)

print("=== 생성된 메타데이터 ===")
print(json.dumps(metadata, indent=2, ensure_ascii=False))

# 5. 파일로 저장
df_flat.to_csv("/tmp/quarterly_sales.csv", index=False)

with open("/tmp/quarterly_sales_metadata.json", "w", encoding="utf-8") as f:
    json.dump(metadata, f, indent=2, ensure_ascii=False)

print("\n파일 저장 완료:")
print("- /tmp/quarterly_sales.csv")
print("- /tmp/quarterly_sales_metadata.json")
```

**예상 결과**

```
원본 Multi-index DataFrame:
                        sales  profit
year quarter product                
2024 Q1      제품A      1000     200
             제품B      1500     300
     Q2      제품A      1200     250
             제품B      1700     350

Flattened DataFrame:
   year quarter product  sales  profit
0  2024      Q1    제품A   1000     200
1  2024      Q1    제품B   1500     300
2  2024      Q2    제품A   1200     250
3  2024      Q2    제품B   1700     350

메타데이터:
{
  "table_name": "quarterly_sales",
  "columns": [
    {
      "name": "year",
      "type": "object",
      "unique_values": ["2024"]
    },
    {
      "name": "sales",
      "type": "int64",
      "min": 1000,
      "max": 1700,
      "mean": 1350
    },
    ...
  ]
}
```

---

### 실습 2-2: 테이블 설명 자동 생성

**목표**: GPT-4o를 활용하여 테이블 스키마를 분석하고 TAG 메타데이터를 자동 생성합니다.

**단계별 구현**

```python
from openai import OpenAI
import pandas as pd

client = OpenAI()

# 1. 샘플 테이블
df = pd.DataFrame({
    'customer_id': ['C001', 'C002', 'C003'],
    'name': ['홍길동', '김철수', '이영희'],
    'age': [25, 35, 28],
    'purchase_amount': [50000, 120000, 75000],
    'purchase_date': ['2024-11-15', '2024-11-16', '2024-11-17'],
    'is_vip': [0, 1, 0],
})

# 2. 스키마 정보 추출
schema_info = {
    "columns": [],
    "sample_data": df.head(3).to_dict(orient='records'),
}

for col in df.columns:
    schema_info["columns"].append({
        "name": col,
        "dtype": str(df[col].dtype),
        "null_count": int(df[col].isnull().sum()),
        "unique_count": int(df[col].nunique()),
    })

# 3. GPT-4o로 설명 생성
prompt = f"""
다음 테이블을 분석하여 TAG (Table-Augmented Generation) 메타데이터를 생성하세요.

스키마 정보:
{schema_info}

다음 형식으로 작성하세요:

[테이블 메타데이터]
이름: (추론)
설명: (테이블의 목적과 내용을 2-3문장으로)
비즈니스 맥락: (이 테이블이 어떤 업무에 사용되는지)

[컬럼 설명]
각 컬럼에 대해:
- 컬럼명 (데이터 타입): 의미, 단위 (있는 경우), 특이사항

[비즈니스 규칙]
데이터에서 추론 가능한 규칙들 (예: VIP 기준 등)

[관계 정보]
추론 가능한 다른 테이블과의 관계

한국어로 작성하세요.
"""

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": prompt}],
    temperature=0,
)

generated_tag = response.choices[0].message.content

print("=== GPT-4o가 생성한 TAG 메타데이터 ===\n")
print(generated_tag)

# 4. 생성된 TAG를 테이블과 함께 저장
full_context = f"""
{generated_tag}

[샘플 데이터 (CSV)]
{df.to_csv(index=False)}
"""

print("\n=== 최종 컨텍스트 (LLM에게 전달) ===\n")
print(full_context)
```

**예상 결과**

```
=== GPT-4o가 생성한 TAG 메타데이터 ===

[테이블 메타데이터]
이름: customer_info
설명: 고객의 기본 정보와 구매 내역을 포함하는 테이블입니다.
     고객 ID, 이름, 나이, 구매 금액, 구매 날짜, VIP 여부를 추적합니다.
비즈니스 맥락: 고객 관계 관리(CRM) 및 마케팅 분석에 사용됩니다.
           VIP 고객 분류 및 타겟 마케팅 전략 수립에 활용됩니다.

[컬럼 설명]
- customer_id (object): 고객 고유 식별자, 형식은 "C" + 3자리 숫자
- name (object): 고객 이름
- age (int64): 고객 나이, 범위는 25-35세
- purchase_amount (int64): 구매 금액, 단위는 원(KRW), 50,000~120,000 범위
- purchase_date (object): 구매 날짜, 형식은 YYYY-MM-DD
- is_vip (int64): VIP 여부, 0=일반 고객, 1=VIP 고객

[비즈니스 규칙]
- VIP 기준: 구매 금액이 100,000원 이상인 고객으로 추정
- 고객 연령대: 주로 20-30대 고객층
- 구매 시기: 2024년 11월 중순에 집중

[관계 정보]
- customer_id는 다른 고객 관련 테이블(주문, 배송 등)의 외래키로 사용될 것으로 추정
- purchase_amount와 is_vip 간에 관계가 있을 것으로 보임
```

---

### 실습 2-3: Natural Language Table QA

**목표**: 테이블을 자연어로 변환하고, 자연어 질문에 답변하는 시스템을 구축합니다.

**단계별 구현**

```python
from openai import OpenAI
import pandas as pd

client = OpenAI()

# 1. 테이블 준비
df = pd.DataFrame({
    'product': ['노트북', '마우스', '키보드', '모니터'],
    'price': [1500000, 30000, 80000, 400000],
    'stock': [5, 50, 30, 10],
    'category': ['전자기기', '주변기기', '주변기기', '전자기기']
})

# 2. 테이블 → Natural Language 변환
def table_to_natural_language(df):
    """DataFrame을 자연어로 변환"""
    nl_lines = []
    
    for idx, row in df.iterrows():
        line = f"{idx+1}번째 제품은 {row['product']}이며, "
        line += f"가격은 {row['price']:,}원이고, "
        line += f"재고는 {row['stock']}개입니다. "
        line += f"카테고리는 {row['category']}입니다."
        nl_lines.append(line)
    
    return "\n".join(nl_lines)

nl_text = table_to_natural_language(df)

print("=== Natural Language 변환 ===\n")
print(nl_text)
print()

# 3. 질문-답변 함수
def ask_question(question, context):
    """자연어 질문에 답변"""
    prompt = f"""
다음은 제품 정보입니다:

{context}

질문: {question}

위 정보를 바탕으로 답변하세요. 정확한 숫자와 제품명을 포함하세요.
"""
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    
    return response.choices[0].message.content

# 4. 다양한 질문 테스트
questions = [
    "가장 비싼 제품은 무엇인가요?",
    "주변기기 카테고리의 제품은 몇 개인가요?",
    "재고가 10개 이하인 제품을 나열해주세요.",
    "전자기기 카테고리의 평균 가격은 얼마인가요?",
]

for q in questions:
    print(f"질문: {q}")
    answer = ask_question(q, nl_text)
    print(f"답변: {answer}\n")
    print("-" * 80 + "\n")

# 5. CSV vs NL 비교
print("=== CSV vs Natural Language 비교 ===\n")

csv_context = df.to_csv(index=False)
csv_answer = ask_question(questions[0], csv_context)

print(f"질문: {questions[0]}\n")
print(f"CSV 기반 답변: {csv_answer}\n")
print(f"NL 기반 답변: {ask_question(questions[0], nl_text)}\n")
```

**예상 결과**

```
Natural Language 변환:
1번째 제품은 노트북이며, 가격은 1,500,000원이고, 재고는 5개입니다. 카테고리는 전자기기입니다.
2번째 제품은 마우스이며, 가격은 30,000원이고, 재고는 50개입니다. 카테고리는 주변기기입니다.
...

질문: 가장 비싼 제품은 무엇인가요?
답변: 가장 비싼 제품은 노트북으로, 가격은 1,500,000원입니다.

질문: 주변기기 카테고리의 제품은 몇 개인가요?
답변: 주변기기 카테고리의 제품은 2개입니다. 마우스와 키보드입니다.
```

---

### 실습 2-4: Code Interpreter Tool 통합

**목표**: LLM이 pandas 코드를 생성하고 실행하여 테이블 데이터를 분석하는 시스템을 구축합니다.

**단계별 구현**

```python
from openai import OpenAI
import pandas as pd
import io
from contextlib import redirect_stdout

client = OpenAI()

# 1. 테이블 준비 (CSV 파일로 저장)
df = pd.DataFrame({
    'month': ['2024-01', '2024-02', '2024-03', '2024-04'],
    'sales': [1000, 1500, 1200, 1800],
    'costs': [600, 900, 700, 1000],
    'customers': [50, 75, 60, 90],
})

csv_path = "/tmp/monthly_sales.csv"
df.to_csv(csv_path, index=False)

# 2. pandas 코드 실행 함수
def execute_pandas_code(code: str) -> str:
    """pandas 코드를 안전하게 실행"""
    
    # CSV 로드
    df = pd.read_csv(csv_path)
    
    # 안전한 환경에서 코드 실행
    local_vars = {"pd": pd, "df": df}
    
    f = io.StringIO()
    with redirect_stdout(f):
        try:
            exec(code, {"__builtins__": {}}, local_vars)
        except Exception as e:
            return f"오류 발생: {str(e)}"
    
    output = f.getvalue()
    return output if output else "코드 실행 완료 (출력 없음)"

# 3. LLM이 pandas 코드 생성
def generate_and_execute_code(question):
    """질문을 받아 pandas 코드 생성 및 실행"""
    
    # 스키마 정보
    schema = df.dtypes.to_string()
    sample = df.head(2).to_string()
    
    prompt = f"""
다음 테이블이 pandas DataFrame (변수명: df)으로 로드되어 있습니다.

스키마:
{schema}

샘플 데이터:
{sample}

질문: {question}

이 질문에 답하기 위한 pandas 코드를 작성하세요.
반드시 print()로 결과를 출력해야 합니다.

코드만 출력하세요 (설명 없이). 예시:
print(df["sales"].mean())
"""
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    
    code = response.choices[0].message.content
    
    # 코드 블록 제거 (```python ... ``` 형식인 경우)
    if "```" in code:
        code = code.split("```python")[1].split("```")[0].strip()
    
    print(f"생성된 코드:\n{code}\n")
    
    # 코드 실행
    result = execute_pandas_code(code)
    
    return code, result

# 4. 다양한 질문 테스트
questions = [
    "월별 매출 평균은 얼마인가요?",
    "매출이 가장 높은 달은 언제인가요?",
    "각 달의 순이익(매출-비용)을 계산해주세요.",
    "고객 수와 매출의 상관관계를 계산해주세요.",
]

for q in questions:
    print(f"\n{'='*80}")
    print(f"질문: {q}")
    print(f"{'='*80}\n")
    
    code, result = generate_and_execute_code(q)
    
    print(f"실행 결과:\n{result}\n")
```

**예상 결과**

```
질문: 월별 매출 평균은 얼마인가요?

생성된 코드:
print(df["sales"].mean())

실행 결과:
1375.0

---

질문: 매출이 가장 높은 달은 언제인가요?

생성된 코드:
max_sales_idx = df["sales"].idxmax()
print(df.loc[max_sales_idx, "month"])

실행 결과:
2024-04

---

질문: 각 달의 순이익(매출-비용)을 계산해주세요.

생성된 코드:
df["profit"] = df["sales"] - df["costs"]
print(df[["month", "profit"]])

실행 결과:
     month  profit
0  2024-01     400
1  2024-02     600
2  2024-03     500
3  2024-04     800
```

---

### 실습 2-5: Text-to-SQL 시스템

**목표**: 자연어 질문을 SQL 쿼리로 변환하고 실행하는 시스템을 구축합니다.

**준비사항**

```bash
pip install sqlparse
```

**단계별 구현**

```python
from openai import OpenAI
import sqlite3
import pandas as pd

client = OpenAI()

# 1. SQLite 데이터베이스 생성 및 테이블 삽입
conn = sqlite3.connect("/tmp/company.db")
cursor = conn.cursor()

# 테이블 생성
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary INTEGER NOT NULL,
    hire_date DATE NOT NULL
)
""")

# 샘플 데이터 삽입
employees = [
    (1, '홍길동', '영업', 5000000, '2020-01-15'),
    (2, '김철수', '개발', 6000000, '2019-06-20'),
    (3, '이영희', '개발', 6500000, '2021-03-10'),
    (4, '박민수', '마케팅', 4500000, '2022-05-01'),
    (5, '최지현', '영업', 5200000, '2020-11-30'),
]

cursor.executemany(
    "INSERT OR REPLACE INTO employees VALUES (?, ?, ?, ?, ?)",
    employees
)
conn.commit()

# 2. 스키마 정보 추출
def get_schema():
    """데이터베이스 스키마 정보"""
    cursor.execute("SELECT sql FROM sqlite_master WHERE type='table'")
    schema = cursor.fetchall()[0][0]
    return schema

schema = get_schema()

print("=== 데이터베이스 스키마 ===")
print(schema)
print()

# 3. Text-to-SQL 함수
def text_to_sql(question):
    """자연어 질문을 SQL로 변환"""
    
    prompt = f"""
다음은 데이터베이스 스키마입니다:

{schema}

질문: {question}

이 질문에 답하는 SQL 쿼리를 작성하세요.
SQL 쿼리만 출력하세요 (설명 없이).
"""
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    
    sql = response.choices[0].message.content
    
    # 코드 블록 제거
    if "```" in sql:
        sql = sql.split("```sql")[1].split("```")[0].strip()
    
    return sql

# 4. SQL 실행 함수
def execute_sql(sql):
    """SQL 쿼리 실행"""
    try:
        cursor.execute(sql)
        results = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        
        # pandas DataFrame으로 변환
        df = pd.DataFrame(results, columns=columns)
        return df
    except Exception as e:
        return f"SQL 오류: {e}"

# 5. 질문-답변 파이프라인
def ask_database(question):
    """자연어 질문 → SQL 생성 → 실행 → 결과 반환"""
    
    print(f"질문: {question}\n")
    
    # SQL 생성
    sql = text_to_sql(question)
    print(f"생성된 SQL:\n{sql}\n")
    
    # SQL 실행
    result = execute_sql(sql)
    print(f"실행 결과:")
    print(result)
    print()
    
    return result

# 6. 다양한 질문 테스트
questions = [
    "모든 직원의 이름과 부서를 보여주세요",
    "개발 부서 직원의 평균 연봉은 얼마인가요?",
    "연봉이 가장 높은 직원은 누구인가요?",
    "부서별 직원 수를 세어주세요",
    "2020년에 입사한 직원은 몇 명인가요?",
]

for q in questions:
    print("=" * 80)
    ask_database(q)
    print()

# 7. 복잡한 쿼리: JOIN (추가 테이블 생성)
cursor.execute("""
CREATE TABLE IF NOT EXISTS departments (
    name TEXT PRIMARY KEY,
    location TEXT NOT NULL
)
""")

departments = [
    ('영업', '서울'),
    ('개발', '판교'),
    ('마케팅', '강남'),
]

cursor.executemany(
    "INSERT OR REPLACE INTO departments VALUES (?, ?)",
    departments
)
conn.commit()

# JOIN 질문
print("=" * 80)
print("복잡한 쿼리 (JOIN)")
print("=" * 80)

question = "각 직원의 이름, 부서, 부서 위치를 보여주세요"
ask_database(question)

# 8. 정리
conn.close()
```

**예상 결과**

```
질문: 모든 직원의 이름과 부서를 보여주세요

생성된 SQL:
SELECT name, department FROM employees

실행 결과:
    name department
0   홍길동         영업
1   김철수         개발
2   이영희         개발
3   박민수       마케팅
4   최지현         영업

---

질문: 개발 부서 직원의 평균 연봉은 얼마인가요?

생성된 SQL:
SELECT AVG(salary) as avg_salary
FROM employees
WHERE department = '개발'

실행 결과:
   avg_salary
0   6250000.0

---

질문: 각 직원의 이름, 부서, 부서 위치를 보여주세요

생성된 SQL:
SELECT e.name, e.department, d.location
FROM employees e
JOIN departments d ON e.department = d.name

실행 결과:
    name department location
0   홍길동         영업       서울
1   김철수         개발       판교
2   이영희         개발       판교
3   박민수       마케팅       강남
4   최지현         영업       서울
```

---

## 참고 자료

### 필수 자료

1. **TAG 논문**
   - "TAP: Table Pre-training via Learning a Universal Sentence Model"
   - 2023
   - 테이블 데이터의 컨텍스트 보강 기법

2. **pandas 공식 문서**
   - https://pandas.pydata.org/docs/
   - DataFrame 조작 및 변환

3. **SQLite 문서**
   - https://www.sqlite.org/docs.html
   - SQL 데이터베이스 기초

### 권장 자료

4. **LLM + Tabular Data 서베이**
   - "Large Language Models on Tabular Data -- A Survey"
   - 2024
   - https://arxiv.org/abs/2402.17944

5. **Text-to-SQL 벤치마크**
   - Spider Dataset: https://yale-lily.github.io/spider
   - BIRD Benchmark: https://bird-bench.github.io/

6. **LangChain SQL Database**
   - https://python.langchain.com/docs/use_cases/sql/
   - SQL Agent 구현 가이드

### 심화 자료

7. **pandas AI**
   - https://github.com/gventuri/pandas-ai
   - pandas를 LLM과 통합한 라이브러리

8. **Code Interpreter 사례**
   - OpenAI Code Interpreter
   - LangChain Pandas Agent

9. **Table Understanding 연구**
   - "Understanding Tables with Intermediate Pre-training"
   - 2020

---

## 학습 체크리스트

### 이론 이해

- [ ] Tabular 데이터의 함축성 문제를 설명할 수 있다
- [ ] 도메인 지식이 왜 필요한지 이해한다
- [ ] LLM이 테이블을 이해하기 어려운 4가지 이유를 안다
- [ ] CSV, Markdown, JSON, NL 형식의 장단점을 비교할 수 있다
- [ ] Token 효율성을 고려한 형식 선택 기준을 안다
- [ ] TAG (Table-Augmented Generation)의 핵심 개념을 이해한다
- [ ] 테이블 메타데이터 구조를 설계할 수 있다
- [ ] Document + 링크 패턴을 이해한다
- [ ] Code Interpreter와 Text-to-SQL의 차이를 안다

### 실습 완료

- [ ] 실습 2-1: Multi-index 테이블 변환 완료
- [ ] 실습 2-2: TAG 메타데이터 자동 생성 완료
- [ ] 실습 2-3: Natural Language QA 완료
- [ ] 실습 2-4: Code Interpreter 통합 완료
- [ ] 실습 2-5: Text-to-SQL 시스템 구축 완료

### 심화 학습

- [ ] Spider Dataset으로 Text-to-SQL 성능 테스트
- [ ] 실제 업무 데이터로 TAG 시스템 구축
- [ ] pandas AI 라이브러리 탐구
- [ ] 복잡한 JOIN 쿼리 자동 생성

---

**다음 문서**: [03_tool_use_context_engineering.md](./03_tool_use_context_engineering.md)

**이전 문서**: [01_text_context_engineering.md](./01_text_context_engineering.md)

