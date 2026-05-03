# 🧠 BỘ SKILL FRAMEWORK DỰ ÁN HIỆN ĐẠI — THỜI ĐẠI AI
> Version: 1.0 | Cập nhật: 2025 | Dành cho: Full-stack / AI-powered Projects

---

## 📁 CẤU TRÚC BỘ SKILL

| # | File | Mô tả | Ưu tiên |
|---|------|--------|---------|
| 01 | `01_project_architecture.md` | Cấu trúc dự án, monorepo, folder layout | 🔴 Critical |
| 02 | `02_design_patterns.md` | Design Patterns, SOLID, Clean Architecture | 🔴 Critical |
| 03 | `03_ai_integration.md` | Tích hợp AI/LLM, RAG, Agents, Prompt Engineering | 🔴 Critical |
| 04 | `04_database_design.md` | Database schema, migrations, indexing, vector DB | 🔴 Critical |
| 05 | `05_api_design.md` | REST, GraphQL, API versioning, contracts | 🟠 High |
| 06 | `06_security_checklist.md` | Auth, OWASP, secrets management, AI security | 🔴 Critical |
| 07 | `07_task_creation.md` | Tạo task chuẩn, breakdown, estimation | 🟠 High |
| 08 | `08_code_review.md` | Review code, checklist PR, AI-assisted review | 🟠 High |
| 09 | `09_bug_review.md` | Bug triage, severity, root cause, AI debug | 🟠 High |
| 10 | `10_project_review.md` | Sprint review, milestone, health check | 🟡 Medium |
| 11 | `11_testing_strategy.md` | Unit, Integration, E2E, AI testing | 🔴 Critical |
| 12 | `12_cicd_deployment.md` | CI/CD pipeline, Docker, K8s, environments | 🟠 High |
| 13 | `13_performance.md` | Performance, caching, LLM cost optimization | 🟡 Medium |
| 14 | `14_documentation.md` | Docs standards, ADR, API docs, AI context docs | 🟡 Medium |
| 15 | `15_onboarding_workflow.md` | Onboarding dev mới, team workflow, conventions | 🟡 Medium |

---

## 🚀 THỨ TỰ THỰC HIỆN KHI BẮT ĐẦU DỰ ÁN MỚI

```
Phase 1 — FOUNDATION (Tuần 1)
├── ✅ 01_project_architecture    → Quyết định cấu trúc thư mục
├── ✅ 02_design_patterns         → Chọn patterns phù hợp
├── ✅ 04_database_design         → Thiết kế schema ban đầu
└── ✅ 06_security_checklist      → Setup auth & secrets ngay từ đầu

Phase 2 — BUILD CORE (Tuần 2-3)
├── ✅ 05_api_design              → Định nghĩa API contracts
├── ✅ 03_ai_integration          → Tích hợp AI layer
├── ✅ 11_testing_strategy        → Setup test infrastructure
└── ✅ 12_cicd_deployment         → Setup CI/CD pipeline

Phase 3 — PROCESS (Ongoing)
├── ✅ 07_task_creation           → Mỗi sprint
├── ✅ 08_code_review             → Mỗi PR
├── ✅ 09_bug_review              → Khi có bug
├── ✅ 10_project_review          → Mỗi milestone
├── ✅ 13_performance             → Trước release
└── ✅ 14_documentation           → Liên tục
```

---

## 💡 NGUYÊN TẮC CỐT LÕI (Thời đại AI)

- **AI-First Thinking**: Mọi component đều xem xét khả năng AI augment
- **Context is King**: Giữ context rõ ràng cho cả người và LLM
- **Observable by Default**: Log, trace, monitor từ ngày đầu
- **Fail Fast, Learn Fast**: Feedback loops ngắn ở mọi cấp độ
- **Human-in-the-Loop**: AI hỗ trợ quyết định, con người phê duyệt
