# 03 — AI INTEGRATION CHECKLIST
> LLM Integration, RAG, Agents, Prompt Engineering, AI Safety

---

## ✅ PHASE 1: CHỌN AI STRATEGY

### 1.1 Quyết Định Dùng AI Ở Đâu
- [ ] Liệt kê features cần AI (ưu tiên theo ROI)
- [ ] Phân biệt: AI-assisted (hỗ trợ) vs AI-driven (chủ đạo)
- [ ] Xác định: cần real-time hay batch processing?
- [ ] Tính toán: cost per request × projected volume → ngân sách AI

### 1.2 Chọn Provider & Model
| Use Case | Model Gợi Ý | Lý Do |
|----------|-------------|-------|
| Chat/Reasoning phức tạp | Claude Sonnet / GPT-4o | Chất lượng cao |
| Classify/Extract đơn giản | Haiku / GPT-4o-mini | Cost-efficient |
| Embeddings | text-embedding-3-small | Tốc độ + chi phí |
| Code generation | Claude / GPT-4o | Tốt nhất cho code |
| Image understanding | GPT-4o Vision / Claude | Multimodal |
| Real-time voice | GPT-4o Realtime | Latency thấp |

- [ ] **Multi-provider strategy**: không lock-in 1 provider
- [ ] **Fallback chain** đã được định nghĩa

---

## ✅ PHASE 2: PROMPT ENGINEERING

### 2.1 Cấu Trúc Prompt Chuẩn
```
[SYSTEM PROMPT]
Role: Bạn là... (persona rõ ràng)
Context: Dự án / công ty / domain
Capabilities: Bạn có thể làm gì
Constraints: Bạn KHÔNG làm gì (quan trọng!)
Output Format: JSON schema / Markdown / Plain text
Language: Ngôn ngữ phản hồi

[FEW-SHOT EXAMPLES] (nếu cần)
Example 1: Input → Output
Example 2: Input → Output

[USER MESSAGE]
{user_input}

[CONTEXT] (nếu RAG)
{retrieved_documents}
```

### 2.2 Prompt Quality Checklist
- [ ] Prompt có version control (trong Git)
- [ ] Prompt parameterized, không hard-code giá trị động
- [ ] Có negative examples (chỉ rõ output SAI trông như thế nào)
- [ ] Output format được specify rõ (JSON với schema)
- [ ] Thử nghiệm với edge cases: input rỗng, input rất dài, input độc hại
- [ ] Prompt ngắn nhất có thể mà vẫn đủ (token cost)
- [ ] Chain-of-thought khi cần reasoning phức tạp

### 2.3 Prompt Versioning
```
packages/ai-sdk/
└── prompts/
    ├── chat/
    │   ├── system.v1.md
    │   └── system.v2.md      ← current
    ├── extraction/
    │   └── invoice.v1.md
    └── classification/
        └── intent.v1.md
```
- [ ] Mỗi prompt có version, không xóa version cũ
- [ ] A/B test giữa prompt versions
- [ ] Log version nào được dùng cho mỗi request

---

## ✅ PHASE 3: RAG (Retrieval-Augmented Generation)

### 3.1 RAG Pipeline Setup
```
Document Ingestion:
Raw Docs → Chunking → Embedding → Vector DB

Query Pipeline:
User Query → Embed Query → Similarity Search
           → Rerank → Augment Prompt → LLM → Response
```

### 3.2 Chunking Strategy
- [ ] Chunk size: 512-1024 tokens (test với domain cụ thể)
- [ ] Overlap: 10-20% giữa các chunks
- [ ] Tôn trọng ranh giới tự nhiên (paragraph, section)
- [ ] Metadata đi kèm chunk: source, date, section, page
- [ ] Recursive chunking cho tài liệu có cấu trúc

### 3.3 Embedding & Vector DB
- [ ] Chọn embedding model phù hợp với ngôn ngữ (vi, en, multilingual)
- [ ] Vector DB: Pinecone / Qdrant / Weaviate / pgvector
- [ ] Index strategy: HNSW (tốc độ) vs IVF (bộ nhớ)
- [ ] Hybrid search: vector + BM25 keyword search
- [ ] Namespace/collection phân tách theo domain

