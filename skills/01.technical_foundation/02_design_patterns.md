# 02 — DESIGN PATTERNS CHECKLIST
> SOLID, Clean Code, Patterns phổ biến trong dự án hiện đại

---

## ✅ PHASE 1: NGUYÊN TẮC NỀN TẢNG (SOLID)

### S — Single Responsibility Principle
- [ ] Mỗi class/module chỉ có **một lý do để thay đổi**
- [ ] Functions < 30 lines, làm đúng 1 việc
- [ ] Tách biệt: data fetching / business logic / presentation
- [ ] Kiểm tra: nếu đặt tên khó → đang làm quá nhiều thứ

### O — Open/Closed Principle
- [ ] Mở để **extend**, đóng để **modify**
- [ ] Dùng Strategy pattern thay vì `if/else` mở rộng
- [ ] Plugin/handler system cho AI providers (dễ thêm provider mới)
- [ ] Feature flags thay vì sửa code cũ

### L — Liskov Substitution Principle
- [ ] Subclass có thể thay thế parent class mà không làm hỏng behavior
- [ ] Interfaces/abstract classes định nghĩa contract rõ ràng
- [ ] Không override method để throw exception "not supported"

### I — Interface Segregation Principle
- [ ] Interface nhỏ, specific, không "fat interfaces"
- [ ] Client không bị buộc implement method không cần
- [ ] AI provider interface: tách `chat()` / `embed()` / `generateImage()`

### D — Dependency Inversion Principle
- [ ] High-level modules không phụ thuộc low-level modules
- [ ] Cả hai phụ thuộc vào abstractions (interfaces)
- [ ] Dùng Dependency Injection (DI containers)
- [ ] LLM client được inject, không hard-code OpenAI/Anthropic

---

## ✅ PHASE 2: CLEAN CODE PRINCIPLES

### 2.1 Naming
- [ ] Tên biến/function: ý nghĩa, cần comment giải thích rõ ràng ngắn gọn (tiếng anh hoặc tiếng việt tùy vào dự án) 
- [ ] Boolean: dùng prefix `is`, `has`, `can`, `should`
- [ ] Functions: verb + noun (`getUserById`, `sendWelcomeEmail`)
- [ ] Tránh: `data`, `info`, `temp`, `x`, `obj`, `manager` (quá chung)
- [ ] Magic numbers → đặt thành constants có tên

### 2.2 Functions
- [ ] Pure functions khi có thể (predictable, testable)
- [ ] Tối đa 3 đến 5 parameters → dùng object nếu nhiều hơn
- [ ] Không có side effects ẩn
- [ ] Early return thay vì nested if

### 2.3 Error Handling
- [ ] Định nghĩa custom Error classes có hierarchy
- [ ] Không bao giờ `catch` rồi im lặng (Có thể logs hoặc phải rethrow có chủ đích nếu như tồn lại bussines logic chưa rõ ràng)
- [ ] Error messages: đủ context để debug
- [ ] Phân biệt: Operational errors (expected) vs Programmer errors (bugs)

---

## ✅ PHASE 3: DESIGN PATTERNS THEO NHÓM

### 3.1 Creational Patterns

#### Factory Pattern ✅ (Rất phổ biến với AI)
```
Dùng khi: Tạo object mà không biết trước class cụ thể
Ví dụ AI: LLMProviderFactory.create('openai' | 'anthropic' | 'gemini')
```
- [ ] Áp dụng cho: AI providers, database adapters, notification senders

#### Singleton Pattern ⚠️ (Dùng cẩn thận)
```
Dùng khi: Cần đúng 1 instance (config, connection pool)
Tránh: Overuse → khó test, hidden dependencies
```
- [ ] Chỉ dùng cho: DB connection pool, config service, logger

#### Builder Pattern ✅
```
Dùng khi: Tạo object phức tạp step-by-step
Ví dụ AI: PromptBuilder().withContext().withExamples().withConstraints().build()
```
- [ ] Áp dụng cho: Query builder, Prompt builder, Request builder

### 3.2 Structural Patterns

#### Repository Pattern ✅ (Bắt buộc)
```
Dùng khi: Tách data access khỏi business logic
```
- [ ] Mọi data access đi qua Repository interface
- [ ] Business logic không biết đến SQL/ORM cụ thể
- [ ] Dễ mock trong tests

