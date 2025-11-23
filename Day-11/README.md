# Day-11: Context Engineering - AI 에이전트 성능의 핵심

## 📋 Overview

**Context Engineering**은 2024-2025년 AI 시스템 개발의 핵심 패러다임입니다. 단순한 프롬프트 최적화를 넘어, **어떤 맥락을 언제 어떻게 제공할지** 결정하는 아키텍처 설계입니다.

이 커리큘럼은 Context Engineering을 4가지 데이터 관점으로 나누어 이론과 실습을 제공합니다:

1. **Text Context** - Retrieval 품질을 좌우하는 텍스트 컨텍스트
2. **Tabular Context** - LLM을 위한 테이블 데이터 컨텍스트 구조
3. **Tool Use Context** - 도구 사용과 추론 능력 관리 (MCP, Skills)
4. **Multi-Agent Context** - 에이전트 팀플레이를 위한 공유/비공유 컨텍스트

**Total Time**: 약 8-10시간 (4 modules + capstone)

---

## 🎯 Learning Objectives

이 커리큘럼을 완료하면:

- ✅ Anthropic's Contextual Retrieval (67% error reduction) 구현
- ✅ Semantic chunking vs. Fixed-size chunking 비교 및 실전 적용
- ✅ Tabular 데이터를 LLM-friendly format으로 변환
- ✅ MCP vs. Skills 아키텍처 이해 및 Tool Description 최적화
- ✅ ToolRuntime-based hand-offs로 Multi-agent state isolation 구현
- ✅ CompositeBackend로 memory tier 분리 (State vs. Filesystem)

---

## 📁 Project Structure

```
Day-11/
├── README.md                          # This file
├── task.md                            # Original requirements
├── openrouter_llm.py                  # LLM helper
├── .env.example                       # Environment template
│
├── module1_text/                      # Module 1: Text Context
│   ├── 01_text_context_theory.ipynb
│   └── 02_text_context_practice.ipynb
│
├── module2_tabular/                   # Module 2: Tabular Data
│   ├── 01_tabular_context_theory.ipynb
│   └── 02_tabular_context_practice.ipynb
│
├── module3_tool_use/                  # Module 3: Tool Use
│   ├── 01_tool_use_theory.md
│   ├── 02_mcp_refactoring_bad_to_good.ipynb
│   ├── 03_skills_practice_aws.ipynb
│   └── 04_tool_description_optimization.ipynb
│
├── module4_multiagent/                # Module 4: Multi-Agent
│   ├── 01_multiagent_theory.md
│   ├── 02_toolruntime_state_isolation.ipynb
│   ├── 03_compositebackend_file_storage.ipynb
│   └── 04_longterm_memory_integration.ipynb
│
├── capstone/                          # Integrated System
│   └── integrated_context_system.ipynb
│
├── data/                              # Sample data
└── outputs/                           # Results
```

---

## 🚀 Quick Start

### Prerequisites

1. **Python 3.11** (not 3.12+)
2. **Dependencies**: Install from root directory
   ```bash
   cd /path/to/samsung_sds_2025_11
   uv sync
   ```

3. **Environment Variables**: Copy and configure
   ```bash
   cp Day-11/.env.example Day-11/.env
   # Edit .env with your API keys
   ```

### Running Notebooks

```bash
cd Day-11
uv run jupyter notebook
```

**Recommended order**:
1. Module 1 (Text) → Module 2 (Tabular) → Module 3 (Tool Use) → Module 4 (Multi-Agent) → Capstone

---

## 📚 Module Summaries

### Module 1: Text Context Engineering (2-3 hours)

**Theory** (`01_text_context_theory.ipynb`):
- Cognitive science of context preservation
- Anthropic's Contextual Retrieval (2024)
- ColBERT multi-vector embeddings vs. Dense
- Late Chunking pattern

**Practice** (`02_text_context_practice.ipynb`):
- Implement Chonkie Semantic Chunking
- Add LLM-generated context to chunks
- Qdrant hybrid search (Dense + Sparse)
- Benchmark: Traditional vs. Semantic vs. Contextual

**Key Takeaways**:
- Semantic chunking: +15-20% accuracy vs. fixed-size
- Contextual Retrieval: +67% error reduction (Anthropic)
- Hybrid search: Best of semantic + keyword matching

