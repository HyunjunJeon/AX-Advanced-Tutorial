## 계획 개요  
“컨텍스트 엔지니어링”을 **데이터 관점(Text · Tabular · Tool Use · Multi-Agent)** 으로 재구성해 이론→실습 흐름을 명확히 하는 데 집중합니다. 각 세션은 ➊ 원리 정리 ➋ 코드베이스 연계 실습 ➌ 응용/평가 순으로 진행합니다. 전체 주제는 task.md에 정리된 5개 블록(텍스트 컨텍스트, 테이블 컨텍스트, 메모리, 도구/추론, 다중 에이전트)을 그대로 활용하되, 데이터 타입별로 나눠 깊이 있게 다룹니다.

---

## 1. 텍스트 컨텍스트 & Retrieval 품질 향상
1. **이론**  
   - 맥락이 끊어지는 텍스트의 한계, 인간의 인지적 보강 전략, 쿼리 재구성 기법 등 task.md 1번 항목 정리.
   - Chunk 설계 원칙: 토픽 경계 유지, 토큰 예산 관리, 질의 의도 대비.
2. **실습**  
   - Day-02의 `chonkie` 기반 청크 실험 노트북을 재사용해 Dense/Multi-Vector/Semantic/LLM 기반 chunker 비교, threshold·overlap 튜닝, 결과 시각화.@Day-02/01_02_preprocessing_chunking.ipynb#280-357  
   - Retrieval 벤치마크: 동일 코퍼스에 대해 Query Construction(roll prompt, expansion) 적용 전·후 Hit Rate/mAP 측정.
3. **응용 과제**  
   - 문서 구역별 최적 chunk 전략 표 작성.  
   - 실서비스 문서(예: 매뉴얼) 1건을 chonkie 파이프라인→VectorDB까지 연결.

---

## 2. Tabular Data 컨텍스트 구조화
1. **이론**  
   - 테이블은 함축적이며 도메인 메타·연산 도구 없이는 LLM이 해석하기 어렵다는 점을 강조.@Day-11/task.md#20-29  
   - “CSV + 링크/메타데이터” vs “문장화 변환” 비교, 계산 필요 시 원본 참조 경로 유지 원칙.
2. **실습**  
   - Day-02 `01_04_preprocessing_tabular_data.ipynb`를 활용해 PDF→Upstage Parser→CSV→메타데이터→Context Refinery 전체 플로우 재현.@Day-02/01_04_preprocessing_tabular_data.ipynb#1-758  
   - `enrich_table_with_context` 파이프라인으로 전후 텍스트, 컬럼 의미, 통계 요약을 자동 생성하여 임베딩용 텍스트 확보.@Day-02/01_04_preprocessing_tabular_data.ipynb#1971-2439  
   - Pandas Tool(@tool) 기반 조회 도구 예시를 연결해 “LLM은 텍스트 설명으로 질의, 계산은 도구가 수행” 구조 시연.
3. **응용 과제**  
   - KPI 테이블 1개를 대상으로 “자연어요약 컨텍스트 + CSV 링크 + 조회툴 인자 스펙”을 세트로 만들어 RAG에 주입.  
   - 계산 질의(예: 월별 합계) 시 텍스트만 주입했을 때와 Pandas tool 호출했을 때의 응답 정확도 비교.

---

## 3. 에이전트 메모리 컨텍스트 (단기/장기)
1. **이론**  
   - 단기/장기 메모리 구분, 모든 정보를 그래프/VectorDB에 넣지 않는 설계 철학, Tool 메시지 과다 관리 문제를 설명.
2. **실습**  
   - 기존 대화 로그를 토픽 단위로 군집화해 “필요 문맥만 유지하는 short-term buffer” 구현.  
   - 장기 기억: JSONL 또는 SQLite에 사용자 선호를 저장하고, 특정 질의에서만 불러오는 Hook 작성.
3. **응용 과제**  
   - “무엇을 기억할지 정책” 정의서 작성.  
   - 회상 성공률 테스트: 기억 정책 변경 전·후 동일 시나리오에서 에이전트 질의 정확도 비교.

---

## 4. Tool Use & Reason-Acting 컨텍스트
1. **이론**  
   - Reason→Act 루프, MCP vs Claude Skills 구분, 도구 수 과잉 시 selection 확률 저하 등을 task.md 4번 항목 기반으로 정리.
2. **실습**  
   - Day-09의 `create_custom_handoff_tool` 예제를 재활용해 ToolRuntime 기반 런타임 컨텍스트 접근법 복습.@Day-09/custom_handoff_example.py#52-126  
   - 모호한 tool description과 명확한 버전을 비교하여 에이전트 선택 정확도 로그 분석.  
   - MCP 게이트웨이(고수준 1~2개)와 SKILL.md(세부 스크립트)로 나눈 아키텍처 데모.
3. **응용 과제**  
   - 기존 다수 도구를 “code runner” 형태로 통합하고, 나머지는 Skills 문서화.  
   - Tool schema 체크리스트(이름, 설명, args, 안전 가드) 작성.

---

## 5. Multi-Agent 컨텍스트 공유 설계
1. **이론**  
   - Sub-agent 간 공유 vs 비공유 컨텍스트를 명확히 나누는 원칙, Claude Code 사례 등 task.md 5번 항목을 기반으로 설명. 
2. **실습**  
   - Day-09 `create_multi_agent_workflow` 예제를 변형해 각 서브에겐 제한된 state(files, analysis_results 등)만 전달하고, 메인 orchestrator가 컨텍스트를 조율하도록 시연.@Day-09/custom_handoff_example.py#203-294  
   - 공유/비공유 태그를 붙인 메시지 라우터 구현 후 throughput/latency 측정.
3. **응용 과제**  
   - DeepAgents 기반 멀티에이전트 실습: State(Store)/FileSystem에 공유 데이터를 두고, 민감 데이터는 private runtime state에 유지.  
   - 과도한 공유로 인한 오류 사례를 재현하고, 해결 플랜(필요 컨텍스트 계약서) 작성.

---

## 마무리 Deliverables
1. **세션별 슬라이드/노트**: 위 이론·실습·과제를 묶은 한글 자료.  
2. **실습 가이드**: 각 노트북/스크립트 위치, 실행 순서, API 키 요구사항 명시.  
3. **평가 체크리스트**:  
   - 텍스트: chunk 전략 vs 질의 의도 매칭  
   - 테이블: 컨텍스트·도구 구성 완성도  
   - 메모리: 단기/장기 정책 적용 여부  
   - Tool/Multi-Agent: 설명 명확성, 안전성, 컨텍스트 분리 정도