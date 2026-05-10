# 01 — PROJECT ARCHITECTURE CHECKLIST
> Cấu trúc dự án, tổ chức thư mục, monorepo strategy

---

## ✅ PHASE 1: QUYẾT ĐỊNH KIẾN TRÚC TỔNG THỂ

### 1.1 Chọn Repo Strategy
- [ ] **Monorepo** (Turborepo / Nx) — nhiều app/package cùng repo → phù hợp team nhỏ-vừa
- [ ] **Polyrepo** — mỗi service là repo riêng → phù hợp microservices lớn
- [ ] **Hybrid** — core lib monorepo + services riêng
- [ ] Xác định công cụ quản lý workspace (pnpm workspaces / Yarn workspaces)

### 1.2 Chọn Kiến Trúc Ứng Dụng
- [ ] **Monolith** — phù hợp MVP, team < 5 người
- [ ] **Modular Monolith** — monolith nhưng module rõ ràng (khuyến nghị khởi đầu)
- [ ] **Microservices** — khi có nhu cầu scale độc lập rõ ràng
- [ ] **Serverless / Edge Functions** — khi workload burst, cost optimization
- [ ] **Event-Driven Architecture** — khi cần decouple components mạnh

---

## ✅ PHASE 2: CẤU TRÚC THƯ MỤC

### 2.1 Cấu Trúc Monorepo Chuẩn (AI-era)
```
my-project/
├── apps/
│   ├── web/                    # Next.js / Nuxt frontend
│   ├── api/                    # Backend API (Node/Python/Go)
│   ├── ai-service/             # AI/LLM microservice riêng
│   ├── admin/                  # Admin dashboard
│   └── mobile/                 # React Native (nếu có)
├── packages/
│   ├── ui/                     # Shared component library
│   ├── config/                 # ESLint, TS configs dùng chung
│   ├── database/               # Prisma schema, migrations
│   ├── ai-sdk/                 # Wrapper AI providers (OpenAI, Anthropic)
│   ├── types/                  # Shared TypeScript types
│   └── utils/                  # Shared utilities
├── infra/
│   ├── docker/                 # Dockerfiles
│   ├── k8s/                    # Kubernetes manifests
│   ├── terraform/              # Infrastructure as Code
│   └── scripts/                # Deploy scripts
├── docs/
│   ├── adr/                    # Architecture Decision Records
│   ├── api/                    # API documentation
│   └── guides/                 # Dev guides
├── .github/
│   └── workflows/              # CI/CD pipelines
├── turbo.json                  # Turborepo config
├── pnpm-workspace.yaml
└── README.md
```

### 2.2 Cấu Trúc Backend Service (Clean Architecture)
```
apps/api/
├── src/
│   ├── domain/                 # Business entities, interfaces (không phụ thuộc gì)
│   │   ├── entities/
│   │   ├── repositories/       # Interfaces only
│   │   └── services/           # Domain services
│   ├── application/            # Use cases, business logic
│   │   ├── use-cases/
│   │   ├── dtos/
│   │   └── mappers/
│   ├── infrastructure/         # DB, external APIs, AI providers
│   │   ├── database/
│   │   ├── ai/                 # LLM provider implementations
│   │   ├── cache/
│   │   └── queue/
│   ├── interfaces/             # HTTP controllers, WebSocket, CLI
│   │   ├── http/
│   │   │   ├── controllers/
│   │   │   ├── middlewares/
│   │   │   └── routes/
│   │   └── websocket/
│   └── shared/                 # Shared utilities, errors, constants
├── tests/
├── Dockerfile
└── package.json
```

### 2.3 Cấu Trúc Frontend (Feature-based)
```
apps/web/
├── src/
│   ├── app/                    # Next.js App Router
│   │   ├── (auth)/
│   │   ├── (dashboard)/
│   │   └── api/                # Route handlers
│   ├── features/               # Feature modules (không theo layer)
│   │   ├── auth/
│   │   │   ├── components/
│   │   │   ├── hooks/
│   │   │   ├── store/
│   │   │   └── api/
│   │   ├── chat/               # AI chat feature
│   │   └── dashboard/
│   ├── shared/
│   │   ├── components/         # Reusable UI
│   │   ├── hooks/
│   │   ├── lib/
│   │   └── types/
│   └── styles/
```

---

## ✅ PHASE 3: NAMING CONVENTIONS

### 3.1 Files & Folders
- [ ] Folders: `kebab-case` (ví dụ: `user-profile/`)
- [ ] React Components: `PascalCase.tsx` (ví dụ: `UserCard.tsx`)
- [ ] Utilities/hooks: `camelCase.ts` (ví dụ: `useAuth.ts`)
- [ ] Constants: `SCREAMING_SNAKE_CASE`
- [ ] Test files: `*.test.ts` hoặc `*.spec.ts`
- [ ] Types: `*.types.ts` hoặc `types.ts` trong folder

### 3.2 Branches (Git)
- [ ] `main` — production-ready
- [ ] `develop` — integration branch
- [ ] `feature/TICKET-123-short-description`
- [ ] `fix/TICKET-456-bug-description`
- [ ] `chore/update-dependencies`
- [ ] `release/v1.2.0`

---

## ✅ PHASE 4: ENVIRONMENT & CONFIG

- [ ] `.env.example` có đủ mọi biến cần thiết (không có giá trị thật)
- [ ] Tách môi trường: `.env.local`, `.env.staging`, `.env.production`
- [ ] Dùng schema validation cho env (Zod / envalid)
- [ ] **KHÔNG** commit file `.env` thật lên Git
- [ ] Secrets quản lý qua: Vault / AWS Secrets Manager / Doppler
- [ ] Config phân biệt rõ: App config vs Secret config

---

## ✅ PHASE 5: TOOLING SETUP

### 5.1 Code Quality
- [ ] TypeScript strict mode bật (`strict: true`)
- [ ] ESLint + Prettier config thống nhất
- [ ] Husky + lint-staged (pre-commit hooks)
- [ ] Commitlint (Conventional Commits)
- [ ] EditorConfig cho consistency

### 5.2 AI-specific Tooling
- [ ] Prompt templates lưu trong `packages/ai-sdk/prompts/`
- [ ] LLM response schema validation (Zod)
- [ ] AI cost tracking setup ngay từ đầu
- [ ] Fallback strategy khi AI provider down

---

## 🔴 RED FLAGS — Cần tránh

- [ ] ❌ Không có `shared/` package → duplicate code mọi nơi
- [ ] ❌ Business logic trong controllers/routes
- [ ] ❌ Hard-code API keys trong source code
- [ ] ❌ Không có ADR → không ai biết tại sao quyết định A hay B
- [ ] ❌ God files > 500 lines → phải refactor ngay
- [ ] ❌ Circular dependencies giữa modules
