# 15 — ONBOARDING & TEAM WORKFLOW CHECKLIST
> Developer onboarding, team conventions, communication, agile process

---

## ✅ PHASE 1: NEW DEVELOPER ONBOARDING

### 1.1 Day 1 Checklist (Admin)
- [ ] Email, Slack, GitHub account access
- [ ] Jira/Linear/Notion access (task management)
- [ ] AWS/GCP console access (readonly trước)
- [ ] Figma, staging env access
- [ ] Add vào relevant Slack channels
- [ ] Meeting calendar invites (standup, planning, review)
- [ ] Buddy/mentor assigned

### 1.2 Day 1-3: Environment Setup
```bash
# Developer Onboarding Script (nên automate cái này!)
1. Clone repository
   git clone git@github.com:org/project.git

2. Install tools
   - nvm, Node.js 20 LTS
   - pnpm
   - Docker Desktop
   - VS Code + required extensions

3. Setup project
   cp .env.example .env.local
   # Fill in credentials từ 1Password/Vault
   pnpm install
   pnpm db:setup  # create DB, run migrations, seed
   pnpm dev       # start all services

4. Verify
   http://localhost:3000 hoạt động
   Run pnpm test:unit (all pass)
```
- [ ] Onboarding script có thể chạy trong < 30 phút
- [ ] Documented rõ ràng mọi manual step
- [ ] Credentials access qua password manager (không qua Slack/email)

### 1.3 Week 1: Codebase Orientation
- [ ] Đọc `00_INDEX.md` và `docs/architecture.md`
- [ ] Đọc các ADRs quan trọng
- [ ] Code walkthrough với mentor (1-2 giờ)
- [ ] Review 2-3 PRs gần đây để hiểu code style
- [ ] Complete first "Good First Issue" task
- [ ] Setup IDE với project conventions (ESLint, Prettier, snippets)

### 1.4 Month 1: Integration Goals
- [ ] Merge ít nhất 2 PRs đã qua review
- [ ] Tham gia đầy đủ sprint cycle (planning → review → retro)
- [ ] Pair programming session với ít nhất 2 teammates
- [ ] Hiểu domain model và core business logic
- [ ] Có thể debug independently (biết dùng logs, Sentry)

---

## ✅ PHASE 2: TEAM CONVENTIONS

### 2.1 Communication Conventions
```
Slack Channels:
#dev-general        — Tech discussions, announcements
#dev-pr-review      — PR notifications, review requests  
#dev-alerts         — Automated alerts, monitoring
#dev-ai-ops         — AI-specific: costs, quality, incidents
#general            — Company-wide
#bugs               — Bug reports

Response Time Expectations:
DM (direct): Trong ngày làm việc
Channel mention: Trong 4 giờ
PR review request: Xem 1.3 Response SLA

Meeting Etiquette:
- Camera on cho sync meetings
- Agenda trước meeting ≥ 24h
- Notes sau meeting trong shared doc
- Async-first: prefer async trước khi schedule meeting
```

### 2.2 Git Conventions
```bash
# Commit format (Conventional Commits):
type(scope): description

type:
  feat     — New feature
  fix      — Bug fix
  chore    — Maintenance, dependencies
  docs     — Documentation
  refactor — Code refactoring
  test     — Tests
  perf     — Performance
  ci       — CI/CD changes
  ai       — AI prompt/model changes ← AI-specific!

scope: component hoặc module (auth, chat, api, db)

Examples:
feat(chat): add streaming response for AI messages
fix(auth): handle expired refresh token correctly
ai(prompts): improve extraction accuracy for invoice parser
chore(deps): update OpenAI SDK to v5.0.0

# Branch naming:
feature/TICKET-123-ai-chat-streaming
fix/TICKET-456-refresh-token-expiry
chore/upgrade-dependencies
```

### 2.3 Code Style Non-negotiables
- [ ] **TypeScript**: strict mode, no `any`
- [ ] **Functions**: single responsibility, ≤ 30 lines
- [ ] **Files**: ≤ 300 lines (exception: generated code)
- [ ] **Imports**: absolute imports, no relative hell `../../..`
- [ ] **Error handling**: never silent catch
- [ ] **AI**: never call LLM directly, always via service layer

---

## ✅ PHASE 3: AGILE PROCESS

### 3.1 Sprint Cadence (2 Weeks)
```
Week 1:
Mon: Sprint Planning (2h)
     - Review backlog
     - Estimate và commit to sprint
     - Clarify acceptance criteria
Daily: Standup (15 min async preferred)
       - Done / Doing / Blocked

Week 2:
Fri: Sprint Review (1h)
     - Demo completed features
     - Stakeholder feedback
     - Metrics review

Fri: Retrospective (45 min)
     - What went well?
     - What to improve?
     - Action items với owner

Following Mon: Next Sprint Planning
```