#### Adapter Pattern ✅
```
Dùng khi: Kết nối interfaces không tương thích
Ví dụ: Wrap Stripe API → PaymentGateway interface
```
- [ ] Wrap mọi third-party service qua Adapter
- [ ] Wrap AI SDK (Vercel AI SDK, LangChain) qua adapter riêng

#### Facade Pattern ✅
```
Dùng khi: Đơn giản hóa subsystem phức tạp
Ví dụ: AIService facade che đi RAG + embedding + rerank logic
```
- [ ] API controllers gọi Facade, không gọi thẳng domain logic

#### Decorator Pattern ✅
```
Dùng khi: Thêm behavior mà không sửa class gốc
Ví dụ: LoggingRepository, CachingRepository, RetryingLLMClient
```
- [ ] Rate limiting decorator cho LLM calls
- [ ] Caching decorator cho expensive operations

### 3.3 Behavioral Patterns

#### Strategy Pattern ✅ (Rất quan trọng)
```
Dùng khi: Nhiều algorithm cho cùng 1 behavior
Ví dụ: EmbeddingStrategy (OpenAI | Cohere | local)
```
- [ ] Áp dụng cho: AI providers, payment methods, notification channels

#### Observer Pattern ✅
```
Dùng khi: Event-driven, nhiều subscriber
Ví dụ: UserCreated event → gửi email + tạo AI profile + analytics
```
- [ ] Domain events cho decoupling
- [ ] AI pipeline events (tokenUsed, requestFailed, cacheHit)

#### Chain of Responsibility ✅ (Middleware)
```
Dùng khi: Request đi qua nhiều handler
Ví dụ: AI request → auth → rate limit → content filter → LLM → response filter
```
- [ ] Middleware pipeline cho AI requests
- [ ] Validation chain

#### Command Pattern ✅
```
Dùng khi: Encapsulate action, undo/redo, queue
Ví dụ: AI task queue, background jobs
```
- [ ] Áp dụng cho: Job queue, undo operations

---

## ✅ PHASE 4: PATTERNS ĐẶC THÙ AI-ERA

### 4.1 AI-Specific Patterns
- [ ] **RAG Pattern**: Retrieve → Augment → Generate
- [ ] **Prompt Template Pattern**: versioned, parameterized prompts
- [ ] **Output Parser Pattern**: validate + parse LLM output → typed objects
- [ ] **Fallback Chain**: GPT-4o → Claude → Gemini → cached response
- [ ] **Human-in-the-Loop**: AI draft → human review → AI refine
- [ ] **Agentic Loop**: Plan → Act → Observe → Reflect → Repeat
- [ ] **Memory Pattern**: Short-term (context window) + Long-term (vector DB)

### 4.2 Resilience Patterns
- [ ] **Circuit Breaker**: tự động ngắt khi service fail liên tục
- [ ] **Retry with Exponential Backoff**: cho LLM API calls
- [ ] **Bulkhead**: cô lập AI calls khỏi business logic
- [ ] **Timeout**: mọi external call đều có timeout

---

## ✅ PHASE 5: ANTI-PATTERNS CẦN TRÁNH

- [ ] ❌ **God Object**: 1 class biết/làm tất cả mọi thứ
- [ ] ❌ **Spaghetti Code**: logic rải rác, không có cấu trúc
- [ ] ❌ **Golden Hammer**: áp dụng 1 pattern cho mọi vấn đề
- [ ] ❌ **Premature Optimization**: tối ưu trước khi có vấn đề thực
- [ ] ❌ **Cargo Cult**: copy pattern mà không hiểu tại sao
- [ ] ❌ **Anemic Domain Model**: domain chỉ có data, không có behavior
- [ ] ❌ **Prompt Injection Vulnerability**: không sanitize user input trước khi đưa vào prompt

---

## 🔍 CHECKLIST REVIEW PATTERN

Trước khi merge code, hỏi:
- [ ] Class này có nhiều hơn 1 lý do để thay đổi không?
- [ ] Có thể thêm feature mới mà không sửa code cũ không?
- [ ] Business logic có bị rò rỉ ra ngoài domain layer không?
- [ ] Third-party dependency có được wrap qua interface không?
- [ ] Nếu đổi AI provider, cần sửa bao nhiêu file?
