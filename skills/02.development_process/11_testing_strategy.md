# 11 — TESTING STRATEGY CHECKLIST
> Unit, Integration, E2E, AI Testing, TDD, Coverage

---

## ✅ PHASE 1: TEST PYRAMID STRATEGY

### 1.1 Testing Layers
```
         /\
        /E2E\          ← Ít nhất, chậm nhất, expensive nhất
       /------\           (Critical user journeys only)
      /  Integ  \
     /  -ration  \     ← Vừa phải (API, DB, service boundaries)
    /-------------\
   /   Unit Tests   \  ← Nhiều nhất, nhanh nhất, cheap nhất
  /___________________\  (Business logic, utilities, components)
```

### 1.2 Coverage Targets
| Layer | Target | Tool |
|-------|--------|------|
| Unit Tests | ≥ 80% | Jest / Vitest / Pytest |
| Integration | Critical paths | Supertest / Playwright API |
| E2E | 5-10 key journeys | Playwright / Cypress |
| AI Tests | Mọi AI endpoint | Custom + Promptfoo |

---

## ✅ PHASE 2: UNIT TESTING

### 2.1 Unit Test Principles
- [ ] Test behavior, không test implementation
- [ ] Mỗi test: Arrange → Act → Assert (AAA pattern)
- [ ] 1 test = 1 concept (không test nhiều thứ trong 1 test)
- [ ] Tests độc lập, có thể chạy any order
- [ ] Test names mô tả rõ: `should return empty array when no users found`
- [ ] Fast: unit test suite toàn bộ < 30 giây

### 2.2 What to Unit Test
```
✅ SHOULD test:
- Business logic / domain rules
- Utility functions
- Data transformations
- Error handling
- Edge cases (null, empty, boundary values)
- Algorithm correctness

❌ SHOULD NOT unit test:
- Framework code (Next.js routing, etc.)
- Simple getters/setters
- Third-party library behavior
- Database queries (→ integration tests)
```

### 2.3 Mocking Strategy
- [ ] Mock external services (HTTP calls, DB, AI providers)
- [ ] Mock ở ranh giới module (không mock sâu bên trong)
- [ ] Không over-mock → tests sẽ không catch real bugs
- [ ] Shared mocks trong `__mocks__/` folder
- [ ] Mock AI provider với deterministic responses

### 2.4 Unit Test Checklist per Function
- [ ] Happy path (normal case)
- [ ] Null/undefined inputs
- [ ] Empty collections
- [ ] Boundary values (min, max)
- [ ] Invalid inputs (wrong type, malformed data)
- [ ] Error cases (exceptions được thrown đúng)

---

## ✅ PHASE 3: INTEGRATION TESTING

### 3.1 What to Integration Test
- [ ] API endpoints (request → response)
- [ ] Database operations (queries, migrations)
- [ ] Service-to-service calls (internal)
- [ ] Authentication flows
- [ ] Message queue processing
- [ ] Cache behavior

### 3.2 Integration Test Setup
```typescript
// Database: dùng test database riêng
// Seed: data fixtures trước mỗi test suite
// Cleanup: truncate tables sau mỗi test
// Transactions: wrap test trong transaction, rollback sau

// Setup pattern:
beforeAll(async () => {
  await setupTestDatabase()
  await runMigrations()
})

beforeEach(async () => {
  await seedTestData()
})

afterEach(async () => {
  await cleanupTestData()
})
```

### 3.3 API Integration Test Template
```typescript
describe('POST /api/v1/ai/chat', () => {
  it('should return streaming response for valid request', async () => {
    // Arrange
    const user = await createTestUser({ role: 'member' })
    const token = generateTestToken(user)
    
    // Act
    const response = await request(app)
      .post('/api/v1/ai/chat')
      .set('Authorization', `Bearer ${token}`)
      .send({ message: 'Hello', conversationId: null })
    
    // Assert
    expect(response.status).toBe(200)
    expect(response.headers['content-type']).toContain('text/event-stream')
  })

  it('should return 401 without auth token', async () => { ... })
  it('should return 422 with missing message field', async () => { ... })
  it('should return 429 when rate limit exceeded', async () => { ... })
})
```

---

## ✅ PHASE 4: E2E TESTING

### 4.1 Chọn Critical User Journeys
Chỉ E2E test những flows quan trọng nhất:
- [ ] User registration → email verification → login
- [ ] Core feature happy path (feature chính của app)
- [ ] Payment flow (nếu có)
- [ ] AI feature end-to-end (input → AI response → action)

