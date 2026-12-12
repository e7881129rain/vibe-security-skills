# 🛡️ Vibe Coding 資安防護 Skill 模組 (Vibe Coding Security Skill Suite)

專為 **非技術人員** 與 **AI 輔助開發者 (Vibe Coders)** 打造的跨平台資安防護外掛與代理人工具包。預設聚焦於 **PostgreSQL / Supabase + Node.js** 技術棧，讓開發者在不需要撰寫複雜底層安全邏輯的情況下，透過 AI 代理人自動完成威脅建模、語意漏洞掃描、Diff 變更審核與修補驗證。

---

## 📖 目錄

1. [核心資安理念與防護機制](#1-核心資安理念與防護機制)
2. [最高安全憲法 (Security Invariants)](#2-最高安全憲法-security-invariants)
3. [目錄結構](#3-目錄結構)
4. [環境準備與安裝步驟](#4-環境準備與安裝步驟)
5. [Claude Code 操作說明](#5-claude-code-操作說明)
6. [Google ADK 操作說明](#6-google-adk-操作說明)
7. [對話型 AI 操作說明 (Chat Skill)](#7-對話型-ai-操作說明-chat-skill)
8. [實務防護情境範例](#8-實務防護情境範例)
9. [常見問題與故障排除 (FAQ)](#9-常見問題與故障排除-faq)
10. [授權條款 (License)](#10-授權條款-license)

---

## 1. 核心資安理念與防護機制

在 Vibe Coding（用自然語言讓 AI 撰寫全棧程式碼）的模式下，「功能正常」不等於「安全無虞」。傳統工程師依靠手寫驗證，而非技術開發者則需透過 AI 代理人來守護 **CIA 三要素**（保密性、完整性、可用性）。

本模組具備以下核心防護機制：

* **跨平台三生態系支援**：原生支援 **Claude Code (`SKILL.md`)**、**Google ADK (Agent Development Kit)** 與 **對話型 AI (`chat-skill/`)**。
* **LLM 語意數據流審查 (Taint Analysis)**：超越傳統靜態語法檢查，全案追蹤資料從前端跨越信任邊界至後端 API 與 PostgreSQL 的路徑，精準揪出商業邏輯破口、RLS 門禁缺失與 Race Condition 時間差漏洞。
* **資安威脅建模 (`security.md`)**：自動生成並維持專案資安憲法，涵蓋 **資安 5 大核心問題**（建議納入 Git 版本控管，讓團隊與 AI 持續遵循統一標準）：
  1. **貴重資產 (Assets)**：資料庫憑證、API 金鑰、用戶隱私、帳戶點數與餘額。
  2. **角色與權限 (Permissions)**：訪客、一般用戶、付費用戶與管理員的權限邊界。
  3. **信任邊界 (Trust Boundary)**：不可信的前端（瀏覽器/手機）與可信後端伺服器的交界。
  4. **最高安全憲法 (Security Invariants)**：絕對不能被打破的商業邏輯（例如：未授權絕不可讀取他人檔案、未預扣點數絕不呼叫外部 AI API）。
  5. **外部攻擊面 (Attack Surface)**：暴露在外的 API 端點、註冊/登入頁面與檔案上傳介面。
* **修改前 Diff 安全預覽**：套用任何修復補丁前，強制產出 Git Diff 變更報告並暫停等待人工確認，徹底杜絕 AI 誤刪既有功能。
* **即時揭露與解耦 (Progressive Disclosure)**：將範本與修補模式解耦至 `references/` 目錄，主檔維持高語意密度與明確行為約束。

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
├── LICENSE                        ← MIT 授權條款
├── claude-code/                   ← Claude Code 開發環境配置
│   └── .claude/
│       └── skills/
│           └── vibe-security/
│               └── SKILL.md       ← Claude Code Skill 定義檔
├── google-adk/                    ← Google ADK 代理人開發生態系
│   ├── .env.example               ← Gemini API 金鑰設定範本
│   ├── requirements.txt           ← Python 依賴套件
│   └── security_agent/
│       ├── __init__.py
│       ├── agent.py               ← ADK LlmAgent 定義
│       └── tools.py               ← 強型別 FunctionTools (掃描/Diff/修復)
└── chat-skill/                    ← 對話型 AI 專用精煉版 (Progressive Disclosure)
    ├── SKILL.md                   ← 高語意密度主技能檔
    └── references/
        ├── security-policy-template.md
        └── remediation-patterns.md
```

---

## 4. 環境準備與安裝步驟

### 環境 A：Claude Code CLI

1. **專案專屬（推薦）**：將 `claude-code/.claude/skills/vibe-security/` 資料夾複製到您的程式碼專案根目錄下。
2. **全域通用**：複製到個人家目錄 `~/.claude/skills/vibe-security/SKILL.md`，即可在所有專案中共用。

### 環境 B：Google ADK (Agent Development Kit)

1. **安裝 Python 依賴套件**：
   ```bash
   pip install -r google-adk/requirements.txt
   ```
2. **設定 API Key**：複製 `google-adk/.env.example` 為 `.env`，並填入您的 `GEMINI_API_KEY`。
3. **複製 Agent 模組**：將 `google-adk/security_agent/` 資料夾複製到您的 ADK 專案中。

### 環境 C：對話型 AI（網頁版 LLM / Gem / Projects）

1. 將 `chat-skill/SKILL.md` 貼入對話或系統指令中。
2. 需要建立 `security.md` 或比對修補範本時，一併提供 `chat-skill/references/` 對應檔案的內容。

---

## 5. Claude Code 操作說明

```bash
# 1. 初始化專案資安政策（自動分析架構並產生 security.md）
/vibe-security define

# 2. 執行全案跨檔案語意與邏輯漏洞掃描（標註 HIGH / MEDIUM / LOW）
/vibe-security scan

# 3. 產出修復 Git Diff 報告並暫停等待人工確認（回覆確認修改或 Cancel）
/vibe-security fix SEC-RLS-001

# 4. 重新模擬攻擊路徑，驗證漏洞已徹底封死且無迴歸錯誤
/vibe-security verify SEC-RLS-001
```

---

## 6. Google ADK 操作說明

```python
from security_agent.agent import root_agent

# 執行語意漏洞掃描與修復工作流
response = root_agent.run("請稽核目前的專案並修正資安漏洞")
print(response)
```

---

## 7. 對話型 AI 操作說明 (Chat Skill)

1. **`define`（威脅建模）**：提供專案背景與架構，依 `references/security-policy-template.md` 產出 `security.md`。
2. **`scan`（語意數據流掃描）**：貼上 API 路由或 SQL Schema，追蹤不可信輸入路徑並輸出漏洞清單；缺少必要檔案時會明確列出待補齊項目，不自行腦補。
3. **`fix`（最小化修補與人工斷點）**：針對指定 `finding_id` 輸出標準 `git diff` 並暫停，待明確回覆「確認修改」後才輸出完整修改後檔案。
4. **`verify`（攻擊路徑複驗）**：針對修補後內容重新模擬攻擊向量與迴歸風險，給出 `PASS` 或 `FAIL` 判定。

---

## 8. 實務防護情境範例

### 情境 1：防止 PostgreSQL / Supabase 跨帳號資料外洩 (RLS)
```sql
ALTER TABLE user_files ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Users can only read own files" ON user_files 
  FOR SELECT USING (auth.uid() = user_id);
```

### 情境 2：防止毫秒級併發攻擊 (Race Condition / 白嫖算力)
後端必須先透過資料庫層級原子預扣／樂觀鎖確認扣除點數成功後，才發送外部 AI API 請求。

---

## 9. 常見問題與故障排除 (FAQ)

* **Q1：為什麼 AI 提示我變更，但檔案內容沒有改變？**  
  A1：因為設定了人工安全防線（`disable-model-invocation: true` 或 `Human-in-the-loop` 斷點），必須經您確認後才會寫入或輸出完整修補檔。
* **Q2：如果 AI 產出的 Diff 修改打破了原本的功能該怎麼辦？**  
  A2：直接拒絕並告訴 AI：「這份修復提案會影響到原有的 Auth 流程，請重新設計一個不影響登入的 RLS 政策。」
* **Q3：`security.md` 應該提交到 Git 嗎？**  
  A3：是的！提交至 Git 可讓團隊成員與 AI 在後續開發時持續遵守相同的安全標準。

---

## 10. 授權條款 (License)

本專案採用 **MIT License** 授權釋出（詳見 `LICENSE`）。
