# 05 — API DESIGN CHECKLIST
> REST, GraphQL, WebSocket, versioning, contracts, documentation

---

## ✅ PHASE 1: CHỌN API STYLE

### 1.1 REST vs GraphQL vs tRPC
| Tiêu chí | REST | GraphQL | tRPC |
|----------|------|---------|------|
| Use case | Public API, simple | Flexible queries | Full-stack TS |
| Overfetching | Có thể | Giải quyết | Giải quyết |
| Type safety | Manual | Code-gen | Automatic |
| Learning curve | Thấp | Cao | Trung bình |
| Caching | Dễ (HTTP cache) | Phức tạp | Per-query |
| Team fit | Mọi team | GraphQL-experienced | TypeScript team |

- [ ] REST: khi có third-party consumers, public API
- [ ] tRPC: khi full-stack TypeScript, internal API only
- [ ] GraphQL: khi client cần flexible queries, đa nền tảng

---

## ✅ PHASE 2: REST API DESIGN

### 2.1 URL Structure
```
GET    /api/v1/users              → List users
POST   /api/v1/users              → Create user
GET    /api/v1/users/:id          → Get user
PATCH  /api/v1/users/:id          → Update user (partial)
PUT    /api/v1/users/:id          → Replace user (full)
DELETE /api/v1/users/:id          → Delete user

Nested resources:
GET    /api/v1/users/:id/posts    → User's posts
POST   /api/v1/users/:id/posts    → Create post for user

Actions (khi không fit CRUD):
POST   /api/v1/users/:id/activate
POST   /api/v1/payments/:id/refund
POST   /api/v1/ai/generate        → AI operations
```

### 2.2 Naming Rules
- [ ] Nouns, không dùng verbs trong URL (`/users` không phải `/getUsers`)
- [ ] Lowercase, kebab-case (`/ai-conversations`, không phải `/aiConversations`)
- [ ] Số nhiều cho collections (`/users`)
- [ ] Không trailing slash
- [ ] Không include format trong URL (`/users.json` → dùng Accept header)

### 2.3 HTTP Status Codes Chuẩn
```
200 OK              → Thành công, có body
201 Created         → Tạo thành công (POST)
204 No Content      → Thành công, không có body (DELETE)
400 Bad Request     → Invalid input từ client
401 Unauthorized    → Chưa authenticate
403 Forbidden       → Đã auth nhưng không có quyền
404 Not Found       → Resource không tồn tại
409 Conflict        → Conflict (duplicate, version mismatch)
422 Unprocessable   → Validation failed
429 Too Many Reqs   → Rate limit exceeded
500 Internal Error  → Server error
503 Unavailable     → Service down (maintenance, AI provider down)
```

### 2.4 Request/Response Format
```json
// Success Response
{
  "data": { ... },         // Actual payload
  "meta": {                // Pagination, etc.
    "page": 1,
    "limit": 20,
    "total": 150,
    "hasMore": true
  }
}

// Error Response
{
  "error": {
    "code": "VALIDATION_ERROR",    // Machine-readable code
    "message": "Email is invalid", // Human-readable message
    "details": [                   // Field-level errors
      { "field": "email", "message": "Invalid format" }
    ],
    "requestId": "req_abc123"      // For support/tracing
  }
}
```
- [ ] Response format nhất quán toàn bộ API
- [ ] Error codes là enum, được document rõ
- [ ] `requestId` trong mọi response (tracing)

---

## ✅ PHASE 3: API VERSIONING

### 3.1 Versioning Strategy
- [ ] **URL versioning** (khuyến nghị): `/api/v1/`, `/api/v2/`
- [ ] Header versioning: `API-Version: 2024-01-01`
- [ ] Query param: `/api/users?version=2` (ít dùng)

### 3.2 Versioning Rules
- [ ] V1 phải stable ít nhất 12 tháng sau khi V2 launch
- [ ] Deprecation notice: 6 tháng trước khi sunset
- [ ] Breaking changes chỉ trong major version mới
- [ ] Non-breaking changes (thêm fields) trong cùng version

