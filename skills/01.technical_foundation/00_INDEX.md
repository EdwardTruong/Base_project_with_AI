# 🧠 BỘ SKILL FRAMEWORK DỰ ÁN HIỆN ĐẠI — THỜI ĐẠI AI
> Version: 1.0 | Cập nhật: 2025 | Dành cho: Full-stack / AI-powered Projects

---

## 📁 CẤU TRÚC BỘ SKILL

| Nhóm | # | File | Mô tả | Ưu tiên |
| :--- | :--- | :--- | :--- | :--- |
| **01. Foundation** | 01 | [01_project_architecture.md](01_project_architecture.md) | Cấu trúc dự án, monorepo | 🔴 Critical |
| | 02 | [02_design_patterns.md](02_design_patterns.md) | SOLID, Clean Architecture | 🔴 Critical |
| | 04 | [04_database_design.md](04_database_design.md) | Database schema, migrations | 🔴 Critical |
| | 05 | [05_api_design.md](05_api_design.md) | API contracts (REST, GraphQL) | 🟠 High |
| **02. Process** | 03 | [03_ai_integration.md](../02.development_process/03_ai_integration.md) | Tích hợp AI/LLM, Agents | 🔴 Critical |
| | 06 | [06_security_checklist.md](../02.development_process/06_security_checklist.md) | Auth, OWASP, Secrets | 🔴 Critical |
| | 08 | [08_code_review.md](../02.development_process/08_code_review.md) | Review code, checklist PR | 🟠 High |
| | 09 | [09_bug_review.md](../02.development_process/09_bug_review.md) | Bug triage, root cause | 🟠 High |
| | 11 | [11_testing_strategy.md](../02.development_process/11_testing_strategy.md) | Unit, Integration, E2E | 🔴 Critical |
| **03. Ops** | 07 | [07_task_creation.md](../03.operations_&_infrastructure/07_task_creation.md) | Tạo task, breakdown, estimation | 🟠 High |
| | 12 | [12_cicd_deployment.md](../03.operations_&_infrastructure/12_cicd_deployment.md) | CI/CD pipeline, Docker | 🟠 High |
| | 13 | [13_performance.md](../03.operations_&_infrastructure/13_performance.md) | Performance, caching | 🟡 Medium |
| **04. Team** | 10 | [10_project_review.md](../04.Management_&_Team/10_project_review.md) | Sprint review, health check | 🟡 Medium |
| | 14 | [14_documentation.md](../04.Management_&_Team/14_documentation.md) | Docs standards, ADR | 🟡 Medium |
| | 15 | [15_onboarding_workflow.md](../04.Management_&_Team/15_onboarding_workflow.md) | Team workflow, conventions | 🟡 Medium |

---

## 🚀 THỨ TỰ THỰC HIỆN KHI BẮT ĐẦU DỰ ÁN MỚI

```text
Phase 1 — FOUNDATION (Tuần 1)
├── ✅ 01.Foundation/01_project_architecture
├── ✅ 01.Foundation/02_design_patterns
├── ✅ 01.Foundation/04_database_design
└── ✅ 02.Process/06_security_checklist

Phase 2 — BUILD CORE (Tuần 2-3)
├── ✅ 01.Foundation/05_api_design
├── ✅ 02.Process/03_ai_integration
├── ✅ 02.Process/11_testing_strategy
└── ✅ 03.Ops/12_cicd_deployment

Phase 3 — PROCESS (Ongoing)
├── ✅ 03.Ops/07_task_creation
├── ✅ 02.Process/08_code_review
├── ✅ 02.Process/09_bug_review
├── ✅ 04.Team/10_project_review
├── ✅ 03.Ops/13_performance
└── ✅ 04.Team/14_documentation
```

---

## 💡 NGUYÊN TẮC CỐT LÕI (Thời đại AI)

- **AI-First Thinking**: Mọi component đều xem xét khả năng AI augment
- **Context is King**: Giữ context rõ ràng cho cả người và LLM
- **Observable by Default**: Log, trace, monitor từ ngày đầu
- **Fail Fast, Learn Fast**: Feedback loops ngắn ở mọi cấp độ
- **Human-in-the-Loop**: AI hỗ trợ quyết định, con người phê duyệt
