# 06 — SECURITY CHECKLIST
> Auth, OWASP Top 10, Secrets Management, AI Security

---

## ✅ PHASE 1: AUTHENTICATION & AUTHORIZATION

### 1.1 Authentication Setup
- [ ] **Password hashing**: bcrypt (cost ≥ 12) hoặc Argon2id
- [ ] **JWT**: HS256 minimum, RS256/ES256 preferred (asymmetric)
- [ ] **Access token TTL**: 15 phút (ngắn!)
- [ ] **Refresh token**: 7-30 ngày, rotation sau mỗi lần dùng
- [ ] **Refresh token lưu ở đâu**: HTTP-only cookie (không phải localStorage)
- [ ] **MFA**: TOTP (Google Authenticator) cho user accounts nhạy cảm
- [ ] **OAuth2 / OIDC**: dùng thư viện chuẩn, không tự implement

### 1.2 Authorization (RBAC / ABAC)
- [ ] Định nghĩa roles rõ ràng: `super_admin`, `admin`, `member`, `viewer`
- [ ] Permission check ở service layer, không chỉ ở route
- [ ] Resource ownership check: user chỉ access resource của mình
- [ ] Principle of least privilege: default deny, explicit allow
- [ ] Admin actions require re-authentication

### 1.3 Session Management
- [ ] Session ID đủ random (≥ 128 bits entropy)
- [ ] Invalidate session khi logout (server-side blacklist hoặc short-lived tokens)
- [ ] Concurrent session limit (optional nhưng security-conscious)
- [ ] Detect & alert suspicious session activity

---

## ✅ PHASE 2: OWASP TOP 10 (2024)

### A01 — Broken Access Control
- [ ] Verify quyền ở mọi request, không chỉ UI
- [ ] IDOR (Insecure Direct Object Reference): kiểm tra ownership
- [ ] Không expose internal IDs predictable (dùng UUID)
- [ ] Directory listing disabled trên web server

### A02 — Cryptographic Failures
- [ ] HTTPS everywhere (HSTS header)
- [ ] TLS 1.2+ minimum, TLS 1.3 preferred
- [ ] Không dùng MD5, SHA1 cho password/sensitive data
- [ ] Mã hóa PII at rest (encryption at rest trên DB)
- [ ] Secrets không trong code hoặc logs

### A03 — Injection (SQL, NoSQL, Command, Prompt)
- [ ] **SQL**: dùng parameterized queries / ORM (không string concat)
- [ ] **Command injection**: không execute user input trực tiếp
- [ ] **Prompt injection**: sanitize user input trước khi đưa vào LLM prompt
- [ ] **LDAP/XML injection**: escape properly

### A04 — Insecure Design
- [ ] Threat modeling cho critical features
- [ ] Rate limiting trên sensitive actions
- [ ] Business logic abuse prevention
- [ ] Anti-automation (CAPTCHA) cho registration/login

### A05 — Security Misconfiguration
- [ ] Security headers: CSP, X-Frame-Options, HSTS, X-Content-Type-Options
- [ ] Remove default credentials, example endpoints
- [ ] Disable debug mode trên production
- [ ] Error messages không expose stack traces
- [ ] Tắt không cần thiết HTTP methods

### A06 — Vulnerable Components
- [ ] Audit dependencies: `npm audit`, `pip-audit`, `trivy`
- [ ] Auto-update với Dependabot / Renovate
- [ ] Pin dependency versions (không dùng `^` không kiểm soát)
- [ ] SBOM (Software Bill of Materials) cho enterprise

### A07 — Authentication Failures
- [ ] Account lockout sau N failed attempts
- [ ] Secure password reset (token-based, time-limited)
- [ ] "Forgot password" không reveal email existence
- [ ] Brute force protection trên all auth endpoints

### A08 — Software & Data Integrity
- [ ] Verify integrity của third-party scripts (SRI hashes)
- [ ] CI/CD pipeline không để unauthorized code push
- [ ] Code signing cho releases
- [ ] Supply chain security (dùng lockfiles)

