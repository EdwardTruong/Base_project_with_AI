# 14 — DOCUMENTATION CHECKLIST
> Code docs, ADR, API docs, AI context docs, README standards

---

## ✅ PHASE 1: README STANDARDS

### 1.1 Root README Template
```markdown
# Project Name

> One-line tagline mô tả project làm gì

## 🚀 Quick Start
```bash
git clone ...
pnpm install
cp .env.example .env.local
pnpm dev
```

## 🏗 Architecture
Brief overview + link đến docs/architecture.md

## 📁 Project Structure
Mô tả thư mục quan trọng

## 🛠 Tech Stack
- Frontend: Next.js 14, TailwindCSS
- Backend: Node.js, Express
- Database: PostgreSQL, Redis, Qdrant
- AI: OpenAI GPT-4o, Anthropic Claude

## 🔧 Development
### Prerequisites
- Node.js 20+
- pnpm 8+
- Docker

### Setup Instructions (step by step)

## 🧪 Testing
`pnpm test:unit` | `pnpm test:integration` | `pnpm test:e2e`

## 🚢 Deployment
Link đến deployment docs

## 📖 Documentation
- [Architecture](./docs/architecture.md)
- [API Reference](./docs/api.md)
- [ADR](./docs/adr/)

## 🤝 Contributing
Link đến CONTRIBUTING.md
```

### 1.2 README Quality Checklist
- [ ] Quick start hoạt động từ zero (ai cũng setup được)
- [ ] Cập nhật khi có thay đổi lớn
- [ ] Screenshots / demo GIF nếu là frontend app
- [ ] Badge: CI status, coverage, version

---

## ✅ PHASE 2: ARCHITECTURE DECISION RECORDS (ADR)

### 2.1 Khi Nào Tạo ADR
- [ ] Chọn framework / library lớn mới
- [ ] Chọn database / vector store
- [ ] Quyết định kiến trúc (monolith vs microservices)
- [ ] Chọn AI provider / model
- [ ] Authentication strategy
- [ ] Bất kỳ quyết định nào sẽ khó thay đổi sau này

### 2.2 ADR Template (MADR format)
```markdown
# ADR-001: Chọn Vector Database

## Status
Accepted | Proposed | Deprecated | Superseded by ADR-XXX

## Date
2025-01-15

## Context
Mô tả vấn đề cần quyết định. Dự án cần lưu và search vector embeddings
cho RAG pipeline. Cần chọn giữa các options.

## Decision Drivers
- Performance: latency cho similarity search
- Cost: managed vs self-hosted
- Ease of integration với TypeScript
- Filtering capabilities (metadata)

## Options Considered

### Option 1: pgvector (PostgreSQL extension)
- ✅ Dùng chung DB đã có → giảm infrastructure
- ✅ ACID transactions với business data
- ❌ Chậm hơn specialized vector DBs ở scale lớn
- ❌ Cần manage PostgreSQL performance

### Option 2: Qdrant
- ✅ Purpose-built, performance cao
- ✅ Rich filtering
- ✅ Docker easy self-hosted
- ❌ Thêm service cần manage

### Option 3: Pinecone (Managed)
- ✅ Fully managed, no ops
- ❌ Cost cao hơn ở scale
- ❌ Vendor lock-in

## Decision
**Chọn pgvector** cho giai đoạn đầu.

Lý do: Team nhỏ, tránh infrastructure phức tạp. pgvector đủ cho
< 1M vectors. Có thể migrate sang Qdrant khi cần.

## Consequences
- ✅ Đơn giản hóa infrastructure
- ✅ Không cần sync data giữa 2 DBs
- ⚠️ Cần monitor performance khi data grow
- ⚠️ Migration plan cần nếu scale lên > 1M vectors
```

### 2.3 ADR Numbering
```
docs/adr/
├── 001-vector-database.md
├── 002-authentication-strategy.md
├── 003-ai-provider-selection.md
└── 004-monorepo-tooling.md
```

---

## ✅ PHASE 3: CODE DOCUMENTATION

### 3.1 Khi Nào Cần Comment
```typescript
// ✅ GOOD: Giải thích WHY, không WHAT
// Using debounce here because rapid typing triggers too many AI requests,
// which would exceed rate limits and increase cost significantly
const debouncedSearch = debounce(searchWithAI, 500)

// ❌ BAD: Mô tả cái đang rõ ràng từ code
// Set debounce delay to 500ms
const debouncedSearch = debounce(search, 500)

// ✅ GOOD: Complex algorithm cần explanation
// Two-pointer technique: O(n) time instead of naive O(n²)
function findPair(arr: number[], target: number) { ... }

// ✅ GOOD: Business rule không rõ ràng từ code
// Users on free tier get 100 AI credits/month,
// but credits reset on signup anniversary, not calendar month
const creditsRemaining = calculateRemainingCredits(user)
```

