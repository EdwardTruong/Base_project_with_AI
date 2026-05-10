# 09 — BUG REVIEW & TRIAGE CHECKLIST
> Bug severity, root cause analysis, AI-assisted debugging, prevention

---

## ✅ PHASE 1: TIẾP NHẬN & PHÂN LOẠI BUG

### 1.1 Bug Severity Matrix
```
🔴 P0 — CRITICAL (Hotfix ngay, < 2 giờ)
├── App down, không thể access
├── Data corruption / data loss
├── Security breach / credentials exposed
├── Payment processing broken
└── AI system trả về harmful content

🟠 P1 — HIGH (Fix trong 24 giờ)
├── Core feature broken cho nhiều users
├── Performance degradation nghiêm trọng (> 10x slow)
├── Authentication broken (không login được)
└── AI feature không trả về kết quả

🟡 P2 — MEDIUM (Fix trong sprint hiện tại)
├── Feature phụ bị broken
├── UI/UX issue ảnh hưởng đến nhiều users
├── AI output chất lượng kém (không chính xác)
└── Workaround tồn tại nhưng phức tạp

🟢 P3 — LOW (Backlog, fix khi có capacity)
├── Minor UI issue, cosmetic
├── Edge case ít gặp
├── Typo, wrong label
└── Non-critical AI response quality
```

### 1.2 Triage Meeting Checklist (Daily/Weekly)
- [ ] Mọi bug mới đã được assign severity chưa?
- [ ] P0/P1 đã có assignee và ETA chưa?
- [ ] Bugs stale > 14 ngày: cần re-evaluate (close hoặc prioritize)
- [ ] Bugs trùng nhau: merge thành 1 ticket
- [ ] Bugs thực ra là feature request: chuyển loại

---

## ✅ PHASE 2: REPRODUCE BUG

### 2.1 Reproduction Checklist
- [ ] Reproduce được trên local chưa?
- [ ] Reproduce được trên staging chưa?
- [ ] Chỉ production? → suspect data/config difference
- [ ] Intermittent hay consistent?
- [ ] Affect tất cả users hay specific user/role/data?
- [ ] Xảy ra sau deploy nào? (check git log)

### 2.2 Information Cần Thu Thập
```
Môi trường:
- Environment: prod/staging/local
- Browser/OS/Device: Chrome 120 / macOS / iOS 17
- App version: v2.3.1
- User role/account type

Error details:
- Error message chính xác
- Stack trace (từ Sentry/logs)
- Request ID (từ response header)
- Timestamp (để correlate với logs)

Context:
- Reproduce steps cụ thể
- Dữ liệu input nào trigger bug?
- Frequency: bao nhiêu % requests bị?
```

### 2.3 AI Bug Triage Prompt
```
Bug report: [mô tả bug]
Error: [error message + stack trace]
Component: [feature/service bị ảnh hưởng]
Recent changes: [git log --oneline -20]

Giúp tôi:
1. Phân tích probable root cause
2. Suggest debug steps
3. Identify similar bugs có thể liên quan
4. Đề xuất fix approach
```

---

## ✅ PHASE 3: ROOT CAUSE ANALYSIS (RCA)

### 3.1 5 Whys Technique
```
Bug: AI chat trả về empty response

Why 1: LLM API call bị timeout
Why 2: Request mất quá nhiều thời gian vì prompt quá dài
Why 3: Conversation history không được truncate đúng
Why 4: Context window limit không được handle
Why 5: Không có guard cho max_tokens trong conversation builder

Root Cause: ConversationBuilder thiếu token counting và truncation logic
Fix: Thêm sliding window truncation, giữ system prompt + recent N messages
```

### 3.2 RCA Document Template (Cho P0/P1)
```markdown
## Incident Report: [Bug Title]

### 📋 Summary
One paragraph mô tả sự cố.

### ⏱ Timeline
- HH:MM - Bug xảy ra / được phát hiện
- HH:MM - Alert được trigger
- HH:MM - Team bắt đầu investigate
- HH:MM - Root cause identified
- HH:MM - Fix deployed
- HH:MM - Verified resolved

### 🔍 Root Cause
Mô tả kỹ thuật chính xác tại sao bug xảy ra.

### 💥 Impact
- Số users bị ảnh hưởng:
- Duration:
- Revenue impact (nếu có):
- Data affected (nếu có):

### 🔧 Fix Applied
Mô tả fix đã deploy.

### 🛡 Prevention (Quan trọng nhất!)
Chúng ta làm gì để bug loại này không tái diễn?
- [ ] Action item 1 (Owner: @dev, Due: date)
- [ ] Action item 2
- [ ] Action item 3

### 📚 Lessons Learned
- Điều gì đã làm tốt?
- Điều gì cần cải thiện?
```

