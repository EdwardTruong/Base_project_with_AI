# 07 — TASK CREATION CHECKLIST
> Tạo task chuẩn, breakdown, estimation, AI-assisted planning

---

## ✅ PHASE 1: TRƯỚC KHI TẠO TASK

### 1.1 Kiểm Tra Cần Thiết
- [ ] Task này có trong backlog chưa? (tránh duplicate)
- [ ] Task có đủ nhỏ để làm xong trong 1-3 ngày không?
- [ ] Nếu không → cần breakdown thành sub-tasks
- [ ] Dependency: task này blocked bởi task nào?
- [ ] Priority: business value / urgency / effort

### 1.2 Phân Loại Task
```
🔵 Feature     — Tính năng mới
🔴 Bug         — Lỗi cần sửa
⚡ Chore       — Technical debt, refactor, upgrade
📝 Docs        — Documentation
🔬 Spike       — Research/investigation (có time-box)
🚀 Release     — Release preparation
```

---

## ✅ PHASE 2: TASK TEMPLATE CHUẨN

### Template: Feature Task
```markdown
## [FEATURE] Tên Feature Ngắn Gọn

### 🎯 Mục tiêu
Mô tả ngắn gọn: feature này làm gì, tại sao cần?

### 👤 User Story
**Là** [role người dùng]
**Tôi muốn** [action/goal]
**Để** [business value]

### ✅ Acceptance Criteria
- [ ] AC1: [Điều kiện cụ thể, testable]
- [ ] AC2: [Điều kiện cụ thể, testable]
- [ ] AC3: Edge case được handle

### 📐 Technical Approach
- Approach tổng quan (không quá chi tiết ở task level)
- APIs mới cần tạo
- Database changes cần thiết
- AI components liên quan (nếu có)

### 🔗 Dependencies
- Blocked by: #task-id
- Blocks: #task-id
- Related: #task-id

### 📎 Resources
- Figma link:
- API spec link:
- ADR link (nếu có):

### ⏱ Estimate
- Story Points: [1/2/3/5/8]
- Effort: [S/M/L/XL]

### 🏷 Labels
feature, component:auth, priority:high, sprint:24

### 👤 Assignee
@developer-name
```

### Template: Bug Task
```markdown
## [BUG] Mô Tả Bug Ngắn

### 🐛 Mô Tả Lỗi
Mô tả rõ ràng, súc tích về lỗi gì.

### 🔁 Reproduce Steps
1. Đăng nhập với account type X
2. Navigate đến /dashboard
3. Click button "Generate Report"
4. Thấy lỗi: "TypeError: Cannot read properties of undefined"

### 🎯 Expected Behavior
Hành vi đúng phải như thế nào.

### 🔴 Actual Behavior
Hành vi thực tế sai như thế nào.

### 🌍 Environment
- Browser/Client: Chrome 120 / iOS 17
- Environment: Production / Staging
- User role: Admin
- Account ID: (nếu có thể share)

### 📸 Evidence
[Screenshots, video, error logs, Sentry link]

### 🔍 Severity
🔴 Critical — App crash, data loss, security issue
🟠 High     — Major feature broken, nhiều user bị ảnh hưởng
🟡 Medium   — Feature bị giới hạn, có workaround
🟢 Low      — Minor UI issue, edge case

### 💡 Suspected Root Cause
(Điền nếu biết, để trống nếu không chắc)

### 🏷 Labels
bug, severity:high, component:ai-chat
```

### Template: Spike / Research Task
```markdown
## [SPIKE] Tên Nghiên Cứu

### ❓ Câu Hỏi Cần Trả Lời
1. Question 1
2. Question 2

### ⏱ Time-box
Tối đa: [2 days / 4 hours]

### 📤 Output Mong Đợi
- [ ] Decision documented trong ADR
- [ ] POC code (nếu cần)
- [ ] Estimate effort cho implementation

### 🔍 Approach
- Cách tiếp cận nghiên cứu
- Nguồn tham khảo
```

