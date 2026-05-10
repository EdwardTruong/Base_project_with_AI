# 13 — PERFORMANCE CHECKLIST
> Frontend, Backend, Database, AI Cost Optimization, Monitoring

---

## ✅ PHASE 1: BACKEND PERFORMANCE

### 1.1 API Response Time Targets
| Endpoint Type | Target | Acceptable | Action Needed |
|--------------|--------|-----------|---------------|
| Simple CRUD | < 100ms | < 300ms | > 300ms |
| Complex query | < 500ms | < 1s | > 1s |
| AI (streaming) | < 500ms TTFB | < 1s TTFB | > 1s TTFB |
| AI (batch) | < 5s | < 10s | > 10s |
| File upload | < 2s | < 5s | > 5s |

### 1.2 Database Performance
- [ ] EXPLAIN ANALYZE cho mọi slow query (> 100ms)
- [ ] N+1 queries được eliminate (eager loading / DataLoader)
- [ ] Pagination: cursor-based, không OFFSET large datasets
- [ ] Connection pooling configured đúng (PgBouncer hoặc built-in)
- [ ] Read replicas cho read-heavy operations
- [ ] Slow query log enabled và monitored
- [ ] Index coverage cho common queries
- [ ] Avoid `SELECT *` → chỉ select columns cần thiết

### 1.3 Caching Strategy
```
Layer 1: In-memory (process)
- Config, lookup tables, frequently-read static data
- TTL: minutes to hours

Layer 2: Redis
- Session data, rate limit counters
- Computed results (reports, aggregations)
- AI semantic cache
- TTL: minutes to days

Layer 3: CDN (Cloudflare)
- Static assets, images
- Public API responses (Cache-Control headers)
- TTL: hours to days
```
- [ ] Cache hit rate > 80% cho cacheable endpoints
- [ ] Cache invalidation strategy (tag-based hoặc time-based)
- [ ] Không cache sensitive/personalized data ở CDN

### 1.4 Async Processing
- [ ] Heavy tasks chuyển sang background jobs (BullMQ, Celery)
- [ ] Email sending: always async
- [ ] AI inference jobs: queue-based khi không cần real-time
- [ ] Webhooks: queue và retry
- [ ] Job priority levels (critical vs normal vs bulk)

---

## ✅ PHASE 2: FRONTEND PERFORMANCE

### 2.1 Core Web Vitals Targets
| Metric | Good | Needs Improvement | Poor |
|--------|------|-------------------|------|
| LCP (Largest Contentful Paint) | < 2.5s | 2.5-4s | > 4s |
| FID / INP (Interaction to Next Paint) | < 200ms | 200-500ms | > 500ms |
| CLS (Cumulative Layout Shift) | < 0.1 | 0.1-0.25 | > 0.25 |
| TTFB (Time to First Byte) | < 800ms | 800ms-1.8s | > 1.8s |

### 2.2 Bundle Optimization
- [ ] Code splitting: lazy load routes và heavy components
- [ ] Tree shaking: chỉ import những gì dùng
- [ ] Bundle analyzer chạy định kỳ (webpack-bundle-analyzer)
- [ ] Dynamic imports cho heavy AI/chart libraries
- [ ] Third-party scripts: async/defer load
- [ ] Font optimization: font-display: swap, self-hosted

### 2.3 Image Optimization
- [ ] WebP/AVIF format thay vì PNG/JPEG
- [ ] Responsive images (srcset)
- [ ] Lazy loading cho images below the fold
- [ ] Image CDN (Cloudinary, Imgix) hoặc Next.js Image
- [ ] Explicit width/height để tránh CLS
- [ ] SVG cho icons và illustrations

### 2.4 Next.js-specific
- [ ] Server Components cho data-fetching (giảm JS bundle)
- [ ] Streaming với Suspense cho slow data
- [ ] ISR (Incremental Static Regeneration) cho semi-static pages
- [ ] Route prefetching configuration
- [ ] Edge runtime cho global performance

---

## ✅ PHASE 3: AI COST OPTIMIZATION (Quan trọng!)

### 3.1 Cost Monitoring
```
Tracking per:
- Feature (chat vs extraction vs search)
- User tier (free vs paid)
- Model used
- Time period (daily/monthly)

Alerts:
- Daily cost > $X → notify
- Single request > $Y → log + investigate
- Monthly on pace to exceed budget → warn at 80%
```

### 3.2 Prompt Cost Optimization
- [ ] Measure token count trước khi send
- [ ] Trim conversation history (sliding window)
- [ ] Remove whitespace/formatting từ prompts
- [ ] System prompt caching (Anthropic prompt caching)
- [ ] Batch requests khi có thể
- [ ] Compression cho long contexts