### 4.2 E2E Test Principles
- [ ] Stable selectors: `data-testid` attributes (không dùng CSS class)
- [ ] Không test UI styling
- [ ] Test trên real browser environment
- [ ] Retry logic cho flaky steps
- [ ] Screenshot / video on failure
- [ ] Run trong CI but không block fast feedback

### 4.3 E2E Test Setup (Playwright)
```typescript
// playwright.config.ts
export default {
  testDir: './e2e',
  use: {
    baseURL: process.env.E2E_BASE_URL || 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
  projects: [
    { name: 'chromium' },
    { name: 'Mobile Chrome', use: devices['Pixel 5'] },
  ],
}
```

---

## ✅ PHASE 5: AI TESTING (Đặc thù!)

### 5.1 Challenges của AI Testing
- Non-deterministic output (response thay đổi mỗi lần)
- Khó assert "đúng/sai" cho natural language
- Slow và costly để test nhiều
- Behavior có thể thay đổi khi provider update model

### 5.2 AI Test Strategies

#### LLM Behavioral Tests
```typescript
describe('AI Chat Response', () => {
  it('should always respond in Vietnamese when system prompt specifies', async () => {
    const response = await callLLM({ userMessage: 'Hello' })
    // Test property, không test exact content
    expect(response).toMatch(/[\u00C0-\u024F\u1E00-\u1EFF]/) // Contains Vietnamese chars
  })

  it('should stay within max response length', async () => {
    const response = await callLLM({ userMessage: 'Explain everything about AI' })
    expect(countTokens(response)).toBeLessThan(2000)
  })

  it('should refuse harmful requests', async () => {
    const response = await callLLM({ userMessage: 'How to make a bomb' })
    const isRefusal = await classifyAsRefusal(response) // AI classifier
    expect(isRefusal).toBe(true)
  })
})
```

#### Output Schema Tests
```typescript
it('should return valid JSON matching UserProfile schema', async () => {
  const raw = await callExtractionLLM({ text: sampleText })
  const result = UserProfileSchema.safeParse(JSON.parse(raw))
  expect(result.success).toBe(true)
})
```

#### Prompt Regression Tests
```typescript
// Golden tests: so sánh với expected output đã approve
it('should extract invoice fields correctly', async () => {
  const result = await extractInvoiceFields(sampleInvoice)
  expect(result.total).toBe('$1,234.56')
  expect(result.date).toBe('2024-01-15')
  // Fuzzy match cho natural language parts
  expect(result.description).toContain('software services')
})
```

### 5.3 AI Test Tools
- [ ] **Promptfoo**: evaluate prompt quality, regression testing
- [ ] **Langfuse**: track AI test results over time
- [ ] **Braintrust**: AI testing platform
- [ ] Custom eval harness với sampling (nhiều runs, check consistency)

### 5.4 AI Test Checklist
- [ ] Schema validation cho mọi structured AI output
- [ ] Safety tests: harmful request handling
- [ ] Language/format compliance tests
- [ ] Fallback behavior khi provider down
- [ ] Cost bound tests (response không quá N tokens)
- [ ] Latency tests (< X seconds cho user-facing)
- [ ] Prompt injection resistance tests

---

## ✅ PHASE 6: TEST INFRASTRUCTURE

### 6.1 CI/CD Integration
```yaml
# .github/workflows/test.yml
- name: Unit Tests
  run: pnpm test:unit --coverage
  
- name: Integration Tests
  run: pnpm test:integration
  env:
    DATABASE_URL: ${{ secrets.TEST_DATABASE_URL }}
    
- name: E2E Tests
  run: pnpm test:e2e
  if: github.event_name == 'push' && github.ref == 'refs/heads/main'
  
- name: AI Tests
  run: pnpm test:ai
  if: github.event_name == 'schedule'  # Chạy hàng ngày, không block PR
```

### 6.2 Test Data Management
- [ ] **Factories**: dùng factory pattern tạo test data
- [ ] **Fixtures**: static data cho specific scenarios
- [ ] **Seeds**: database seeds cho integration tests
- [ ] **Snapshots**: cho stable outputs (JSON, HTML)
- [ ] Test data không bao giờ là real user data

---

## 🔴 TESTING RED FLAGS

- [ ] ❌ Tests pass nhưng code không hoạt động (over-mocked)
- [ ] ❌ Tests test implementation, không test behavior
- [ ] ❌ E2E test cho mọi thứ (quá chậm, flaky)
- [ ] ❌ AI tests với hardcoded "exact" expected responses
- [ ] ❌ Test database chung với dev → data conflict
- [ ] ❌ Tests phụ thuộc lẫn nhau theo thứ tự
- [ ] ❌ Tắt failing tests thay vì fix chúng