---

## ✅ PHASE 3: STORY POINTS & ESTIMATION

### 3.1 Fibonacci Scale
| Points | Effort | Mô tả |
|--------|--------|-------|
| 1 | < 2h | Thay đổi config, text, simple fix |
| 2 | 2-4h | Simple feature, rõ ràng implementation |
| 3 | 4-8h | Feature vừa, một ít complexity |
| 5 | 1-2 ngày | Feature phức tạp, multiple components |
| 8 | 2-3 ngày | Complex feature, nhiều unknowns |
| 13 | > 3 ngày | **Phải breakdown thành tasks nhỏ hơn** |

### 3.2 Estimation Checklist
- [ ] Đã include cả testing time trong estimate?
- [ ] Đã include review & fix feedback time?
- [ ] Có unknowns nào cần spike trước không?
- [ ] AI component có thể unpredictable → thêm buffer
- [ ] Đã consider integration time với các services khác?

---

## ✅ PHASE 4: TASK BREAKDOWN (WBS)

### 4.1 Khi Nào Cần Breakdown
- Task > 8 story points
- Task có nhiều người làm song song
- Task có nhiều unknowns
- Task span nhiều hơn 1 component

### 4.2 Breakdown Template cho AI Feature
```
EPIC: AI Chat Feature
├── TASK: Setup LLM provider abstraction layer [3pts]
│   ├── SUB: Define ILLMProvider interface
│   ├── SUB: Implement OpenAI adapter
│   └── SUB: Unit tests
├── TASK: Build chat API endpoint [5pts]
│   ├── SUB: POST /api/v1/ai/chat (streaming)
│   ├── SUB: Conversation history management
│   └── SUB: Rate limiting & cost tracking
├── TASK: RAG pipeline setup [8pts]
│   ├── SUB: Document ingestion service
│   ├── SUB: Vector DB integration
│   └── SUB: Retrieval + rerank logic
├── TASK: Chat UI component [5pts]
│   ├── SUB: ChatInput component
│   ├── SUB: ChatMessage streaming display
│   └── SUB: Conversation history UI
└── TASK: E2E tests & monitoring [3pts]
```

---

## ✅ PHASE 5: DEFINITION OF READY (DoR)

Task được phép bắt đầu sprint khi:
- [ ] User story rõ ràng, team hiểu
- [ ] Acceptance criteria cụ thể, testable
- [ ] Dependencies đã resolved hoặc có plan
- [ ] Estimate đã được team agree
- [ ] Design/mockup sẵn sàng (nếu là UI task)
- [ ] API contract defined (nếu cần backend + frontend phối hợp)

---

## ✅ PHASE 6: DEFINITION OF DONE (DoD)

Task hoàn thành khi:
- [ ] Code đã implement đúng theo AC
- [ ] Unit tests đã viết và pass (coverage ≥ 80%)
- [ ] Integration tests (nếu cần)
- [ ] Code review approved (ít nhất 1 reviewer)
- [ ] No linting errors, type errors
- [ ] Documentation cập nhật (nếu có API change)
- [ ] Deployed lên staging và verified
- [ ] QA sign-off (nếu có QA process)
- [ ] Feature flag enabled (nếu dùng feature flags)

---

## 💡 AI-ASSISTED TASK CREATION

### Prompt để AI giúp breakdown task
```
Tôi có feature: [Mô tả feature]
Tech stack: [Stack của dự án]
Team size: [N người]

Hãy:
1. Breakdown thành tasks cụ thể theo Clean Architecture
2. Estimate story points cho mỗi task
3. Xác định dependencies và thứ tự
4. Highlight risks/unknowns cần spike
```

### Checklist khi dùng AI để tạo tasks
- [ ] Review lại AI output, không accept mù quáng
- [ ] Điều chỉnh theo context thực tế của team
- [ ] Add domain-specific knowledge mà AI không biết
- [ ] Xác nhận estimate với developer thực hiện
