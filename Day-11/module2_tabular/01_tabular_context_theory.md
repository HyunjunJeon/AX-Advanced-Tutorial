# Module 2: 테이블 데이터 컨텍스트 엔지니어링 - 이론

## 학습 목표

1. **테이블 의미론**: 테이블의 암묵적 지식 이해하기 (스키마, 제약조건, 관계)
2. **직렬화 트레이드오프**: CSV vs. JSON vs. Pandas vs. 자연어
3. **도메인 지식 주입**: 테이블을 LLM이 이해할 수 있게 만드는 컨텍스트 추가 방법
4. **통계적 강화**: 테이블 컨텍스트에 최소/최대/평균/상관관계 추가하기

---

## 1. 테이블 데이터가 유독 어려운 이유

### 테이블의 암묵적 특성

**예시: 원본 테이블**

| Q | Revenue |
|---|---------|
| Q1 | 314 |
| Q2 | 323.4 |
| Q3 | 340.2 |

**컨텍스트 없이는 LLM이 답할 수 없는 질문들**:
- 어느 회사?
- 몇 년도?
- 무슨 단위? (백만? 천?)
- 무슨 통화?

**인사이트**: 테이블은 **최대한 압축된** 형태 - 독자가 도메인 지식을 가지고 있다고 가정합니다.

### 실제 문제 상황

```python
# 사용자 질문: "Q2 매출 성장률은?"
# 검색 결과: "323.4"
# LLM 환각: "매출이 323.4로 성장했습니다" ("백만 달러" 누락)
```

**해결책**: 명시적 컨텍스트 주입

---

## 2. 직렬화 방법 비교

### 방법 1: Pandas DataFrame (구조화)

```python
import pandas as pd

df = pd.DataFrame({
    "Quarter": ["Q1", "Q2", "Q3"],
    "Revenue": [314.0, 323.4, 340.2]
})

# 문자열로 변환
df.to_string()
```

**출력**:
```
  Quarter  Revenue
0      Q1    314.0
1      Q2    323.4
2      Q3    340.2
```

**장점**: ✅ 구조 보존, ✅ LLM이 컬럼 파싱 가능
**단점**: ❌ 컨텍스트 없음, ❌ 토큰 소모 큼 (공백)

---

### 방법 2: 행별 서술 (자연어)

```python
def table_to_narrative(df: pd.DataFrame, metadata: dict) -> str:
    narrative = f"{metadata['title']}의 테이블 ({metadata['year']})\n\n"

    for idx, row in df.iterrows():
        row_text = f"{row['Quarter']}에 매출은 {row['Revenue']} 백만 달러였습니다."
        narrative += row_text + "\n"

    return narrative
```

**출력**:
```
ACME 기업 수익 보고서의 테이블 (2023)

Q1에 매출은 314.0 백만 달러였습니다.
Q2에 매출은 323.4 백만 달러였습니다.
Q3에 매출은 340.2 백만 달러였습니다.
```

**장점**: ✅ 자연어 (LLM 친화적), ✅ 컨텍스트 포함
**단점**: ❌ 매우 토큰 소모 큼, ❌ 계산 시 파싱 필요

---

### 방법 3: 스키마 + 요약 (하이브리드)

```python
def table_to_schema_summary(df: pd.DataFrame, metadata: dict) -> str:
    # 1. 메타데이터
    context = f"문서: {metadata['title']} ({metadata['year']})\n"
    context += f"테이블: {metadata['table_name']}\n\n"

    # 2. 스키마
    context += "스키마:\n"
    for col in df.columns:
        dtype = df[col].dtype
        if dtype in ['int64', 'float64']:
            context += f"- {col} ({dtype}): 최소={df[col].min()}, 최대={df[col].max()}, 평균={df[col].mean():.1f}\n"
        else:
            context += f"- {col} ({dtype})\n"

    # 3. CSV 링크 (계산용)
    context += f"\n데이터 위치: /workspace/tables/{metadata['table_id']}.csv\n"
    context += "복잡한 쿼리를 위해 pandas로 로드하세요.\n\n"

    # 4. 요약
    context += "요약:\n"
    context += f"- 총 행 수: {len(df)}\n"
    context += f"- 매출 추세: {df['Revenue'].iloc[0]:.1f} → {df['Revenue'].iloc[-1]:.1f} 백만 달러\n"

    return context
```