### 3.2 JSDoc / Docstring (Khi Cần)
```typescript
/**
 * Generates an AI response with RAG-enhanced context.
 * 
 * @param query - User's input message
 * @param conversationId - Existing conversation ID, or null for new conversation
 * @param options.maxTokens - Maximum tokens in response (default: 1000)
 * @param options.useCache - Whether to use semantic cache (default: true)
 * @returns Async generator yielding response chunks for streaming
 * @throws {RateLimitError} When user exceeds their AI usage quota
 * @throws {ProviderError} When AI provider is unavailable
 * 
 * @example
 * for await (const chunk of generateResponse('Hello', null)) {
 *   process.stdout.write(chunk)
 * }
 */
async function* generateResponse(
  query: string,
  conversationId: string | null,
  options: GenerateOptions = {}
): AsyncGenerator<string> { ... }
```

### 3.3 Code Documentation Checklist
- [ ] Public APIs có JSDoc/docstring
- [ ] Complex business logic có comment giải thích WHY
- [ ] Magic numbers được đặt tên constant + comment nếu cần
- [ ] Deprecated code có `@deprecated` + replacement
- [ ] TODO/FIXME có ticket number: `// TODO(TICKET-123): Fix this`

---

## ✅ PHASE 4: API DOCUMENTATION

### 4.1 API Docs Checklist
- [ ] OpenAPI 3.0 spec (auto-generated từ code khi có thể)
- [ ] Mỗi endpoint: description, parameters, request body, all responses
- [ ] Request/response examples (realistic, not "string"/"number")
- [ ] Error codes đầy đủ với mô tả
- [ ] Authentication documented
- [ ] Rate limits documented
- [ ] Changelog: mọi breaking/non-breaking changes

### 4.2 AI Endpoint Documentation Đặc Thù
```yaml
/api/v1/ai/chat:
  post:
    summary: Send a message to AI assistant
    description: |
      Sends a user message and returns a streaming AI response.
      Uses RAG to enhance responses with relevant knowledge base content.
      
      **Cost**: ~500-2000 input tokens + response tokens per request
      **Rate limit**: 60 requests/minute per user
      **Streaming**: Returns Server-Sent Events
      
    x-ai-config:
      model: claude-sonnet-4
      max_tokens: 1000
      temperature: 0.7
      uses_rag: true
```

---

## ✅ PHASE 5: AI CONTEXT DOCUMENTATION

### 5.1 Tại Sao AI Context Docs Quan Trọng
- AI assistants (Copilot, Claude) cần context về project để suggest tốt hơn
- New developers onboard nhanh hơn khi AI có context
- Prompt engineering cần domain knowledge

### 5.2 CLAUDE.md / .cursorrules (Project AI Config)
```markdown
# CLAUDE.md — Project Context for AI Assistants

## Project Overview
[Tên dự án] là gì, làm gì, target users là ai.

## Tech Stack
- Language: TypeScript (strict mode)
- Framework: Next.js 14 (App Router), Express
- Database: PostgreSQL với Prisma ORM
- AI: Anthropic Claude API, pgvector

## Architecture
Clean Architecture: domain → application → infrastructure → interfaces
Monorepo với Turborepo: apps/web, apps/api, packages/*

## Coding Conventions
- Prefer functional style, pure functions khi có thể
- Error handling: Result type pattern (not try-catch everywhere)
- Async: always async/await, never .then() chains
- Testing: Vitest cho unit, Playwright cho E2E

## Domain Terminology
- "Workspace": organization-level container
- "Project": sub-unit của workspace
- "AI Credits": usage currency cho AI features

## Key Patterns Used
- Repository pattern cho data access
- Domain events cho side effects
- Feature flags (LaunchDarkly)
- Semantic caching cho AI responses

## Do NOT do
- Don't put business logic in route handlers
- Don't use `any` TypeScript type
- Don't call AI API directly, always use AIService wrapper
- Don't commit console.log statements
```

---

## ✅ PHASE 6: CHANGELOG & VERSIONING

### 6.1 CHANGELOG.md Format (Keep a Changelog)
```markdown
# Changelog

## [Unreleased]

## [1.2.0] - 2025-01-20
### Added
- AI chat feature với streaming support
- Semantic caching để giảm LLM costs

### Changed
- Improved RAG retrieval accuracy với reranking

### Fixed
- Fixed N+1 query trong user listing endpoint

### Security
- Updated dependencies để fix CVE-2024-XXXX

## [1.1.0] - 2025-01-01
...
```

---

## 🔴 DOCUMENTATION RED FLAGS

- [ ] ❌ README "Getting Started" không hoạt động (outdated)
- [ ] ❌ Không có ADR → mọi quyết định là mystery
- [ ] ❌ API docs không đồng bộ với code
- [ ] ❌ Prompt templates không có version/documentation
- [ ] ❌ TODO comments không có ticket number → sẽ bị quên mãi mãi
- [ ] ❌ Docs chỉ mô tả WHAT, không giải thích WHY