### 3.3 Semantic Caching
```typescript
// Semantic cache: nếu query tương tự → trả về cached response
async function cachedLLMCall(userMessage: string) {
  const queryEmbedding = await embed(userMessage)
  const cached = await vectorCache.findSimilar(queryEmbedding, threshold: 0.95)
  
  if (cached) {
    metrics.trackCacheHit()
    return cached.response
  }
  
  const response = await llm.generate(userMessage)
  await vectorCache.store(queryEmbedding, response)
  return response
}
```
- [ ] Similarity threshold phù hợp (0.90-0.97)
- [ ] Cache TTL theo domain (facts: dài, news: ngắn)
- [ ] Measure cache hit rate và cost savings

### 3.4 Model Routing
```
Simple queries (FAQ, greetings) → GPT-4o-mini / Haiku
Medium complexity → GPT-4o / Claude Sonnet  
High complexity (analysis, code) → GPT-4o / Claude Opus
Embeddings → text-embedding-3-small
Classification → Fine-tuned smaller model
```
- [ ] Router logic implemented và tested
- [ ] Monitor model distribution over time

### 3.5 AI Cost Budget
- [ ] Free tier limit per user (request count hoặc token count)
- [ ] Paid tier with usage-based pricing
- [ ] Hard cap per user per day (không cho chi tiêu vô hạn)
- [ ] Cost attribution per feature

---

## ✅ PHASE 4: MONITORING & OBSERVABILITY

### 4.1 Three Pillars of Observability

#### Metrics (Số liệu)
- [ ] Request rate (RPS per endpoint)
- [ ] Error rate (% 4xx, 5xx)
- [ ] Latency (p50, p95, p99)
- [ ] Resource utilization (CPU, memory, disk)
- [ ] Business metrics (users, AI calls, revenue)
- [ ] AI-specific: token usage, cost/day, cache hit rate

#### Logs (Nhật ký)
- [ ] Structured logging (JSON format)
- [ ] Log levels used correctly (ERROR, WARN, INFO, DEBUG)
- [ ] Request ID trong mọi log line
- [ ] PII không trong logs
- [ ] Centralized log aggregation (ELK, Loki, CloudWatch)
- [ ] Log retention policy (90 days minimum)

#### Traces (Phân tán)
- [ ] Distributed tracing (OpenTelemetry)
- [ ] Trace spans cho DB queries, external calls, AI calls
- [ ] Correlation ID qua toàn bộ request chain
- [ ] LLM request traces (Langfuse / LangSmith)

### 4.2 Alerting Strategy
```
P0 Alert (PagerDuty, immediate):
- Error rate > 5%
- Service down (no health check response)
- AI cost spike > 10x normal

P1 Alert (Slack, within 15 min):
- Error rate > 1%
- Latency p99 > 2x baseline
- AI provider error rate > 5%

P2 Alert (Email/Slack, next business day):
- Slow performance trend
- High memory utilization
- AI cost approaching budget
```

### 4.3 Dashboards Cần Có
- [ ] **System Health**: error rate, latency, uptime
- [ ] **AI Operations**: LLM calls, cost, cache, quality
- [ ] **Business Metrics**: DAU, feature usage, conversion
- [ ] **Database**: query performance, connection pool
- [ ] **Security**: failed auth, rate limit hits

---

## ✅ PHASE 5: LOAD TESTING

### 5.1 Load Testing Checklist (Trước Release)
- [ ] Define baseline performance từ staging
- [ ] Test với expected peak load (N concurrent users)
- [ ] Test với 3x peak (spike test)
- [ ] Identify bottlenecks trước khi hit production
- [ ] Test AI endpoints với concurrent requests

### 5.2 Load Testing Tools
- [ ] **k6**: scripted load tests, CI integration
- [ ] **Artillery**: easy YAML-based, HTTP + WebSocket
- [ ] **Locust**: Python-based, good for complex scenarios

---

## 🔴 PERFORMANCE RED FLAGS

- [ ] ❌ Không có monitoring trên production
- [ ] ❌ AI calls mà không có cost tracking
- [ ] ❌ Database queries không có index (EXPLAIN ANALYZE!)
- [ ] ❌ Synchronous external API calls trong request chain
- [ ] ❌ Frontend bundle > 1MB (initial load)
- [ ] ❌ Không có caching cho repeated expensive operations
- [ ] ❌ AI cost không có per-user cap
