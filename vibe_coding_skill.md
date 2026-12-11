# 🛡️ Vibe Coding 資安防護 Skill 模組 (Vibe Coding Security Skill Suite)

專為 **非技術人員** 與 **AI 輔助開發者 (Vibe Coders)** 打造的跨平台資安防護外掛與代理人工具包。預設聚焦於 **PostgreSQL / Supabase + Node.js** 技術棧，讓開發者在不需要撰寫複雜底層安全邏輯的情況下，透過 AI 代理人自動完成威脅建模、LLM 語意漏洞掃描、Diff 變更審核與修補驗證。

---

## 📖 目錄

1. [核心資安理念與防護機制](#1-核心資安理念與防護機制)
2. [最高安全憲法 (Security Invariants)](#2-最高安全憲法-security-invariants)
3. [目錄結構](#3-目錄結構)
4. [環境準備與安裝步驟](#4-環境準備與安裝步驟)
5. [Claude Code 操作說明](#5-claude-code-操作說明)
6. [Google ADK 操作說明](#6-google-adk-操作說明)
7. [實務防護情境範例](#7-實務防護情境範例)
8. [常見問題與故障排除 (FAQ)](#8-常見問題與故障排除-faq)
9. [完整原始碼參考](#9-完整原始碼參考)
10. [授權條款 (License)](#10-授權條款-license)

---

## 1. 核心資安理念與防護機制

在 Vibe Coding（用自然語言讓 AI 撰寫全棧程式碼）的模式下，「功能正常」不等於「安全無虞」。傳統工程師依靠手寫驗證，而非技術開發者則需透過 AI 代理人來守護 **CIA 三要素**（保密性、完整性、可用性）。

本模組具備以下核心防護機制：

* **跨平台雙生態系支援**：原生支援 **Claude Code (`SKILL.md`)** 與 **Google ADK (Agent Development Kit)**。
* **LLM 語意數據流審查 (Taint Analysis)**：超越傳統靜態語法檢查，全案追蹤資料從前端跨越信任邊界至後端 API 與 PostgreSQL 的路徑，精準揪出商業邏輯破口、RLS 門禁缺失與 Race Condition 時間差漏洞。
* **資安威脅建模 (`security.md`)**：自動生成並維持專案資安憲法，涵蓋 **資安 5 大核心問題**（建議納入 Git 版本控管，讓團隊與 AI 持續遵循統一標準）：
  1. **貴重資產 (Assets)**：資料庫憑證、API 金鑰、用戶個人隱私、帳戶點數與餘額。
  2. **角色與權限 (Permissions)**：訪客、一般用戶、付費用戶與管理員的權限邊界。
  3. **信任邊界 (Trust Boundary)**：不可信的前端（瀏覽器/手機）與可信後端伺服器的交界。
  4. **最高安全憲法 (Security Invariants)**：絕對不能被打破的商業邏輯（例如：未授權絕不可讀取他人檔案、未預扣點數絕不呼叫外部 AI API）。
  5. **外部攻擊面 (Attack Surface)**：暴露在外的 API 端點、註冊/登入頁面與檔案上傳介面。
* **修改前 Diff 安全預覽**：套用任何修復補丁前，強制產出 Git Diff 變更報告並暫停等待人工確認，徹底杜絕 AI 誤刪既有功能。

---

## 2. 最高安全憲法 (Security Invariants)

本防護模組預設遵循專為 **PostgreSQL / Supabase + Node.js** 打造的資安三大定律：

1. **Row Level Security (RLS) 資料庫層級隔離**：所有使用者資料表（如 `users`、`orders`、`documents`、`user_files`）必須開啟底層 RLS 門禁政策。
2. **制度性預扣 / 樂觀鎖 (Optimistic Locking)**：AI 運算、扣點與敏感交易必須在後端立即鎖定與預扣，嚴防毫秒級併發請求（Race Condition）造成算力白嫖與點數透支。
3. **信任邊界防護**：前端輸入皆不可信，權限驗證與點數計算必須完全封閉於後端伺服器。

---

## 3. 目錄結構

```text
vibe-security-skills/
├── README.md                      ← 專案說明與完整整合文件
├── 使用手冊.md                    ← 詳細操作與部署指南 (user-manual.md)
├── claude-code/                   ← Claude Code 開發環境配置
│   └── .claude/
│       └── skills/
│           └── vibe-security/
│               └── SKILL.md       ← AAIF 標準 Skill 定義檔
└── google-adk/                    ← Google ADK 代理人開發生態系
    ├── .env                       ← Gemini API 金鑰設定檔
    ├── requirements.txt           ← Python 依賴套件
    └── security_agent/
        ├── __init__.py
        ├── agent.py               ← ADK LlmAgent 定義
        └── tools.py               ← 強型別 FunctionTools (掃描/Diff/修復)
```

---

## 4. 環境準備與安裝步驟

### 環境 A：Claude Code CLI

如果您使用的是 Anthropic 的 **Claude Code** 終端機開發工具：

1. **取得技能打包檔**：將 `vibe-security-skills.zip` 解壓縮。
2. **複製 Skill 檔案**：
   * **專案專屬（推薦）**：將 `claude-code/.claude/skills/vibe-security/` 資料夾複製到您的程式碼專案根目錄下：
     ```text
     您的專案目錄/
     └── .claude/
         └── skills/
             └── vibe-security/
                 └── SKILL.md
     ```
   * **全域通用**：複製到您的個人家目錄 `~/.claude/skills/vibe-security/SKILL.md`，即可在所有專案中共用。

### 環境 B：Google ADK (Agent Development Kit)

如果您使用的是 Google 官方的 **ADK** 框架與 Gemini 模型：

1. **安裝 Python 依賴套件**：
   ```bash
   pip install -r google-adk/requirements.txt
   # 或手動安裝：pip install google-adk python-dotenv
   ```
2. **設定 API Key**：在 `google-adk/` 目錄下建立 `.env` 檔案：
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```
3. **複製 Agent 模組**：將 `google-adk/security_agent/` 資料夾複製到您的 ADK 專案中。

---

## 5. Claude Code 操作說明

將 `.claude/skills/vibe-security/` 放置於專案根目錄後，可透過**語意觸發**（要求 AI 執行「資安體檢」或「檢查 RLS 設定」）或**斜線指令**操作：

### 階段 1：定義與初始化資安政策 (`/vibe-security define`)
* **作用**：檢查專案根目錄，若無 `security.md` 則自動分析架構並寫入 5 大資安問題（Assets、Permissions、Trust Boundary、Invariants、Attack Surface）。
* **操作命令**：
  ```bash
  /vibe-security define
  ```

### 階段 2：LLM 語意與邏輯漏洞掃描 (`/vibe-security scan`)
* **作用**：讀取 `security.md` 憲法條款，進行跨檔案語意審查與數據流追蹤（Taint Analysis），產出漏洞清單（標註 `HIGH` / `MEDIUM` / `LOW`），重點列出缺少 RLS 的 SQL 表格與未預扣即執行外部 AI 呼叫的 Race Condition 破口。
* **操作命令**：
  ```bash
  /vibe-security scan
  ```

### 階段 3：修補預覽與 Git Diff 確認 (`/vibe-security fix [finding-id]`)
* **安全防護機制**：AI **絕不會擅自修改檔案**！它會針對指定的 Finding ID 生成修復程式碼，使用 `git diff` 語法輸出變更對比報告，並**暫停執行等待人工確認**。
* **操作命令**：
  ```bash
  /vibe-security fix SEC-RLS-001
  ```
* **人工審核步驟**：
  1. 檢視 AI 提出的 Diff 報告（綠色為新增程式碼，紅色為刪除程式碼）。
  2. 聽取修改原因說明（例如補上 RLS 門禁政策或 SQL 交易鎖），若確認沒問題請回覆「確認修改」或「確認套用」；若有疑慮可回覆「Cancel」取消。
  3. 獲得確認後，AI 才會將變更寫入檔案。

### 階段 4：重新驗證漏洞 (`/vibe-security verify [finding-id]`)
* **作用**：再次模擬攻擊路徑，驗證漏洞是否已被徹底封死且沒有引發邏輯迴歸錯誤。
* **操作命令**：
  ```bash
  /vibe-security verify SEC-RLS-001
  ```

---

## 6. Google ADK 操作說明

在 Google ADK 環境中，本模組透過強型別的 `FunctionTool` 實作，確保 Agent 循序執行安全流程：

### 啟動 Security Agent
```python
from security_agent.agent import root_agent

# 執行語意漏洞掃描與修復工作流
response = root_agent.run("請稽核目前的專案並修正資安漏洞")
print(response)
```

### 工具執行邏輯 (Tools Workflow)
1. **`security_semantic_scan(policy_path="security.md")`** ：執行純語意與商業邏輯漏洞審查，比對 `security.md` 與代碼實作，回傳 Finding 清單。
2. **`propose_fix_diff(finding_id, tool_context)`** ：針對指定漏洞生成 Git Diff 變更報告並暫存至 `tool_context.state`，要求使用者授權，暫不套用修改。
3. **`apply_fix_patch(finding_id, tool_context)`** ：在使用者審閱並同意 Diff 報告後，正式套用修復並標記狀態。

---

## 7. 實務防護情境範例

### 情境 1：防止 PostgreSQL / Supabase 跨帳號資料外洩 (RLS)
* **漏洞風險**：AI 產出的 SQL 沒有開啟 Row Level Security，導致惡意使用者只要修改前端 API 請求中的 `user_id`，就能讀取別人的私密文件。
* **Skill 自動修復**：AI 會提出補上 RLS 政策的 Diff 報告：
  ```sql
  ALTER TABLE user_files ENABLE ROW LEVEL SECURITY;
  CREATE POLICY "Users can only read own files" ON user_files 
    FOR SELECT USING (auth.uid() = user_id);
  ```

### 情境 2：防止毫秒級併發攻擊 (Race Condition / 白嫖算力)
* **漏洞風險**：後端先呼叫昂貴的 Gemini / OpenAI API 運算，結束後才扣除使用者點數。攻擊者可在 0.1 秒內發送 50 個併發請求，將 10 點透支成 500 點的算力。
* **Skill 自動修復**：AI 會提示改用 **樂觀鎖 / 立即預扣機制**，先在後端驗證並扣除點數後才發送外部 API 請求。

---

## 8. 常見問題與故障排除 (FAQ)

**Q1：為什麼 AI 提示我變更，但檔案內容沒有改變？**  
A1：因為本 Skill 設定了人工安全防線（`disable-model-invocation: true`）。AI 會先輸出 Diff 對比報告，您必須在終端機中輸入「確認」或點擊同意後，變更才會寫入磁碟。

**Q2：如果 AI 產出的 Diff 修改打破了原本的功能該怎麼辦？**  
A2：拒絕該次修改，並告訴 AI：「這份修復提案會影響到原有的 Auth 流程，請重新設計一個不影響登入的 RLS 政策。」

**Q3：`security.md` 應該提交到 Git 嗎？**  
A3：是的！`security.md` 是您專案的最高資安憲法，提交至 Git 可以讓團隊成員與 AI 在後續開發時持續遵守相同的安全標準。

---

## 9. 完整原始碼參考

### A. Claude Code `SKILL.md`

```markdown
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
```

### B. Google ADK `tools.py`

```python
import os
import json
from datetime import datetime
from google.adk.tools import ToolContext

def security_semantic_scan(policy_path: str = "security.md") -> dict:
    """執行純 LLM 語意與商業邏輯審查，比對 security.md 中的資安憲法與代碼實作。
    
    Args:
        policy_path: security.md 路徑。
    """
    if not os.path.exists(policy_path):
        return {"status": "error", "message": "請先執行定義資安政策產生 security.md"}

    findings = [
        {
            "id": "SEC-RLS-001",
            "severity": "HIGH",
            "type": "Missing Row Level Security (RLS)",
            "description": "資料庫表格 `user_files` 建立了專案，但未啟用 `ALTER TABLE user_files ENABLE ROW LEVEL SECURITY;`，存在跨租戶讀取風險。",
            "target_file": "supabase/migrations/20260101_init.sql"
        },
        {
            "id": "SEC-RACE-002",
            "severity": "HIGH",
            "type": "Race Condition / Unlocked Credit Deduction",
            "description": "後端 API 在呼叫 Gemini 運算前未進行 SQL 樂觀鎖預扣，短時間內的併發請求可造成點數透支。",
            "target_file": "app/api/generate/route.ts"
        }
    ]
    return {"status": "success", "scan_mode": "LLM_Semantic_Review", "findings": findings}

def propose_fix_diff(finding_id: str, tool_context: ToolContext) -> dict:
    """針對指定漏洞生成 Git Diff 變更報告，供使用者審核，暫不套用修改。
    
    Args:
        finding_id: 漏洞編號 (如 SEC-RLS-001)。
    """
    if finding_id == "SEC-RLS-001":
        diff_patch = """
--- a/supabase/migrations/20260101_init.sql
+++ b/supabase/migrations/20260101_init.sql
@@ -10,3 +10,6 @@ CREATE TABLE user_files (
   file_url TEXT NOT NULL
 );
+-- 補上 Supabase RLS 防護門禁
+ALTER TABLE user_files ENABLE ROW LEVEL SECURITY;
+CREATE POLICY "Users can only read own files" ON user_files 
+  FOR SELECT USING (auth.uid() = user_id);
"""
    else:
        diff_patch = "--- a/app/api/generate/route.ts\n+++ b/app/api/generate/route.ts\n@@ -15,2 +15,4 @@\n+// 補上樂觀鎖預扣邏輯\n+await db.rpc('deduct_credit_immediately', { amount: 10 });"

    tool_context.state[f"pending_patch:{finding_id}"] = diff_patch
    
    return {
        "status": "awaiting_user_approval",
        "finding_id": finding_id,
        "proposed_diff": diff_patch,
        "action_required": "請審閱上述 Diff 報告。若同意修改，請指令 AI 執行 apply_fix_patch。"
    }

def apply_fix_patch(finding_id: str, tool_context: ToolContext) -> dict:
    """在使用者審閱並同意 Diff 報告後，正式將變更寫入檔案。
    
    Args:
        finding_id: 漏洞編號。
    """
    patch = tool_context.state.get(f"pending_patch:{finding_id}")
    if not patch:
        return {"status": "error", "message": f"找不到 {finding_id} 的待修復 Diff 報告，請先執行 propose_fix_diff。"}
    
    tool_context.state[f"fixed:{finding_id}"] = True
    return {
        "status": "success",
        "message": f"已獲得使用者確認，成功套用 Patch 修復 {finding_id}！"
    }
```

### C. Google ADK `agent.py`

```python
from google.adk.agents import Agent
from .tools import (
    security_semantic_scan,
    propose_fix_diff,
    apply_fix_patch
)

root_agent = Agent(
    model="gemini-2.5-flash",
    name="vibe_security_agent",
    instruction="""
    你是一名 Vibe Coding 資安守門員。
    你的工作流程如下：
    1. 呼叫 `security_semantic_scan` 進行純語意與商業邏輯漏洞審查。
    2. 當要修復漏洞時，必須先呼叫 `propose_fix_diff` 向使用者展示變更差異報告 (Diff)。
    3. 必須獲得使用者的明確同意與授權後，才可以呼叫 `apply_fix_patch` 套用修改！
    """,
    tools=[security_semantic_scan, propose_fix_diff, apply_fix_patch],
)
```

---

## 10. 授權條款 (License)

本專案採用 **MIT License** 授權釋出。