### 3.2 Backlog Refinement (Weekly, 1h)
- [ ] Mọi ticket trong "Ready" column có AC đầy đủ
- [ ] Tickets được estimated
- [ ] Dependencies identified
- [ ] Tech complexity reviewed với developers
- [ ] AI-related tickets: cost estimate included

### 3.3 Kanban Board Columns
```
📥 Backlog → 📋 Ready → 🔧 In Progress → 👀 In Review → 🧪 Testing → ✅ Done

WIP Limits:
In Progress: max 2 per developer
In Review: max 3 total
Testing: max 5 total
```

---

## ✅ PHASE 4: KNOWLEDGE SHARING

### 4.1 Recurring Knowledge Sessions
- [ ] **Tech Talk** (bi-weekly, 30 min): dev share learnings
- [ ] **Architecture Review** (monthly): significant changes
- [ ] **AI Status Update** (weekly): costs, quality, new capabilities
- [ ] **Incident Review** (after each P0/P1): lessons learned

### 4.2 Documentation-First Culture
- [ ] Quyết định quan trọng → ADR trước khi code
- [ ] Bug fix có explanation → comment in code
- [ ] New pattern → update team conventions docs
- [ ] AI prompt change → document trong commit message (ai: prefix)

### 4.3 Pair Programming Guidelines
- [ ] Schedule: ít nhất 2h/week (khuyến nghị)
- [ ] Complex features: pair từ design phase
- [ ] Bug hunting: pair khi stuck > 1 giờ
- [ ] Onboarding: new dev pair với experienced 50% thời gian week 1-2
- [ ] Driver/Navigator rotate mỗi 25 phút (Pomodoro)

---

## ✅ PHASE 5: TOOLING SETUP PER DEVELOPER

### 5.1 VS Code Extensions (Required)
```json
{
  "recommendations": [
    "esbenp.prettier-vscode",
    "dbaeumer.vscode-eslint",
    "prisma.prisma",
    "ms-azuretools.vscode-docker",
    "eamodio.gitlens",
    "github.copilot",          // AI coding assistant
    "bradlc.vscode-tailwindcss",
    "ms-vscode.vscode-typescript-next"
  ]
}
```

### 5.2 AI Coding Assistant Setup
- [ ] GitHub Copilot hoặc Cursor setup
- [ ] `.cursorrules` hoặc `CLAUDE.md` có project context
- [ ] AI suggestions: review kỹ trước accept (không auto-accept)
- [ ] AI không được commit secrets hoặc production credentials
- [ ] Team convention: annotate AI-assisted code? (optional)

### 5.3 Local Development Tips
```bash
# Useful aliases (thêm vào ~/.zshrc):
alias dev="cd ~/projects/myapp && pnpm dev"
alias logs="docker compose logs -f"
alias db="pnpm prisma studio"
alias test="pnpm test:unit --watch"

# Git hooks (tự động qua Husky):
pre-commit: lint + type check + format
commit-msg: validate conventional commit format
pre-push: run unit tests
```

---

## ✅ PHASE 6: TEAM HEALTH & CULTURE

### 6.1 Team Health Indicators
- [ ] Velocity ổn định (không ai bị burnout overload)
- [ ] PR review time reasonable (< 1 ngày)
- [ ] Ít meeting, nhiều deep work time
- [ ] Psychological safety: ai cũng có thể nêu vấn đề
- [ ] Blame-free postmortems

### 6.2 On-Call & Escalation
```
Rotation: Mỗi developer 1 tuần on-call mỗi 6-8 tuần

On-Call Responsibilities:
- Monitor alerts trong giờ làm việc
- Respond to P0/P1 ngoài giờ (SLA: 30 phút)
- First responder cho incidents

Escalation Path:
Developer → Senior Developer → Tech Lead → CTO
(P0 incidents alert tất cả trực tiếp)
```

### 6.3 Feedback Culture
- [ ] 1-1 meetings: ít nhất 2 lần/tháng với manager
- [ ] 360 feedback: mỗi quarter
- [ ] Code review feedback: kind, specific, actionable
- [ ] Celebrate wins (ship message, team shoutout)
- [ ] Blameless culture: focus vào hệ thống, không phải cá nhân

---

## 📋 QUICK REFERENCE CARD

### Khi Gặp Vấn Đề
```
Bug production? → 09_bug_review.md
Không biết cách design? → 02_design_patterns.md
Cần review AI costs? → 13_performance.md (Phase 3)
Deploy failed? → 12_cicd_deployment.md (Phase 5)
Security concern? → 06_security_checklist.md
```

### Checklist Trước Deploy
```
□ All tests pass
□ PR reviewed và approved
□ No secrets trong code
□ Database migration tested
□ Rollback plan ready
□ Monitoring dashboard open
□ On-call person notified
```