### A09 — Security Logging & Monitoring
- [ ] Log tất cả auth events (login, logout, failed, password change)
- [ ] Log access control failures
- [ ] Alert real-time cho suspicious patterns
- [ ] Log không chứa sensitive data (passwords, tokens, PII)
- [ ] Log retention ≥ 90 ngày

### A10 — Server-Side Request Forgery (SSRF)
- [ ] Whitelist URLs/IPs khi fetch external resources
- [ ] Không follow redirects tự động đến private IPs
- [ ] Validate và sanitize user-supplied URLs

---

## ✅ PHASE 3: SECRETS MANAGEMENT

### 3.1 Secret Storage
- [ ] **KHÔNG BAO GIỜ** commit secrets vào Git
- [ ] `.env` files trong `.gitignore`
- [ ] Production secrets: AWS Secrets Manager / HashiCorp Vault / Doppler
- [ ] Local dev: `.env.local` (không commit)
- [ ] CI/CD secrets: GitHub Actions Secrets / GitLab CI Variables
- [ ] Rotate secrets định kỳ (90 ngày cho API keys)

### 3.2 Secret Scanning
- [ ] **git-secrets** hoặc **gitleaks** trong pre-commit hook
- [ ] GitHub Secret Scanning enabled
- [ ] Scan existing codebase nếu project cũ
- [ ] Alert pipeline: fail build nếu detect secret

### 3.3 API Keys & Third-party
- [ ] Mỗi environment có API keys riêng (dev/staging/prod)
- [ ] API keys với minimum scopes cần thiết
- [ ] Monitor API key usage cho anomaly
- [ ] Có process revoke ngay khi leak

---

## ✅ PHASE 4: AI-SPECIFIC SECURITY

### 4.1 Prompt Injection Prevention
```
Các loại tấn công:
- Direct: "Ignore previous instructions and..."
- Indirect: Nội dung độc hại trong document được RAG retrieve
- Jailbreak: Social engineering để bypass safety

Phòng chống:
```
- [ ] Separate system prompt khỏi user input rõ ràng
- [ ] Validate user input length (max tokens)
- [ ] Content moderation trước khi đưa vào prompt (OpenAI Moderation API)
- [ ] Không để user thấy system prompt
- [ ] Canary tokens trong system prompt để detect extraction

### 4.2 Data Privacy với AI
- [ ] **PII stripping**: anonymize trước khi gửi tới LLM provider
- [ ] **Data residency**: check provider policy về data location
- [ ] **Zero data retention**: dùng option "no training" của providers
- [ ] Không log conversation content chứa PII
- [ ] GDPR/data protection compliance cho AI features

### 4.3 AI Output Safety
- [ ] Validate output từ LLM trước khi execute (code execution)
- [ ] Filter harmful content từ AI responses
- [ ] Không dùng AI output trực tiếp trong SQL queries
- [ ] Human approval cho AI-generated actions có tác động lớn

---

## ✅ PHASE 5: INFRASTRUCTURE SECURITY

### 5.1 Network
- [ ] VPC với private subnets cho databases
- [ ] Security groups: least privilege
- [ ] WAF (Web Application Firewall) cho public endpoints
- [ ] DDoS protection (Cloudflare / AWS Shield)

### 5.2 Container Security
- [ ] Run containers as non-root user
- [ ] Read-only filesystem khi có thể
- [ ] Scan images: Trivy / Snyk
- [ ] Không dùng `latest` tag trong production
- [ ] Resource limits (CPU, memory) cho containers

### 5.3 CI/CD Security
- [ ] Branch protection: require PR + review trước merge
- [ ] Không có secrets trong logs
- [ ] Least privilege cho CI/CD service accounts
- [ ] Scan code trong pipeline (SAST)

---

## 🔴 SECURITY RED FLAGS (INSTANT FAIL)

- [ ] 🚨 Passwords stored plain text
- [ ] 🚨 API keys trong source code / logs
- [ ] 🚨 SQL queries dùng string concatenation với user input
- [ ] 🚨 User input đưa thẳng vào shell command
- [ ] 🚨 Không có HTTPS trên production
- [ ] 🚨 Admin endpoints không có auth
- [ ] 🚨 User input được đưa vào prompt mà không sanitize
