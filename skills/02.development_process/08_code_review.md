# 08 — CODE REVIEW CHECKLIST
> PR review, AI-assisted review, feedback culture

---

## ✅ PHASE 1: TRƯỚC KHI TẠO PR (Author Checklist)

### 1.1 Self-Review (Bắt buộc trước khi request review)
- [ ] Đọc lại diff từng file, nhìn qua góc nhìn reviewer
- [ ] Không có debug code, console.log, TODO cũ bị bỏ quên
- [ ] Không có commented-out code không cần thiết
- [ ] Không có hardcoded values (URLs, secrets, magic numbers)
- [ ] Không file nào vô tình thêm vào

### 1.2 PR Description Template
```markdown
## 📋 Mô Tả
Brief description of what this PR does.

## 🎯 Loại Thay Đổi
- [ ] 🔵 Feature mới
- [ ] 🔴 Bug fix
- [ ] ⚡ Refactor
- [ ] 📝 Documentation
- [ ] 🔧 Config/Chore

## 🔗 Ticket
Closes #TICKET-123

## 🧪 Testing
- [ ] Unit tests đã thêm/cập nhật
- [ ] Integration tests (nếu cần)
- [ ] Manual testing steps:
  1. Step 1
  2. Step 2

## 📸 Screenshots (nếu có UI change)
Before | After

## ⚠️ Breaking Changes
List any breaking changes, or "None"

## 🔍 Review Focus
Reviewer hãy đặc biệt chú ý đến: [specific area]
```

---

## ✅ PHASE 2: REVIEWER CHECKLIST

### 2.1 Correctness
- [ ] Code làm đúng những gì mô tả trong ticket?
- [ ] Edge cases được xử lý: null, undefined, empty list, max length?
- [ ] Boundary conditions đúng (< vs <=, 0-indexed vs 1-indexed)?
- [ ] Concurrent access được handle (race conditions)?
- [ ] Error handling đúng và đủ?

### 2.2 Design & Architecture
- [ ] Code có tuân theo patterns đã định trong dự án không?
- [ ] Không vi phạm separation of concerns?
- [ ] Business logic không rò rỉ sang infrastructure layer?
- [ ] SOLID principles được tôn trọng?
- [ ] Đây có phải cách đơn giản nhất để giải quyết vấn đề không?

### 2.3 Readability & Maintainability
- [ ] Code tự giải thích, không cần nhiều comments?
- [ ] Function/variable names có ý nghĩa rõ ràng?
- [ ] Không có code quá dài, phức tạp không cần thiết?
- [ ] Constants được đặt tên thay vì magic numbers?
- [ ] Duplicate code có thể extract thành shared function?

### 2.4 Performance
- [ ] Có N+1 query nào không?
- [ ] Database queries có cần index không?
- [ ] Có vòng lặp lồng nhau O(n²) không cần thiết không?
- [ ] Large data sets có được paginate không?
- [ ] Caching có được dùng ở chỗ thích hợp không?

### 2.5 Security
- [ ] User input được validate và sanitize?
- [ ] Authorization check đúng chỗ?
- [ ] Không expose sensitive data trong response?
- [ ] Không có secret/credential trong code?
- [ ] Nếu có AI: prompt injection được phòng chống?

### 2.6 Testing
- [ ] Test coverage đủ cho logic mới?
- [ ] Tests test behavior, không phải implementation?
- [ ] Edge cases được test?
- [ ] Mocking hợp lý (không mock quá nhiều → test vô nghĩa)?
- [ ] Tests có thể chạy độc lập (không phụ thuộc thứ tự)?

### 2.7 AI-Specific Review
- [ ] Prompt được version và lưu đúng chỗ?
- [ ] LLM output được validate/parse trước khi dùng?
- [ ] Cost tracking đã được thêm chưa?
- [ ] Fallback khi AI provider timeout/error?
- [ ] PII không bị đưa vào prompt?
- [ ] Rate limiting cho AI endpoints?

---

## ✅ PHASE 3: FEEDBACK CULTURE

