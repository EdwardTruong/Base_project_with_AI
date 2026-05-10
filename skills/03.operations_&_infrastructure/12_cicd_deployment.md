# 12 — CI/CD & DEPLOYMENT CHECKLIST
> Pipeline, Docker, environments, release process, rollback

---

## ✅ PHASE 1: CI/CD PIPELINE DESIGN

### 1.1 Pipeline Stages
```
PR Pipeline (chạy mỗi PR):
┌─────────────────────────────────────────────┐
│ Lint → Type Check → Unit Tests → Build      │
│ Security Scan → Integration Tests           │
└─────────────────────────────────────────────┘
Target: < 5 phút

Main Branch Pipeline:
┌─────────────────────────────────────────────┐
│ All PR checks + E2E → Deploy Staging        │
│ → Smoke Tests → Manual Approval → Deploy Prod│
└─────────────────────────────────────────────┘
```

### 1.2 Pipeline Checklist
- [ ] PR checks bắt buộc pass trước merge
- [ ] Branch protection rules enabled
- [ ] Secrets trong CI/CD secrets manager (không hardcode)
- [ ] Build artifacts immutable, tagged với commit SHA
- [ ] Pipeline idempotent (chạy lại an toàn)
- [ ] Failure alerts đến team (Slack, email)

### 1.3 GitHub Actions Workflow Template
```yaml
name: CI Pipeline

on:
  pull_request:
    branches: [main, develop]
  push:
    branches: [main]

jobs:
  quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: pnpm/action-setup@v3
      - name: Install deps
        run: pnpm install --frozen-lockfile
      
      - name: Lint
        run: pnpm lint
      
      - name: Type check
        run: pnpm type-check
      
      - name: Unit tests
        run: pnpm test:unit --coverage
      
      - name: Security audit
        run: pnpm audit --audit-level=high

  integration:
    needs: quality
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:16
        env:
          POSTGRES_PASSWORD: test
    steps:
      - name: Integration tests
        run: pnpm test:integration
        env:
          DATABASE_URL: postgresql://postgres:test@localhost/test

  deploy-staging:
    needs: integration
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to staging
        run: ./scripts/deploy.sh staging
```

---

## ✅ PHASE 2: ENVIRONMENT STRATEGY

### 2.1 Environment Setup
```
local → development → staging → production

local:       Developer machine, sqlite/docker compose
development: Shared dev env, latest features
staging:     Production mirror, pre-release testing  
production:  Real users, real data
```

### 2.2 Environment Checklist
- [ ] Mỗi environment có: URL, credentials, config riêng
- [ ] Staging = production clone (same infrastructure size)
- [ ] Feature flags per environment
- [ ] Database migrations chạy auto trên staging, manual approval trên prod
- [ ] AI provider keys riêng biệt mỗi env (cost tracking)
- [ ] Log level: DEBUG (dev), INFO (staging), WARN (prod)

### 2.3 Environment Variables per Environment
```
.env.local (dev):
DATABASE_URL=postgresql://localhost/myapp_dev
OPENAI_API_KEY=sk-test-...
AI_MODEL=gpt-4o-mini  ← cheaper model cho dev
LOG_LEVEL=debug
FEATURE_FLAG_AI_CHAT=true

.env.production:
DATABASE_URL=postgresql://prod-host/myapp_prod
OPENAI_API_KEY=sk-prod-...  ← from secrets manager
AI_MODEL=gpt-4o
LOG_LEVEL=warn
FEATURE_FLAG_AI_CHAT=true
```

---

## ✅ PHASE 3: DOCKER & CONTAINERIZATION

### 3.1 Dockerfile Best Practices
```dockerfile
# Multi-stage build (giảm image size)
FROM node:20-alpine AS deps
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production

FROM node:20-alpine AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build

FROM node:20-alpine AS runner
WORKDIR /app
# Non-root user (security)
RUN addgroup -S appgroup && adduser -S appuser -G appgroup
USER appuser

COPY --from=builder /app/dist ./dist
COPY --from=deps /app/node_modules ./node_modules

EXPOSE 3000
CMD ["node", "dist/main.js"]
```

### 3.2 Docker Checklist
- [ ] Multi-stage build (nhỏ hơn, secure hơn)
- [ ] Non-root user
- [ ] `.dockerignore` loại trừ: node_modules, .git, .env
- [ ] Health check trong Dockerfile
- [ ] Không pin `latest` tag → dùng version cụ thể
- [ ] Layer caching optimize (COPY package.json trước COPY . .)
- [ ] Secret không trong Dockerfile hay image