**출력**:
```
문서: ACME 기업 수익 보고서 (2023)
테이블: 분기별 매출

스키마:
- Quarter (object)
- Revenue (float64): 최소=314.0, 최대=340.2, 평균=325.9

데이터 위치: /workspace/tables/acme_q_revenue.csv
복잡한 쿼리를 위해 pandas로 로드하세요.

요약:
- 총 행 수: 3
- 매출 추세: 314.0 → 340.2 백만 달러
```

**장점**: ✅ 간결함, ✅ 통계 포함, ✅ 계산을 위한 CSV 참조
**단점**: ⚠️ CSV 로드용 도구 필요 (하지만 에이전트에게는 괜찮음!)

---

## 3. 도메인 지식 주입 패턴

### 패턴 1: 스키마 인식 직렬화

```python
schema = {
    "Quarter": {"type": "categorical", "description": "회계 분기 (Q1-Q4)"},
    "Revenue": {"type": "numeric", "unit": "백만 달러", "description": "총 매출"}
}
```

### 패턴 2: 관계 컨텍스트

```python
relationships = {
    "foreign_keys": {
        "product_id": "products.id 참조"
    },
    "related_tables": ["expenses", "forecasts"]
}
```

### 패턴 3: 비즈니스 규칙

```python
business_rules = [
    "매출은 다음과 같이 계산됩니다: sum(sales) - returns",
    "Q4는 일반적으로 연휴 판매 급증을 포함합니다",
    "전년 대비 비교는 동일 분기를 사용해야 합니다"
]
```

---

## 4. 어떤 방법을 언제 사용할까

| 사용 사례 | 방법 | 이유 |
|----------|--------|--------|
| 단순 QA ("Q2 매출은?") | 자연어 서술 | 자연어, 직접적인 답변 |
| 복잡한 계산 ("성장률은?") | 스키마 + CSV 링크 | 에이전트가 로드하여 계산 가능 |
| 대형 테이블 (100+ 행) | 스키마 + 요약만 | 토큰 효율성 |
| 실시간 데이터 | CSV 링크 | 변동성 높은 데이터 임베딩 금지 |

---

## 5. 외부 리소스

### 연구 자료

1. **[RAG를 위한 Table-to-Text 방법](https://arxiv.org/html/2402.12869v2)**
   - GPT-4가 파인튜닝된 모델보다 T2T에서 우수
   - 컨텍스트 추출 > 원본 직렬화

2. **[Awesome-LLM-Tabular](https://github.com/johnnyhwu/Awesome-LLM-Tabular)**
   - 테이블 이해 관련 논문/도구 종합 목록

3. **[LLM을 통한 테이블 이해의 세 가지 경로](https://medium.com/@kate.ruksha/three-paths-to-table-understanding-with-llms-dc0648be4192)**
   - 테이블용 인컨텍스트 학습
   - 복잡한 쿼리를 위한 Chain-of-Thought

---

## 6. 프로덕션 베스트 프랙티스

### ✅ 해야 할 것

- 메타데이터 포함 (문서, 테이블 이름, 연도, 단위)
- 데이터 타입과 범위가 있는 스키마 추가
- 통계 요약 제공 (최소/최대/평균)
- 계산을 위한 CSV 링크 (대형 테이블 임베딩 금지)
- 도메인별 용어 사용

### ❌ 하지 말아야 할 것

- 원본 CSV 텍스트 임베딩 (토큰 낭비)
- 단위 생략 (백만? 천? 퍼센트?)
- LLM이 비즈니스 규칙을 안다고 가정
- 테이블 관계 무시 (외래 키)