### 3.3 Breaking vs Non-Breaking Changes
```
NON-BREAKING (an toàn):
✅ Thêm optional fields vào response
✅ Thêm optional request fields
✅ Thêm new endpoints
✅ Thêm new enum values (cẩn thận!)

BREAKING (cần version mới):
❌ Remove/rename fields
❌ Đổi kiểu dữ liệu
❌ Đổi behavior logic
❌ Remove endpoints
❌ Thêm required fields
```

---

## ✅ PHASE 4: AI-SPECIFIC API DESIGN

### 4.1 Streaming Responses
```
GET /api/v1/ai/chat (với Accept: text/event-stream)

// Server-Sent Events format:
data: {"delta": "Hello", "type": "text"}
data: {"delta": " world", "type": "text"}
data: {"type": "done", "usage": {"input_tokens": 10, "output_tokens": 5}}
data: [DONE]
```
- [ ] Streaming cho mọi LLM generation endpoint
- [ ] Proper SSE format với event types
- [ ] Graceful degradation khi browser không support streaming
- [ ] Timeout handling (stream bị hang)

### 4.2 AI Job Queue (Long-running tasks)
```
// Submit job
POST /api/v1/ai/jobs
Response: { "jobId": "job_123", "status": "queued" }

// Poll status
GET /api/v1/ai/jobs/:jobId
Response: { "status": "processing", "progress": 45 }

// Webhook callback (khi hoàn thành)
POST {webhook_url}
Body: { "jobId": "job_123", "status": "done", "result": {...} }
```
- [ ] Async jobs cho AI tasks > 10 giây
- [ ] Webhook hoặc WebSocket cho notification

---

## ✅ PHASE 5: SECURITY & RATE LIMITING

### 5.1 Authentication
- [ ] JWT với short expiry (15 phút access token)
- [ ] Refresh token rotation
- [ ] API Keys cho service-to-service (không dùng JWT)
- [ ] Rate limit separate cho auth endpoints (brute force prevention)

### 5.2 Rate Limiting
```
Global: 1000 req/min per IP
Authenticated: 5000 req/min per user
AI endpoints: 60 req/min per user (cost protection)
Auth endpoints: 10 req/min per IP

Headers returned:
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 59
X-RateLimit-Reset: 1640000000
```

### 5.3 Input Validation
- [ ] Validate mọi input ở API layer (Zod / Joi / Pydantic)
- [ ] Max length cho string inputs
- [ ] File upload: type, size limits
- [ ] Sanitize trước khi đưa vào prompt AI

---

## ✅ PHASE 6: API DOCUMENTATION

- [ ] OpenAPI 3.0 spec auto-generated từ code
- [ ] Swagger UI / Scalar cho interactive docs
- [ ] Mỗi endpoint có: description, params, request body, responses, examples
- [ ] Error codes documented đầy đủ
- [ ] Authentication flow documented
- [ ] Changelog cho API changes
- [ ] Postman collection / Bruno collection trong repo

---

## ✅ PHASE 7: PAGINATION & FILTERING

### 7.1 Pagination
```
// Cursor-based (recommended cho large datasets):
GET /api/v1/users?limit=20&cursor=eyJpZCI6MTIzfQ

// Offset-based (simple, nhưng scaling issue):
GET /api/v1/users?page=2&limit=20
```

### 7.2 Filtering & Sorting
```
GET /api/v1/users?role=admin&is_active=true
GET /api/v1/users?sort=created_at:desc,name:asc
GET /api/v1/users?search=john
GET /api/v1/posts?created_after=2024-01-01&created_before=2024-12-31
```
- [ ] Filter params whitelisted (không cho filter mọi column)
- [ ] Sort fields whitelisted
- [ ] Full-text search qua search param

---

## 🔴 API RED FLAGS

- [ ] ❌ Trả về 200 OK cho error responses
- [ ] ❌ Expose internal error details (stack trace) ra client
- [ ] ❌ Không validate input → SQL injection, prompt injection
- [ ] ❌ Không có rate limiting → DDoS, cost explosion
- [ ] ❌ Versioning trong query param (không stable)
- [ ] ❌ Không có requestId → không thể debug support tickets
