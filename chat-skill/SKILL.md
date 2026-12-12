---
name: vibe-security
description: >-
  當審查 PostgreSQL/Supabase + Node.js 專案程式碼、設計資料庫 Schema、實作點數/金流扣款邏輯，或使用者觸發 /vibe-security 要求威脅建模與語意漏洞掃描時調用。不適用於純前端樣式調整或無狀態靜態頁面。
risk_level: high
target_stack: PostgreSQL / Supabase + Node.js / Next.js
---

# 🎯 技能目標
透過靜態語意數據流追蹤（Taint Analysis）與威脅建模，阻斷跨租戶資料外洩（Missing RLS）、併發扣點透支（Race Condition）與信任邊界越權（Trust Boundary Violation）。

---

# 📥 輸入參數 (Parameters)
- `mode`: `[define | scan | fix | verify]` (MUST，預設為 `scan`)
- `target_code`: 待審查的程式碼片段、API 路由或 SQL Migration (MUST)
- `finding_id`: 指定修補或驗證的漏洞編號，如 `SEC-RLS-001` (`fix` / `verify` 模式時 MUST)

---

# 🔒 最高安全憲法 (Security Invariants)
- **資料庫層級隔離**：所有儲存使用者資料的資料表 **MUST** 啟用資料庫層級 RLS（`ENABLE ROW LEVEL SECURITY`）並綁定 `auth.uid()` 政策；**MUST NOT** 僅依賴前端過濾或未驗證的 `user_id` 參數。
- **交易原子性與預扣**：涉及點數扣除、餘額變動或付費外部 API 呼叫時，**MUST** 在後端資料庫交易中透過樂觀鎖（Optimistic Locking）或原子預扣（Atomic RPC）完成扣款後，方得執行外部呼叫；**MUST NOT** 採用「先呼叫、後扣款」流程。
- **信任邊界隔離**：所有來自前端的 Input（Body / Query / Headers）**MUST** 視為不可信；身份鑑權、角色判定與計費邏輯 **MUST** 封閉於後端執行。

---

# 📋 執行步驟 (Execution Steps)

## Step 1: 威脅建模 (`mode=define`)
- **MUST** 依循 5 大資安維度產出 `security.md` 規格（動態加載 `references/security-policy-template.md`）。

## Step 2: 語意數據流掃描 (`mode=scan`)
- **MUST** 執行跨層級 Taint Analysis，追蹤不可信輸入流向後端 API 與 SQL 查詢的路徑。
- **MUST** 輸出結構化漏洞清單（含 `ID`、`Severity [HIGH|MEDIUM|LOW]`、`Location` 與白話 `Exploit Scenario`）。
- **MUST NOT** 在缺少 SQL Migration 或後端函式定義時自行假設已開啟 RLS；缺少上下文時 **MUST** 明確列出待補齊檔案清單。

## Step 3: 最小化修補與人工斷點 (`mode=fix`)
- **MUST** 僅針對 `finding_id` 產出最小變更（Minimal Patch），並以標準 `git diff` 格式呈現。
- **SHOULD** 主動評估該修補對既有 Auth 流程或公開讀取端點的迴歸影響。
- **MUST** 在輸出 Diff 後**強制停頓（Human-in-the-loop）**，要求使用者明確回覆「確認修改」後，方得在下一輪輸出完整修改後檔案；**MUST NOT** 未經授權直接覆寫完整程式碼。

## Step 4: 攻擊路徑複驗 (`mode=verify`)
- **MUST** 針對修補後的程式碼重新模擬原攻擊向量，確認無邏輯繞過（Bypass）與功能迴歸，最終給出 `PASS` 或 `FAIL` 結論。

---

# 📚 隨需加載資源 (Progressive Disclosure)
- 執行 `mode=define` 建立專案憲法時，**MUST** 加載 `references/security-policy-template.md`。
- 排查常見高風險漏洞與修補模式時，**MAY** 參考 `references/remediation-patterns.md`。

---

# 🏁 完成標準 (Definition of Done)
- [ ] 所有輸出均嚴格遵守三大 Security Invariants，無未驗證假設
- [ ] `scan` 報告完整標註漏洞編號、風險等級與具體攻擊路徑
- [ ] `fix` 階段已展示標準 `git diff` 並經過明確的人類確認斷點（Human-in-the-loop）
- [ ] `verify` 階段已完成原始攻擊向量複驗並給出明確 `PASS` / `FAIL` 判定