---

## ✅ PHASE 4: DEBUGGING WORKFLOW

### 4.1 Systematic Debug Steps
```
1. ISOLATE
   - Binary search: narrow down đến file/function cụ thể
   - Comment out code để tìm problematic section

2. OBSERVE
   - Add logging tại các điểm nghi ngờ
   - Check Sentry/logs với timestamp của bug
   - Check request/response trong network tab

3. HYPOTHESIZE
   - Đưa ra hypothesis về root cause
   - Check nếu hypothesis explain được observed behavior

4. VERIFY
   - Viết failing test để reproduce bug
   - Fix và confirm test pass
   - Test edge cases liên quan

5. PREVENT
   - Thêm test case cho bug này
   - Review code có pattern tương tự ở chỗ khác không?
```

### 4.2 AI-Specific Debugging
```
LLM Response Issues:
- [ ] Check prompt version đang dùng
- [ ] Log full prompt sent (không chỉ user message)
- [ ] Check temperature/sampling params
- [ ] Test với cùng prompt trên playground
- [ ] Check if provider had outage (status.openai.com)

RAG Issues:
- [ ] Check retrieved chunks có relevant không?
- [ ] Log similarity scores của kết quả
- [ ] Check embedding model version
- [ ] Kiểm tra chunk metadata còn chính xác không?

AI Agent Issues:
- [ ] Trace mọi tool call và response
- [ ] Check nếu agent vào infinite loop
- [ ] Verify tool permissions
- [ ] Check timeout settings
```

### 4.3 Useful Debug Tools
- [ ] **Sentry**: error tracking với full context
- [ ] **Langfuse / LangSmith**: LLM request tracing
- [ ] **Datadog / Grafana**: metrics và logs correlation
- [ ] **Postman / Bruno**: reproduce API issues
- [ ] **DB query log**: slow query detection

---

## ✅ PHASE 5: HOTFIX PROCESS

### 5.1 P0 Hotfix Checklist
- [ ] Tạo hotfix branch từ `main` (không từ `develop`)
- [ ] Fix nhỏ nhất có thể (không refactor cùng hotfix)
- [ ] Viết regression test
- [ ] Review nhanh (expedited, ít nhất 1 reviewer)
- [ ] Deploy lên staging → verify
- [ ] Deploy production → verify ngay
- [ ] Cherry-pick vào `develop` branch
- [ ] Update status page nếu incident public
- [ ] Gửi incident summary cho stakeholders

### 5.2 Communication Template (P0)
```
[Incident Update - HH:MM]

Status: 🔴 Investigating | 🟡 Mitigated | ✅ Resolved

Issue: [Brief description]
Impact: [Who/what is affected]
Action: [What we're doing]
ETA: [Expected resolution time]

Next update: HH:MM
```

---

## ✅ PHASE 6: BUG PREVENTION SYSTEM

### 6.1 Proactive Measures
- [ ] **Error budgets**: define acceptable error rate, alert khi vượt
- [ ] **Canary deployment**: deploy cho 5% users trước
- [ ] **Feature flags**: rollback không cần deploy
- [ ] **Chaos engineering**: test failure scenarios chủ động
- [ ] **AI output monitoring**: track quality metrics liên tục

### 6.2 Bug Metrics cần Track
- [ ] Bug rate per sprint (trend over time)
- [ ] Mean Time to Detect (MTTD)
- [ ] Mean Time to Resolve (MTTR) theo severity
- [ ] Bug escapement rate (bugs tìm thấy trong prod vs test)
- [ ] Top recurring bug categories
- [ ] AI-specific: hallucination rate, parsing error rate

### 6.3 Bug Retrospective (Monthly)
- [ ] Top 5 bugs của tháng: common patterns gì?
- [ ] Nếu bug lặp lại: tại sao? Prevention measures có đủ không?
- [ ] Testing coverage có gaps ở đâu?
- [ ] Alert có được trigger đúng lúc không?

---

## 🔴 BUG TRIAGE RED FLAGS

- [ ] 🚨 Bug report không thể reproduce → cần more info, không close
- [ ] 🚨 Bug đang open > 30 ngày không có update → escalate
- [ ] 🚨 Multiple bugs với same root cause → systemic issue cần fix
- [ ] 🚨 Bug chỉ xảy ra trên production với production data → data privacy concern
- [ ] 🚨 AI output bug ảnh hưởng đến business decisions → urgent fix
