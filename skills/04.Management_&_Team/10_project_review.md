# 10 — PROJECT REVIEW CHECKLIST
> Sprint review, milestone review, project health check, AI project KPIs

---

## ✅ PHASE 1: SPRINT REVIEW (Mỗi Sprint)

### 1.1 Sprint Metrics
- [ ] Velocity: bao nhiêu story points hoàn thành?
- [ ] Completion rate: % tasks Done vs Committed
- [ ] Carry-over: tasks chuyển sang sprint sau (lý do?)
- [ ] Bug rate: bao nhiêu bugs mới trong sprint?
- [ ] Unplanned work: % thời gian cho interrupt/hotfix

### 1.2 Sprint Review Meeting Agenda (60 phút)
```
00:00 - 10:00  Demo features hoàn thành (developers show)
10:00 - 20:00  Stakeholder feedback & questions
20:00 - 30:00  Review metrics & velocity
30:00 - 45:00  Retrospective: What went well / What to improve
45:00 - 60:00  Sprint planning preview
```

### 1.3 Retrospective Framework (Start/Stop/Continue)
```
START doing:
- [ ] Item mới nên làm
- [ ] Process cải tiến nên áp dụng

STOP doing:
- [ ] Điều không hiệu quả
- [ ] Waste nên loại bỏ

CONTINUE doing:
- [ ] Điều đang làm tốt
- [ ] Practice nên duy trì
```

---

## ✅ PHASE 2: MILESTONE / MONTHLY REVIEW

### 2.1 Product Health Metrics
- [ ] **Feature completion**: % milestone features done
- [ ] **Scope creep**: scope tăng bao nhiêu % so với kế hoạch ban đầu?
- [ ] **Technical debt ratio**: % sprint time dành cho debt vs features
- [ ] **Bug escape rate**: bugs caught prod vs testing
- [ ] **Customer satisfaction**: NPS / CSAT score (nếu có users)

### 2.2 Technical Health Metrics
- [ ] **Code coverage**: target ≥ 70%, trend tăng hay giảm?
- [ ] **Build time**: CI/CD pipeline có chậm dần không?
- [ ] **Dependency outdated**: % packages đã lỗi thời
- [ ] **Security vulnerabilities**: từ `npm audit`, snyk
- [ ] **Documentation coverage**: APIs có docs không?

### 2.3 AI Feature Health Metrics (Quan trọng!)
- [ ] **AI cost/month**: trend và budget adherence
- [ ] **LLM latency**: p95 có tăng không?
- [ ] **AI error rate**: parsing errors, provider errors
- [ ] **Output quality**: thumbs up/down ratio
- [ ] **Cache hit rate**: đang optimize được bao nhiêu?
- [ ] **Token usage efficiency**: average tokens per request

---

## ✅ PHASE 3: PROJECT HEALTH DASHBOARD

### 3.1 Code Quality Indicators
```
🟢 Healthy          🟡 Warning          🔴 Critical

Code Coverage:
🟢 > 70%            🟡 50-70%           🔴 < 50%

Test Pass Rate:
🟢 > 98%            🟡 95-98%           🔴 < 95%

Build Time (CI):
🟢 < 5 min          🟡 5-15 min         🔴 > 15 min

Critical Vulnerabilities:
🟢 0                🟡 1-3              🔴 > 3

PR Review Time (avg):
🟢 < 4h             🟡 4-24h            🔴 > 24h
```

### 3.2 AI System Health Indicators
```
LLM Success Rate:
🟢 > 99%            🟡 97-99%           🔴 < 97%

AI Cost vs Budget:
🟢 < 80%            🟡 80-100%          🔴 > 100%

Avg Response Latency:
🟢 < 2s             🟡 2-5s             🔴 > 5s

Hallucination/Error Rate:
🟢 < 1%             🟡 1-5%             🔴 > 5%
```

