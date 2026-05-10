# 🧠 Base Project with AI - Techlead PRO Framework

Chào mừng bạn đến với framework nền tảng dành cho các dự án hiện đại trong thời đại AI. Đây không chỉ là một boilerplate, mà là một **Bộ Skill (Hệ thống tri thức)** được thiết kế để tối ưu hóa sự phối hợp giữa Lập trình viên và Trợ lý AI (LLMs).

## 🚀 Mục tiêu Dự án
- **Chuẩn hóa quy trình**: Định nghĩa các tiêu chuẩn kiến trúc, thiết kế và triển khai ngay từ đầu.
- **AI-Native Workflow**: Tối ưu hóa context cho AI Agent để hỗ trợ code, review và debug hiệu quả nhất.
- **Nâng tầm Techlead**: Cung cấp bộ checklist và nguyên tắc thực thi cho một Techlead thực thụ.

## 📁 Cấu trúc Framework

### 🏗️ 1. Technical Foundation (Nền tảng Kỹ thuật)
Nằm trong thư mục `skills/technical_foundation/`, bao gồm các tiêu chuẩn cốt lõi:

| File | Nội dung chính |
|------|----------------|
| [00_INDEX.md](file:///e:/Build%20Project%20like%20Techlead%20PRO/Base_project_with_AI/skills/technical_foundation/00_INDEX.md) | Mục lục & Lộ trình thực hiện dự án |
| [01_project_architecture.md](file:///e:/Build%20Project%20like%20Techlead%20PRO/Base_project_with_AI/skills/technical_foundation/01_project_architecture.md) | Cấu trúc thư mục, quy tắc đặt tên & phân lớp |
| [02_design_patterns.md](file:///e:/Build%20Project%20like%20Techlead%20PRO/Base_project_with_AI/skills/technical_foundation/02_design_patterns.md) | Áp dụng SOLID, Clean Architecture & Patterns |
| [03_ai_integration.md](file:///e:/Build%20Project%20like%20Techlead%20PRO/Base_project_with_AI/skills/technical_foundation/03_ai_integration.md) | Tích hợp LLM, RAG & Quản lý Prompt |
| [04_database_design.md](file:///e:/Build%20Project%20like%20Techlead%20PRO/Base_project_with_AI/skills/technical_foundation/04_database_design.md) | Thiết kế Schema, Indexing & Migration |
| [05_api_design.md](file:///e:/Build%20Project%20like%20Techlead%20PRO/Base_project_with_AI/skills/technical_foundation/05_api_design.md) | Chuẩn RESTful, GraphQL & Versioning |

### 🛠️ 2. Automated Tools (Công cụ Tự động)
Hệ thống các Skill hỗ trợ tự động hóa các tác vụ lặp đi lặp lại:

- **[Commit Message Generator](file:///e:/Build%20Project%20like%20Techlead%20PRO/Base_project_with_AI/skills/commit-msg/SKILL.md)**: Tự động phân tích thay đổi (diff) và tạo commit message chuyên nghiệp theo chuẩn Conventional Commits. Hỗ trợ đa ngôn ngữ (VN/EN).

## 💡 Cách sử dụng hiệu quả

### Đối với Lập trình viên
1. **Tham chiếu (Reference)**: Sử dụng các file trong `technical_foundation` làm "Kim chỉ nam" khi đưa ra các quyết định kỹ thuật hoặc review code.
2. **Tuân thủ (Compliance)**: Đảm bảo mã nguồn tuân thủ các checklist đã đề ra trong từng giai đoạn phát triển.

### Đối với AI Agent (Cursor, Windsurf, v.v.)
1. **Context Loading**: Khi bắt đầu một task, hãy yêu cầu AI đọc file `SKILL.md` hoặc `00_INDEX.md` tương ứng để nắm vững context và phong cách code của dự án.
2. **Skill Execution**: Sử dụng các script hỗ trợ (như `analyze_diff.py`) để AI tự thực hiện các nhiệm vụ chuyên biệt như viết commit message, phân tích logic thay đổi.

## 🛠️ Nguyên tắc cốt lõi (Core Principles)
- **AI-First Thinking**: Luôn xem xét khả năng AI có thể hỗ trợ hoặc tối ưu hóa từng component.
- **Context is King**: Giữ tài liệu và cấu trúc folder rõ ràng để AI luôn có context đúng nhất.
- **Observable by Default**: Log, trace và monitor ngay từ những dòng code đầu tiên.

---
*Dự án được xây dựng nhằm chuẩn hóa quy trình làm việc giữa Người và Máy trong kỷ nguyên lập trình mới.*
