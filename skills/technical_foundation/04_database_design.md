# 04 — DATABASE DESIGN CHECKLIST
> Schema design, migrations, indexing, vector DB, caching

---

## ✅ PHASE 1: CHỌN DATABASE STACK

### 1.1 Database theo Use Case
| Loại dữ liệu | Database gợi ý | Ghi chú |
|--------------|---------------|---------|
| Relational data chính | PostgreSQL | Default choice, hỗ trợ JSON, pgvector |
| Document / flexible schema | MongoDB | Khi schema thay đổi nhiều |
| Cache / session | Redis | TTL, pub/sub, queue |
| Vector embeddings | pgvector / Qdrant / Pinecone | AI search |
| Time-series | TimescaleDB / InfluxDB | Metrics, logs |
| Search full-text | Elasticsearch / Typesense | Khi cần search nâng cao |
| File storage | S3 / Cloudflare R2 | Binary files |
| Graph data | Neo4j / FalkorDB | Relationship-heavy data |

- [ ] Quyết định primary database
- [ ] Quyết định caching layer
- [ ] Quyết định vector database (AI project bắt buộc)
- [ ] Document lý do chọn trong ADR

### 1.2 ORM / Query Builder
- [ ] **Prisma** (Node.js) — type-safe, auto-migration
- [ ] **Drizzle** (Node.js) — lightweight, SQL-like syntax
- [ ] **SQLAlchemy** (Python) — mature, flexible
- [ ] **GORM** (Go) — popular, feature-rich
- [ ] Không dùng raw SQL ở business logic (chỉ dùng khi optimize)

---

## ✅ PHASE 2: SCHEMA DESIGN

### 2.1 Base Fields (Bắt buộc cho mọi table)
```sql
id          UUID PRIMARY KEY DEFAULT gen_random_uuid()
created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
updated_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
-- Soft delete (khuyến nghị):
deleted_at  TIMESTAMPTZ NULL
```
- [ ] Dùng UUID thay vì auto-increment INT (phân tán tốt hơn)
- [ ] Mọi timestamp đều là TIMESTAMPTZ (có timezone)
- [ ] Soft delete bằng `deleted_at` (không xóa thật dữ liệu)

### 2.2 Naming Conventions
- [ ] Table names: `snake_case`, số nhiều (`users`, `ai_conversations`)
- [ ] Column names: `snake_case`
- [ ] Foreign keys: `{table_singular}_id` (ví dụ: `user_id`)
- [ ] Boolean: prefix `is_`, `has_`, `can_` (ví dụ: `is_active`)
- [ ] Junction tables: `{table1}_{table2}` (ví dụ: `user_roles`)

### 2.3 Relationships
- [ ] Định nghĩa rõ cardinality (1:1, 1:N, N:N)
- [ ] N:N đều có junction table với metadata riêng
- [ ] Cascading rõ ràng: ON DELETE CASCADE hay RESTRICT?
- [ ] Không có circular foreign key dependencies

### 2.4 Data Integrity
- [ ] NOT NULL constraints rõ ràng (không để implicit null)
- [ ] CHECK constraints cho business rules
- [ ] UNIQUE constraints thay vì chỉ dựa vào application code
- [ ] Enum types cho status fields (không dùng string tự do)

---

## ✅ PHASE 3: INDEXING STRATEGY

### 3.1 Index Cơ Bản
- [ ] Index trên tất cả foreign keys
- [ ] Index trên columns thường dùng trong WHERE clause
- [ ] Index trên columns thường ORDER BY / GROUP BY
- [ ] Composite index: thứ tự columns theo selectivity (high → low)
- [ ] Partial index cho subset data (ví dụ: WHERE is_active = TRUE)

### 3.2 Index Nâng Cao
- [ ] GIN index cho JSONB, array, full-text search (PostgreSQL)
- [ ] BRIN index cho time-series data
- [ ] Covering index (INCLUDE) để tránh table lookup
- [ ] Vector index (HNSW hoặc IVF) cho pgvector

