---
name: vibe-security
description: 對 Vibe Coding 專案執行資安威脅建模、LLM 語意漏洞掃描，並在提出的 Diff 變更報告獲得確認後進行修復與驗證。當使用者要求資安體檢、檢查 RLS/Race Condition 或輸入 /vibe-security 時使用。
disable-model-invocation: true
context: inline
allowed-tools: Read Grep Glob Bash(git diff *) Bash(git status *)
argument-hint: "[scan|define|fix|verify] [finding-id]"
---

# Vibe Coding 資安防護工作流

本 Skill 專為 **PostgreSQL / Supabase + Node.js** 架構設計，採用純 LLM 語意數據流追蹤（Taint Analysis）進行邏輯審查。

## 最高安全憲法 (Security Invariants)
1. **資料庫層級隔離 (RLS)**：存取 `users`、`orders`、`documents` 等資料表時，必須啟用 Supabase RLS Policy。
2. **立即預扣機制**：AI 運算或扣點邏輯必須在後端採用樂觀鎖/預扣，嚴防 Race Condition 時間差漏洞。
3. **信任邊界管理**：所有輸入視為不可信，嚴禁在前端進行點數或權限計算。

---

## 執行步驟指南

### 1. 策略定義階段 (`/vibe-security define`)
檢查專案根目錄，若無 `security.md` 則自動分析架構並寫入 5 大資安問題（Assets, Permissions, Trust Boundary, Invariants, Attack Surface）。

### 2. LLM 語意掃描階段 (`/vibe-security scan`)
1. 讀取 `security.md` 憲法條款。
2. 進行跨檔案語意審查，追蹤資料從前端 input 跨越信任邊界至後端 API 與 PostgreSQL 的路徑。
3. 產出漏洞清單（標註 HIGH / MEDIUM / LOW），重點列出：
   - 缺少 RLS 的 SQL 表格。
   - 未預扣即執行外部 AI 呼叫的 Race Condition 破口。

### 3. 修補預覽與 Diff 確認階段 (`/vibe-security fix $ARGUMENTS`)
1. **生成 Diff 報告**：AI 針對指定的 Finding ID 生成修復程式碼，並使用 `git diff` 語法輸出變更對比報告。
2. **等待人工確認**：**暫停執行**，向使用者說明修改原因（例如：補上 RLS 門禁政策或 SQL 交易鎖），等待使用者明確回覆「確認修改」或「Cancel」。
3. **套用變更**：使用者確認後才將變更寫入檔案。

### 4. 重新驗證階段 (`/vibe-security verify $ARGUMENTS`)
再次模擬攻擊路徑，驗證漏洞是否已被徹底封死且無迴歸錯誤。
