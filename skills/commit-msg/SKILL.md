---
name: commit-msg
description: |
  Generate professional git commit messages from staged or unstaged changes,
  following Conventional Commits format and best practices.
  
  ALWAYS use this skill when the user wants to:
  - Write, generate, or create a commit message
  - Commit staged or unstaged code changes
  - Summarize code changes for a PR or commit
  - Says anything like "commit", "git add", "staged changes", "tạo commit",
    "viết commit", "커밋 메시지" in any language
  
  Language is auto-detected from the user's message, or can be forced with
  --vn (Vietnamese) or --en (English) flags.
---

# Commit Message Generator

## Overview

Generate professional commit messages from git changes following
[Conventional Commits](https://www.conventionalcommits.org/) + Chris Beams' seven rules.

---

## Execution Flow

### Step 1 — Locate and run the analyzer

Find the script relative to this SKILL.md, then run:

```bash
# Staged changes (most common)
python3 <skill-dir>/scripts/analyze_diff.py --staged --json

# Unstaged working-tree changes
python3 <skill-dir>/scripts/analyze_diff.py --unstaged --json

# Large repos — force summary mode
python3 <skill-dir>/scripts/analyze_diff.py --staged --summary --json
```

> If no staged changes exist, suggest: `git add <files>` and stop.

**Output includes:**
```json
{
  "files": ["src/auth.js"],
  "file_status": [{"status": "modified", "file": "src/auth.js"}],
  "stats": {"files_changed": 2, "insertions": 45, "deletions": 12},
  "diff": "diff --git a/src/auth.js ...",
  "diff_type": "full",
  "has_changes": true,
  "mode": "staged",
  "context": {
    "branch": "feat/oauth-refresh",
    "recent_commits": ["abc1234 fix(api): handle timeout"],
    "project_types": ["node", "typescript"]
  }
}
```

---

### Step 2 — Detect language

**Priority order:**

1. **Explicit flag** in user message:
   - `--vn` or `-vn` or `vn` → **Vietnamese**
   - `--en` or `-en` or `en` → **English**

2. **Auto-detect** from user's message keywords:
   | Vietnamese | English |
   |---|---|
   | tạo, sửa, thêm, viết, tiếng việt | create, fix, add, update, english |

3. **Default**: match the language the user is writing in (Vietnamese message → Vietnamese commit; English message → English commit)

4. **Only ask** if no signal at all.

---

### Step 3 — Analyze changes using context

Use **all available context** to generate a precise message:

| Signal | Use for |
|---|---|
| `diff` content | What changed (type, scope, details) |
| `branch` name | Infer scope and feature intent |
| `recent_commits` | Match style/conventions already used in this repo |
| `project_types` | Tech-specific vocabulary (e.g. "hook" for React, "handler" for Go) |
| `file_status` | Identify if it's a refactor, new feature, deletion, etc. |

**Determine:**
- **Type**: `feat` / `fix` / `refactor` / `docs` / `style` / `test` / `chore` / `perf`
- **Scope**: affected module or component (from file paths or branch name)
- **Breaking change**: API removal, signature change, incompatible behavior
- **Why** this change was made (not just *what*)

---

### Step 4 — Generate commit message

**Format:**
```
<type>(<scope>): <subject>

<body>

<footer>
```

**Rules:**
| Part | Rule |
|---|---|
| Subject | ≤ 50 chars, imperative mood, no trailing period |
| Type | `feat\|fix\|refactor\|docs\|style\|test\|chore\|perf` |
| Scope | Optional, lowercase (e.g. `auth`, `api`, `ui`) |
| Body | Wrap at 72 chars. Explain **WHY** and **WHAT**, not HOW |
| Footer | `BREAKING CHANGE:`, `Closes #N`, `Fixes #N` |

**Breaking change marker:** Add `!` after type/scope → `feat(api)!: ...`

---

### Step 5 — Self-validate before presenting

- [ ] Subject ≤ 50 characters
- [ ] Imperative mood: `Add` not `Added`, `Fix` not `Fixed`
- [ ] No period at end of subject line
- [ ] Body lines ≤ 72 characters
- [ ] Type prefix matches the actual change
- [ ] Body explains **why**, not how
- [ ] Language matches detected/chosen language

---

### Step 6 — Present result

Display in a fenced code block. If multiple interpretations are valid, offer 2 variants (e.g. `feat` vs `refactor`) with a brief explanation.

---

## Examples

### English — Feature
```
feat(auth): add OAuth2 token refresh mechanism

Prevent session expiration by automatically refreshing tokens 5 minutes
before they expire. Includes exponential backoff retry for network failures.

- Add RefreshTokenService class
- Implement exponential backoff retry
- Add token refresh event hooks

Closes #234
```

### English — Bug Fix
```
fix(api): prevent race condition in concurrent requests

Concurrent API calls could override each other's auth headers, causing
intermittent 401 errors in production. Serialized header updates with
a mutex-backed request queue.

Fixes #456
```

### Vietnamese — Feature
```
feat(auth): thêm cơ chế tự động làm mới token

Tránh hết phiên đăng nhập bằng cách làm mới token trước 5 phút khi
hết hạn. Hỗ trợ retry với exponential backoff khi lỗi mạng.

- Thêm class RefreshTokenService
- Triển khai exponential backoff retry
- Thêm event hooks cho token refresh

Closes #234
```

### Vietnamese — Bug Fix
```
fix(api): sửa race condition khi gọi API đồng thời

Các API call đồng thời có thể ghi đè auth header của nhau, gây lỗi 401
không ổn định trên production. Thêm request queue với mutex lock để
serialize việc cập nhật header.

Fixes #456
```

### Breaking Change
```
feat(api)!: migrate authentication to JWT tokens

Replace deprecated session-based auth with stateless JWT. All clients
must update request headers before the next release.

BREAKING CHANGE: Use `Authorization: Bearer <token>` header instead of
session cookies. See docs/migration-v2.md for upgrade guide.

Refs #789
```

---

## Edge Cases

| Situation | Action |
|---|---|
| No staged/unstaged changes | Show hint: `git add <files>` and stop |
| >100 files changed | Warn user, suggest splitting into smaller commits |
| Binary files only | Note in body, skip diff analysis |
| Merge commit detected | Suggest using default merge message |
| Ambiguous type | Offer 2 variants with explanation |
| No recent commits (first commit) | Use `chore: initial commit` template |