### 3.3 Team Health Indicators
```
Sprint Velocity Variance:
🟢 < 20%            🟡 20-40%           🔴 > 40%

Planned vs Actual:
🟢 80-100%          🟡 60-80%           🔴 < 60%

Bug Rate Trend:
🟢 Giảm             🟡 Stable           🔴 Tăng

Team Happiness:
🟢 > 7/10           🟡 5-7/10           🔴 < 5/10
```

---

## ✅ PHASE 4: ARCHITECTURE REVIEW (Quarterly)

### 4.1 Architecture Health Check
- [ ] Có component nào trở thành bottleneck không?
- [ ] Database queries có signs của cần sharding/read replica?
- [ ] Có service nào quá coupled với nhau không?
- [ ] AI costs có đang scale tuyến tính với users không? (nên sub-linear)
- [ ] Có technical debt lớn nào đang tích lũy không?

### 4.2 Scalability Review
- [ ] Load test đã được chạy gần đây chưa?
- [ ] Infrastructure có thể handle 10x traffic hiện tại?
- [ ] Database indexes có cần review không?
- [ ] Caching strategy có hiệu quả không?
- [ ] AI infrastructure có auto-scale không?

### 4.3 Security Review (Quarterly)
- [ ] Penetration test (hoặc internal security review)
- [ ] Review access controls và permissions
- [ ] Rotate all secrets và API keys
- [ ] Review audit logs cho anomalies
- [ ] Cập nhật OWASP threat model

### 4.4 Dependency Audit
- [ ] Review tất cả major dependencies
- [ ] Identify packages không còn maintained
- [ ] Check cho CVEs mới
- [ ] Evaluate AI SDK versions (thay đổi nhanh!)
- [ ] Document update strategy cho major versions

---

## ✅ PHASE 5: STAKEHOLDER REVIEW

### 5.1 Executive Summary Template
```markdown
## Project Status Report — [Month Year]

### 🎯 Highlights
- [Key achievement 1]
- [Key achievement 2]
- [Key metric improvement]

### 📊 Key Metrics
| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Features shipped | 12 | 10 | 🟡 |
| AI cost/month | $500 | $420 | 🟢 |
| System uptime | 99.9% | 99.95% | 🟢 |
| Bug P0/P1 count | 0 | 1 | 🟡 |

### ⚠️ Risks & Blockers
1. [Risk] — Mitigation: [action]
2. [Blocker] — Owner: @person, ETA: date

### 📅 Next Milestone
[Date]: [What will be delivered]

### 💰 Budget Status
- Spent this month: $X
- Remaining budget: $Y
- AI costs: $Z (on track / over/under)
```

---

## ✅ PHASE 6: AI PROJECT-SPECIFIC REVIEW

### 6.1 AI Value Assessment
- [ ] Mỗi AI feature: đo được time saved / quality improved chưa?
- [ ] Cost per AI interaction có reasonable không?
- [ ] Users có thực sự dùng AI features không? (adoption rate)
- [ ] AI output có chính xác đủ để tin tưởng chưa?
- [ ] Có cases nào AI gây hại không (wrong info, bias)?

### 6.2 AI Roadmap Review
- [ ] Prompt engineering: có optimization opportunities không?
- [ ] Model upgrade: version mới có benefit đủ để upgrade không?
- [ ] New AI capabilities: có features mới nào của provider nên adopt?
- [ ] Fine-tuning: dataset có đủ để consider fine-tuning chưa?
- [ ] Agentic features: roadmap có sẵn sàng để mở rộng không?

---

## 📋 MEETING TEMPLATES

### Weekly Standup (Async-friendly)
```
✅ DONE: [completed yesterday]
🔄 DOING: [working on today]
🚧 BLOCKED: [blockers, need help with]
📊 AI METRICS: [any notable AI metrics to share]
```

### Project Kickoff Checklist (1 lần đầu)
- [ ] Team đã đọc Architecture docs
- [ ] Mọi người có access môi trường dev
- [ ] Conventions và standards được agree
- [ ] Communication channels setup (Slack channels, etc.)
- [ ] On-call rotation defined
- [ ] Definition of Done agreed by team