**External Resources**:
- [Anthropic Contextual Retrieval Blog](https://www.anthropic.com/news/contextual-retrieval)
- [Jina ColBERT v2](https://huggingface.co/jinaai/jina-colbert-v2)
- [Late Chunking Paper](https://arxiv.org/pdf/2409.04701)

**Related Day Materials**:
- Day-02/01_02_preprocessing_chunking.ipynb (Chonkie examples)
- Day-02/02_02_vectordb_qdrant.ipynb (Named Vectors)
- Day-02/02_04_sparse_korean_embedding.ipynb (Kiwi BM25)

---

### Module 2: Tabular Data Context (2-3 hours)

**Theory** (`01_tabular_context_theory.ipynb`):
- Table semantics (schema, constraints, implicit knowledge)
- Serialization trade-offs (CSV, JSON, Pandas, natural language)
- Domain knowledge injection patterns
- Statistical context enrichment

**Practice** (`02_tabular_context_practice.ipynb`):
- Extract tables from documents
- Implement 3 serialization methods:
  1. **Pandas DataFrame** (structured)
  2. **Row-by-row narrative** (natural language)
  3. **Schema + Summary** (hybrid)
- Chain-of-Thought table QA
- Token usage comparison

**Key Takeaways**:
- Tables are implicit → need explicit context
- Schema + statistics > raw CSV
- Natural language serialization: most LLM-friendly, but token-heavy

**External Resources**:
- [Table-to-Text for RAG (arXiv)](https://arxiv.org/html/2402.12869v2)
- [Awesome-LLM-Tabular](https://github.com/johnnyhwu/Awesome-LLM-Tabular)

**Related Day Materials**:
- Day-02/01_04_preprocessing_tabular_data.ipynb

---

### Module 3: Tool Use Context (3-4 hours)

**Theory** (`01_tool_use_theory.md`):
- ReAct loop (Reasoning + Acting)
- **MCP vs. Skills** paradigm shift (from task.md):
  - MCP = Data gateway (1-3 high-level tools)
  - Skills = Scripting layer (agent writes code)
- Tool description best practices (Anthropic's 4 rules)
- When to use which abstraction

**Practice 1** (`02_mcp_refactoring_bad_to_good.ipynb`) - 35-40 min:
- Demonstrate tool proliferation problem (15 Slack tools → 60% accuracy)
- Refactor to 3 MCP gateway tools (→ 95% accuracy)
- Measure improvements: token usage (-60%), accuracy (+30%), agent autonomy
- **Key Insight**: Gateway pattern enables agent to compose NEW operations via code

**Practice 2** (`03_skills_practice_aws.ipynb`) - 35-40 min:
- Create comprehensive AWS SKILL.md (S3, EC2, Lambda, IAM)
- Implement Skills gateway with command validation
- Demo agent workflow: Read SKILL.md → compose AWS CLI → execute
- Compare: 50-tool MCP vs. 2-tool + Skills (extensibility, maintenance)

**Practice 3** (`04_tool_description_optimization.ipynb`) - 30-35 min:
- Apply **Anthropic's 4 rules**:
  1. Write for humans (developer onboarding level)
  2. Disambiguate overlapping tools (clear "Use when" clauses)
  3. Specify preconditions (permissions, state, dependencies)
  4. Limit tool count (5-7 optimal)
- Measure accuracy improvement: 70% → 95% with better descriptions
- **All tools use Pydantic args_schema** with Field descriptions + examples

**Key Takeaways**:
- **MCP**: Stateful systems (Playwright), auth boundaries
- **Skills**: Stateless tools (AWS, Jira CLIs) via scripting
- Good MCP = 1-3 tools max + Skills documentation
- Tool descriptions are **instructions for LLM**, not just documentation
- Pydantic args_schema = production-grade pattern

**External Resources**:
- [Anthropic: Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Claude Skills Philosophy](https://docs.anthropic.com/en/docs/agents)

**Related Day Materials**:
- Day-04/03_02_make_mcp_server.py (FastMCP)
- Day-04/05_01_be_good_mcp_server_architecture.md (4 design principles)
- Day-03/skills/ (SKILL.md examples)

---

### Module 4: Multi-Agent Context (3-4 hours)

**Theory** (`01_multiagent_theory.md`):
- Memory taxonomy (short-term vs. long-term, episodic vs. semantic)
- State isolation for security (principle of least privilege)
- ToolRuntime pattern (LangChain v1.0+)
- CompositeBackend (path-based routing)
- ToolMessage management (prevent bloat)

**Practice 1** (`02_toolruntime_state_isolation.ipynb`) - 40-45 min:
- Demonstrate state leakage problem (API keys, PII exposure risk)
- Implement **ToolRuntime-based delegation** with Pydantic args_schema:
  - `delegate_to_researcher` - Only passes instruction + context
  - `delegate_to_analyst` - Only passes files + instruction
  - `delegate_to_writer` - Only passes analysis_results + instruction
- Build 3-agent pipeline with filtered state
- **Security testing**: Verify no API key/user_email leakage to subagents
- **Key Insight**: ToolRuntime + Pydantic = security by design (explicit whitelist)

**Practice 2** (`03_compositebackend_file_storage.ipynb`) - 40-45 min:
- Setup CompositeBackend with path-based routing:
  - `/workspace/shared/` → FilesystemBackend (persistent, all agents)
  - `/workspace/researcher/` → FilesystemBackend (persistent, researcher only)
  - `/workspace/analyst/` → FilesystemBackend (persistent, analyst only)
  - `/temp/*` → StateBackend (ephemeral, deleted after session)
- Implement file operation tools with Pydantic schemas
- Multi-agent workflow: Researcher saves to shared → Analyst reads/analyzes → saves results
- **Verify file persistence** after session ends
- **Key Insight**: Path determines storage tier (declarative intent)

**Practice 3** (`04_longterm_memory_integration.ipynb`) - 40-45 min:
- Implement **episodic memory** with VectorDB (Qdrant):
  - `store_episodic_memory` - Save preferences, interactions
  - `retrieve_episodic_memory` - Semantic similarity search
- Implement **semantic memory** with GraphDB (Neo4j):
  - `store_semantic_knowledge` - Create (subject)-[relationship]->(object) triples
  - `query_semantic_knowledge` - Cypher queries for structured knowledge
- Build memory-aware agent with all 4 memory tools
- **Demo cross-session memory**: Agent remembers preferences/facts from previous session
- **Key Insight**: VectorDB (fuzzy) + GraphDB (exact) = complete memory system

**Key Takeaways**:
- **ToolRuntime**: Single parameter for all context (state, config, store, tool_call_id)
- **Filtered state**: Security through explicit whitelist (never pass full state)
- **CompositeBackend**: Path-based routing separates memory tiers
- **Long-term memory**: VectorDB (episodic) + GraphDB (semantic) for cross-session persistence
- **Complete architecture**: Tools (Module 3) + State + Files + Memory = production-ready agent

**External Resources**:
- [LangGraph Multi-Agent Collaboration](https://langchain-ai.github.io/langgraph/tutorials/multi_agent/multi-agent-collaboration/)
- [ToolRuntime Reference](https://langchain-ai.github.io/langgraph/reference/prebuilt/#toolruntime)
- [MongoDB + LangGraph Long-Term Memory](https://www.mongodb.com/company/blog/product-release-announcements/powering-long-term-memory-for-agents-langgraph)

**Related Day Materials**:
- Day-09/README_TOOLRUNTIME_HANDOFF.md (⭐⭐⭐⭐⭐)
- Day-09/README_FILE_STORAGE.md (CompositeBackend)
- Day-09/graphs.py (DeepAgent with backend factory)
- Day-03/03_multi_agent_patterns.ipynb (5 patterns)

---

### Capstone: Integrated Context System (2 hours)

**Project** (`integrated_context_system.ipynb`):

Build a **Context-Optimized Multi-Agent Research System** combining all 4 modules:

1. **Text Context** (Module 1):
   - Semantic chunking with Chonkie
   - Contextual Retrieval for research papers

2. **Tabular Context** (Module 2):
   - Extract tables from PDFs
   - Convert to LLM-friendly format (schema + summary)

3. **Tool Use** (Module 3):
   - MCP gateway (1-3 tools: search, extract, analyze)
   - Skills for Arxiv/Tavily APIs

4. **Multi-Agent** (Module 4):
   - Orchestrator → Researcher → Analyst → Writer
   - ToolRuntime hand-offs with state isolation
   - CompositeBackend (`/workspace/papers/`, `/workspace/tables/`, `/temp/cache/`)

**Evaluation**:
- Retrieval quality (RAGAS faithfulness, precision)
- Table understanding accuracy
- Tool selection correctness
- Security (context isolation test)

---

## 🏆 Best Practices Summary

### Production RAG Stack

```python
# 1. Semantic Chunking (Chonkie)
from chonkie import SemanticChunker
chunker = SemanticChunker(
    model="openai/text-embedding-3-small",
    similarity_threshold=0.5
)

# 2. Contextual Retrieval (Anthropic)
def add_context(chunk, doc_metadata):
    prompt = f"Explain this chunk: {chunk} (from {doc_metadata['title']})"
    return llm.invoke(prompt) + "\n\n" + chunk

# 3. Hybrid Search (Qdrant)
qdrant.upsert(
    collection="hybrid",
    vectors={"dense": dense_vec, "sparse": sparse_vec}
)
```

### Production MCP/Skills Architecture

```python
# MCP: 1-3 high-level gateways
@mcp.tool()
def execute_sql(query: str) -> dict:
    \"\"\"Gateway to database (SELECT only, 1000 rows max, 30s timeout)\"\"\"
    return db.execute(query, limit=1000, timeout=30)

# Skills: Document CLIs in SKILL.md
# Agent uses execute_cli_command() to run `aws s3 ls`, `jira issue list`, etc.
```

### Production Multi-Agent Pattern

```python
# ToolRuntime hand-off with filtered state
@tool
def delegate_to_analyst(instruction: str, runtime: ToolRuntime) -> Command:
    filtered = {k: v for k, v in runtime.state.items() if k in ["files"]}
    return Command(goto="analyst", update=filtered)

# CompositeBackend for memory tiers
backend = CompositeBackend(
    default=StateBackend(runtime),  # Temp
    routes={"/workspace/": FilesystemBackend(root_dir="./workspace")}  # Persistent
)
```

---

## 🔗 External Resources

### Research Papers & Blogs

1. **Context Engineering**:
   - [Anthropic: Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
   - [Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

2. **Embeddings**:
   - [Jina ColBERT v2](https://huggingface.co/jinaai/jina-colbert-v2)
   - [Late Chunking (arXiv 2409.04701)](https://arxiv.org/pdf/2409.04701)
   - [Qdrant Multi-Vector Guide](https://qdrant.tech/articles/late-interaction-models/)

3. **Table Understanding**:
   - [Table-to-Text Methods (arXiv)](https://arxiv.org/html/2402.12869v2)
   - [Awesome-LLM-Tabular](https://github.com/johnnyhwu/Awesome-LLM-Tabular)

4. **Multi-Agent Systems**:
   - [LangGraph Multi-Agent Tutorials](https://langchain-ai.github.io/langgraph/tutorials/multi_agent/multi-agent-collaboration/)
   - [MongoDB + LangGraph Memory](https://www.mongodb.com/company/blog/product-release-announcements/powering-long-term-memory-for-agents-langgraph)

### Libraries & Tools

- **Chonkie**: [GitHub](https://github.com/bhavnicksm/chonkie) - Semantic chunking library
- **Qdrant**: [Docs](https://qdrant.tech/documentation/) - Vector database
- **FastMCP**: [GitHub](https://github.com/jlowin/fastmcp) - MCP server framework
- **DeepAgents**: [GitHub](https://github.com/langchain-ai/deepagents) - LangGraph agents with backends

---

## 🛠️ Troubleshooting

### Common Issues

1. **ImportError: chonkie not found**
   ```bash
   uv pip install chonkie
   ```

2. **Qdrant connection error**
   - For in-memory: Use `QdrantClient(":memory:")`
   - For persistent: Start Qdrant Docker or use Qdrant Cloud

3. **OPENROUTER_API_KEY not found**
   - Copy `.env.example` to `.env`
   - Add your API key

4. **LangChain version mismatch**
   - Ensure LangChain >= 1.0.2: `uv pip install --upgrade langchain`

---

## 📊 Performance Benchmarks

From our research and Anthropic's benchmarks:

| Technique | Accuracy Gain | Cost | When to Use |
|-----------|---------------|------|-------------|
| Semantic Chunking | +15-20% | Low | Always (replace fixed-size) |
| Contextual Retrieval | +67% | $1/M tokens (one-time) | High-accuracy requirements |
| ColBERT Multi-Vector | +10x vs bi-encoder | High storage | Complex queries, long docs |
| Hybrid Search | +24% | Low | Keyword + semantic needs |
| ToolRuntime Isolation | Security improvement | None | Multi-agent production |
| CompositeBackend | Memory efficiency | None | Stateful multi-agent systems |

---

## 🎓 Learning Path

### Beginner Path (Basic RAG)
1. Module 1 → Learn semantic chunking + basic retrieval
2. Module 2 → Handle tabular data
3. Skip to Capstone → Build simple RAG system

### Intermediate Path (Agent Systems)
1. All 4 modules in order
2. Capstone → Full multi-agent research system

### Advanced Path (Production Deployment)
1. All modules + external resources
2. Day-05 (Evaluation) → RAGAS, Langfuse
3. Day-08 (Production Stacks) → Deployment
4. Day-09 (Advanced Patterns) → Deep dive into ToolRuntime, CompositeBackend

---

## 📝 License & Attribution

This curriculum is part of **Samsung SDS 2025 LangGraph Advanced Tutorial**.

**Key References**:
- Anthropic Engineering Blog (Contextual Retrieval, Effective Context Engineering)
- LangChain Documentation (Multi-Agent, ToolRuntime)
- Day-02, Day-04, Day-09 materials from this repository

---

## 🤝 Contributing

Found issues or have improvements?
1. Check existing Day-XX materials for related patterns
2. Test with LangChain v1.0+ and Python 3.11
3. Ensure all code examples are executable

---

## Next Steps

✅ **Start with Module 1**: `module1_text/01_text_context_theory.ipynb`

Happy learning! 🚀