### 3.3 Docker Compose (Local Dev)
```yaml
version: '3.8'
services:
  api:
    build: ./apps/api
    ports: ['3001:3001']
    environment:
      DATABASE_URL: postgresql://postgres:password@db:5432/myapp
    depends_on: [db, redis]
    
  db:
    image: postgres:16-alpine
    volumes: ['postgres_data:/var/lib/postgresql/data']
    environment:
      POSTGRES_PASSWORD: password
      
  redis:
    image: redis:7-alpine
    
  qdrant:              # Vector DB cho AI
    image: qdrant/qdrant
    ports: ['6333:6333']
    
volumes:
  postgres_data:
```

---

## ✅ PHASE 4: RELEASE PROCESS

### 4.1 Semantic Versioning
```
MAJOR.MINOR.PATCH

PATCH (1.0.1): Bug fixes, backward compatible
MINOR (1.1.0): New features, backward compatible
MAJOR (2.0.0): Breaking changes

Pre-release:
1.1.0-alpha.1  → Internal testing
1.1.0-beta.1   → External beta testing
1.1.0-rc.1     → Release candidate
```

### 4.2 Release Checklist
- [ ] **CHANGELOG.md cập nhật** (Conventional Commits → auto-generate)
- [ ] Version bump trong package.json
- [ ] Release tag được tạo: `git tag v1.2.0`
- [ ] Release notes được publish (GitHub Releases)
- [ ] Database migrations verified trên staging
- [ ] Rollback plan documented
- [ ] On-call person được notify trước deploy prod
- [ ] Monitoring dashboard open trong khi deploy

### 4.3 Deployment Strategies
```
Rolling Update (default):
- Gradual replace old pods với new pods
- Zero downtime, nhưng cả 2 versions chạy cùng lúc
- Cần: backward-compatible migrations

Blue-Green:
- Deploy song song (blue=current, green=new)
- Switch traffic khi ready
- Instant rollback (switch lại)
- Tốn gấp đôi infrastructure

Canary:
- 5% traffic → new version
- Monitor metrics
- Tăng dần nếu stable
- Best practice cho AI features (test với real traffic)
```

---

## ✅ PHASE 5: POST-DEPLOYMENT

### 5.1 Smoke Tests (Chạy ngay sau deploy)
```
✅ Health check endpoint: GET /health → 200 OK
✅ Auth flow: POST /api/v1/auth/login → 200
✅ Core API: GET /api/v1/users/me → 200
✅ AI endpoint: POST /api/v1/ai/chat → responds
✅ Database: query thành công
✅ Cache: Redis connection OK
```

### 5.2 Monitoring trong 30 phút đầu
- [ ] Error rate: không tăng đột biến
- [ ] Latency p99: không tăng > 20%
- [ ] Memory/CPU: stable
- [ ] LLM error rate: stable
- [ ] Database connections: trong limit

### 5.3 Rollback Procedure
```
Khi nào rollback:
- Error rate tăng > 2x baseline
- P0 bug phát hiện sau deploy
- AI output bị regression nghiêm trọng

How to rollback:
1. Revert deployment: kubectl rollout undo deployment/api
2. Verify rollback thành công (smoke tests)
3. Notify team và stakeholders
4. Create hotfix branch để fix proper
5. Post-mortem sau khi ổn định
```

---

## ✅ PHASE 6: INFRASTRUCTURE AS CODE

### 6.1 Terraform Checklist
- [ ] State lưu remote (S3 + DynamoDB lock)
- [ ] State encrypt at rest
- [ ] `terraform plan` review trước `apply`
- [ ] Environment separation (workspace hoặc separate state)
- [ ] Không commit `.tfvars` chứa secrets
- [ ] Resource tagging: environment, project, owner

### 6.2 Kubernetes Checklist (Nếu dùng K8s)
- [ ] Resource requests và limits cho mọi container
- [ ] HPA (Horizontal Pod Autoscaler) setup
- [ ] Liveness và readiness probes
- [ ] PodDisruptionBudget cho HA
- [ ] Network policies (least privilege)
- [ ] RBAC configured đúng

---

## 🔴 CI/CD RED FLAGS

- [ ] ❌ Deploy thủ công trực tiếp lên production (không qua pipeline)
- [ ] ❌ Secrets hardcoded trong pipeline YAML
- [ ] ❌ No rollback plan trước khi deploy
- [ ] ❌ Không có staging environment
- [ ] ❌ E2E tests block mọi PR (quá chậm)
- [ ] ❌ Database migration chạy trong startup code (race condition khi scale)
- [ ] ❌ Deploy mà không ai theo dõi monitoring