### 3.3 Anti-patterns Index
- [ ] ❌ Không index mọi column → overhead write
- [ ] ❌ Index trên boolean column ít distinct values
- [ ] ❌ Quên index sau khi thêm foreign key
- [ ] Review EXPLAIN ANALYZE trước khi thêm index mới

---

## ✅ PHASE 4: MIGRATIONS

### 4.1 Migration Principles
- [ ] Mỗi migration: 1 thay đổi logical duy nhất
- [ ] Migration có thể chạy idempotent (an toàn khi chạy lại)
- [ ] Luôn có `up` và `down` migration
- [ ] Test migration trên staging trước production
- [ ] Không sửa migration đã chạy → tạo migration mới

### 4.2 Zero-Downtime Migration Patterns
```
Thêm column mới:
Step 1: Add nullable column (không break existing code)
Step 2: Deploy code viết vào cả column cũ và mới
Step 3: Backfill dữ liệu cũ
Step 4: Add NOT NULL constraint
Step 5: Deploy code chỉ dùng column mới
Step 6: Drop column cũ

Rename column:
Step 1: Add column mới
Step 2: Sync data cả 2 column
Step 3: Migrate code sang column mới
Step 4: Drop column cũ
```
- [ ] Không bao giờ drop column trong cùng deployment với code change

### 4.3 Kiểm Tra Trước Migration
- [ ] Estimate thời gian chạy migration trên data volume thực
- [ ] Migration > 1 phút → cần online migration tool
- [ ] Lock table? → dùng pg_repack hoặc gh-ost
- [ ] Backup trước mọi migration production

---

## ✅ PHASE 5: QUERY OPTIMIZATION

- [ ] Dùng `EXPLAIN ANALYZE` để debug slow queries
- [ ] N+1 query problem: dùng eager loading / DataLoader
- [ ] Pagination: cursor-based thay vì OFFSET cho dataset lớn
- [ ] Bulk insert thay vì insert từng row
- [ ] Connection pooling: PgBouncer hoặc built-in pooler
- [ ] Read replicas cho read-heavy workloads

---

## ✅ PHASE 6: VECTOR DATABASE (AI Project)

### 6.1 Vector Schema Design
```
Collection: knowledge_base
Fields:
- id: UUID
- content: text (original chunk)
- embedding: vector(1536)  // dimension theo model
- metadata:
    - source_id: UUID
    - source_type: 'document' | 'webpage' | 'ticket'
    - created_at: timestamp
    - section: string
    - language: string
- tenant_id: UUID  // multi-tenant isolation
```
- [ ] Metadata đủ để filter và trace về nguồn gốc
- [ ] Namespace/collection phân tách theo tenant
- [ ] TTL cho embeddings của dữ liệu thay đổi thường xuyên

### 6.2 Re-indexing Strategy
- [ ] Khi nào cần re-embed toàn bộ? (khi đổi embedding model)
- [ ] Incremental update khi document thay đổi
- [ ] Version tracking cho embeddings

---

## ✅ PHASE 7: CACHING LAYER (Redis)

### 7.1 Caching Patterns
- [ ] **Cache-aside**: app check cache → miss → DB → update cache
- [ ] **Write-through**: write cache và DB cùng lúc
- [ ] **Write-behind**: write cache → async write DB (rủi ro data loss)
- [ ] **Read-through**: cache tự fetch từ DB khi miss

### 7.2 Cache Keys & TTL
```
Format: {service}:{entity}:{id}:{variant}
Ví dụ: api:user:uuid-123:profile
        ai:response:hash-abc123
        session:token:abc
```
- [ ] TTL phù hợp với tần suất thay đổi data
- [ ] Cache invalidation strategy rõ ràng
- [ ] Không cache sensitive data (PII, credentials)
- [ ] Semantic cache cho AI responses (same-ish queries)

---

## 🔴 DATABASE RED FLAGS

- [ ] ❌ Lưu password dạng plain text (dùng bcrypt/argon2)
- [ ] ❌ Store files/blobs trong database (dùng S3)
- [ ] ❌ Không có backup strategy
- [ ] ❌ Production database không có connection limit
- [ ] ❌ Không monitor slow query log
- [ ] ❌ Schema change trực tiếp trên production không qua migration