### 3.4 Retrieval Quality
- [ ] Top-K: 5-10 chunks (test để tìm optimal)
- [ ] Similarity threshold: loại bỏ kết quả dưới ngưỡng
- [ ] Cross-encoder reranking (Cohere Rerank / local model)
- [ ] Kiểm tra: retrieved docs có thực sự relevant không?
- [ ] Evaluate với RAGAS hoặc custom metrics

---

## ✅ PHASE 4: AI AGENTS & TOOLS

### 4.1 Tool Design Checklist
- [ ] Mỗi tool làm đúng 1 việc, tên và description rõ ràng
- [ ] Input schema với validation (JSON Schema / Zod)
- [ ] Output schema typed và documented
- [ ] Error handling rõ ràng (tool failure không crash agent)
- [ ] Timeout cho mọi tool call
- [ ] Dry-run mode để test không có side effects

### 4.2 Agent Safety
- [ ] **Sandboxing**: code execution trong môi trường cô lập
- [ ] **Permission scoping**: agent chỉ có quyền tối thiểu cần thiết
- [ ] **Human approval**: actions có ảnh hưởng lớn cần confirm
- [ ] **Action logging**: log mọi tool call của agent
- [ ] **Loop detection**: ngăn agent chạy vô hạn
- [ ] **Rollback**: khả năng undo actions của agent

### 4.3 Agentic Loop
- [ ] Max iterations giới hạn (tránh infinite loop)
- [ ] Progress tracking và checkpoint
- [ ] Interrupt signal handling (user có thể dừng)
- [ ] State persistence (có thể resume sau crash)

---

## ✅ PHASE 5: AI OBSERVABILITY

### 5.1 Logging Bắt Buộc
- [ ] Mọi LLM call: model, prompt, response, latency, tokens
- [ ] Prompt version được log
- [ ] User ID / session ID cho traceability
- [ ] Cost tracking per request và per user
- [ ] Cache hit/miss rate

### 5.2 Monitoring Metrics
- [ ] **Latency**: p50, p95, p99 cho mỗi AI endpoint
- [ ] **Token usage**: input/output tokens, cost/day
- [ ] **Error rate**: provider errors, parsing errors
- [ ] **Quality metrics**: thumbs up/down, task completion rate
- [ ] **Cache hit rate**: bao nhiêu % không cần gọi LLM

### 5.3 Tools
- [ ] LangSmith / Langfuse / Helicone cho LLM tracing
- [ ] Custom dashboard: token cost by feature/user
- [ ] Alert: cost spike, error rate spike, latency spike

---

## ✅ PHASE 6: AI COST OPTIMIZATION

- [ ] **Semantic caching**: cache response cho queries tương tự
- [ ] **Prompt caching**: dùng prompt caching của Anthropic/OpenAI
- [ ] **Model routing**: simple queries → cheap model, complex → powerful model
- [ ] **Streaming**: hiển thị response sớm, giảm perceived latency
- [ ] **Batching**: gộp multiple requests khi có thể
- [ ] **Rate limiting**: per-user limit để tránh abuse
- [ ] **Budget alerts**: cảnh báo khi cost vượt threshold

---

## ✅ PHASE 7: AI SECURITY

- [ ] **Prompt injection prevention**: validate và sanitize user input
- [ ] **Output filtering**: filter PII, harmful content trước khi trả về
- [ ] **Jailbreak detection**: phát hiện attempts bypass safety
- [ ] **Data privacy**: PII không đưa vào prompt (anonymize trước)
- [ ] **Audit trail**: log ai gọi AI với gì, khi nào
- [ ] **Model version pinning**: không tự động upgrade model

---

## 🔴 AI RED FLAGS

- [ ] ❌ Không có fallback khi AI provider down
- [ ] ❌ User data thô (có PII) đưa thẳng vào prompt
- [ ] ❌ Không validate/parse output từ LLM
- [ ] ❌ Không có cost cap → có thể bị bill hàng nghìn đô
- [ ] ❌ Prompt không có version → không thể debug regression
- [ ] ❌ Agent có quyền xóa/sửa data mà không có human approval
