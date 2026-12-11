# 🛡️ Vibe Coding 資安防護 Skill 模組 (Vibe Coding Security Skill Suite)

專為 **非技術人員** 與 **AI 輔助開發者 (Vibe Coders)** 打造的跨平台資安防護外掛與代理人工具包。

---

## 🌟 核心特色

- **跨平台支援**：原生支援 **Claude Code (`SKILL.md`)** 與 **Google ADK (Agent Development Kit)** 生態系。
- **LLM 語意數據流審查**：超越傳統靜態語法檢查，專注於邏輯破口、**Supabase/PostgreSQL RLS 門禁缺失** 與 **Race Condition 時間差漏洞**。
- **Diff 變更安全預覽**：修復程式碼前強制要求產出 Git Diff 差異報告，由開發者確認後方可套用，徹底杜絕 AI 誤抹除代碼風險。
- **資安威脅建模 (5 大核心問題)**：自動生成並維持專案資安憲法 `security.md`（包含 Assets、Permissions、Trust Boundaries、Invariants、Attack Surface）。

---

## 📁 目錄結構

```text
vibe-security-skills/
├── README.md                      ← 專案說明文件
├── 使用手冊.md                    ← 詳細操作與部署指南 (user-manual.md)
├── claude-code/                   ← Claude Code 開發環境配置
│   └── .claude/
│       └── skills/
│           └── vibe-security/
│               └── SKILL.md       ← AAIF 標準 Skill 定義檔
└── google-adk/                    ← Google ADK 代理人開發生態系
    ├── requirements.txt           ← Python 依賴套件
    └── security_agent/
        ├── __init__.py
        ├── agent.py               ← ADK LlmAgent 定義
        └── tools.py               ← 強型別 FunctionTools (掃描/Diff/修復)
```

---

## 🚀 快速開始 (Quick Start)

### 1. 在 Claude Code 中使用

將 `.claude/skills/vibe-security/` 資料夾放置於您的專案根目錄下：

```bash
# 1. 初始化專案資安政策 (產生 security.md)
/vibe-security define

# 2. 執行全案語意與邏輯漏洞掃描
/vibe-security scan

# 3. 產出修復 Diff 報告並等待人工審核
/vibe-security fix SEC-RLS-001

# 4. 重新驗證漏洞修復狀態
/vibe-security verify SEC-RLS-001
```

### 2. 在 Google ADK 中使用

安裝依賴套件並啟動 Security Agent：

```bash
pip install -r google-adk/requirements.txt
```

```python
from google_adk.security_agent.agent import root_agent

# 執行語意漏洞掃描與修復工作流
result = root_agent.run("請稽核目前的專案並修正資安漏洞")
```

---

## 🔒 最高安全憲法 (Security Invariants)

本防護模組預設遵循專為 **PostgreSQL / Supabase + Node.js** 打造的資安三大定律：

1. **Row Level Security (RLS)**：所有使用者數據表必須開啟底層 RLS 門禁政策。
2. **制度性預扣 / 樂觀鎖 (Optimistic Locking)**：扣點與敏感交易必須在後端立即鎖定與預扣，嚴防併發白嫖算力。
3. **信任邊界防護**：前端輸入皆不可信，權限與點數計算必須完全封閉在後端伺服器。

---

## 📄 授權條款 (License)

本專案採用 MIT License 授權釋出。