### 3.1 Cách Đưa Feedback Tốt
```
❌ BAD:  "This is wrong"
✅ GOOD: "This approach might cause N+1 queries. 
          Consider using eager loading: User.include(:posts)..."

❌ BAD:  "Why did you do this?"
✅ GOOD: "I'm curious about the choice to use X here. 
          Did you consider Y? It might be simpler because..."

❌ BAD:  "This sucks"  
✅ GOOD: "nit: This function is doing a lot. 
          Could we extract the validation logic into a separate function?"
```

### 3.2 Prefix Convention cho Comments
```
MUST:  Blocking issue, phải fix trước merge
NITS:  Minor style, không blocking
QUEST: Câu hỏi để hiểu, không nhất thiết phải thay đổi
SUGG:  Suggestion, nice-to-have
IDEA:  Ý tưởng cải tiến future, không cần làm ngay
PRAISE:Highlight code tốt 👏
```

Ví dụ:
```
MUST: This will throw if user is null. Need null check here.
NITS: Can we use const here instead of let?
QUEST: Why do we need to call this twice?
SUGG: This could be simplified with Array.reduce()
PRAISE: Nice abstraction! Really clean approach 👏
```

### 3.3 Response Time SLA
| Priority | Review Bắt Đầu Trong |
|----------|----------------------|
| 🔴 Hotfix/Critical | 1 giờ |
| 🟠 High priority | 4 giờ |
| 🟡 Normal | 1 ngày làm việc |
| 🟢 Low/Chore | 2 ngày làm việc |

---

## ✅ PHASE 4: AI-ASSISTED CODE REVIEW

### 4.1 Dùng AI Để Review
- [ ] Chạy AI review trước human review (catch obvious issues)
- [ ] AI tốt cho: syntax issues, security patterns, documentation gaps
- [ ] Human review focus vào: business logic, architecture, context

### 4.2 Prompt cho AI Review
```
Review đoạn code sau, focus vào:
1. Security vulnerabilities (injection, auth bypass)
2. Performance issues (N+1, memory leaks)
3. Error handling gaps
4. AI-specific issues (prompt injection, unvalidated LLM output)

Context: Đây là [controller/service/hook] cho feature [X].
Tech stack: [Stack]

[PASTE CODE]

Trả về dạng:
- MUST: [blocking issues]
- WARN: [potential issues]  
- NITS: [minor improvements]
```

### 4.3 GitHub Actions AI Review (Tự động)
```yaml
# .github/workflows/ai-review.yml
- name: AI Code Review
  uses: coderabbitai/ai-pr-reviewer@latest
  # Hoặc dùng custom action với Anthropic API
```

---

## ✅ PHASE 5: PR SIZE & QUALITY METRICS

### 5.1 PR Size Guidelines
| Lines Changed | Tình Trạng |
|--------------|-----------|
| < 200 lines | ✅ Ideal |
| 200-400 lines | ⚠️ Acceptable, chia nhỏ hơn nếu có thể |
| > 400 lines | 🔴 Chia nhỏ (trừ auto-generated, migrations) |

### 5.2 Tại Sao PR Nhỏ Tốt Hơn
- Review nhanh hơn, chất lượng cao hơn
- Dễ revert khi có vấn đề
- Merge conflict ít hơn
- Deploy frequency cao hơn → feature đến user sớm hơn

### 5.3 Feature Flag cho Large Features
- [ ] Dùng feature flag để merge code nhỏ nhiều lần
- [ ] Feature tắt trên production cho đến khi hoàn chỉnh
- [ ] Avoid long-lived feature branches

---

## 🔴 CODE REVIEW RED FLAGS (BLOCK MERGE)

- [ ] 🚨 Security vulnerability rõ ràng
- [ ] 🚨 Data loss potential (wrong delete, missing transaction)
- [ ] 🚨 Production breaking change không có migration plan
- [ ] 🚨 Tests bị xóa không có lý do
- [ ] 🚨 Secret/credential bị commit
- [ ] 🚨 LLM output được dùng trong SQL query trực tiếp
