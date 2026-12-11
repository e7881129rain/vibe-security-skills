# 🛡️ Vibe Coding 資安防護 Skill 模組 (Vibe Coding Security Skill Suite)

專為 **非技術人員** 與 **AI 輔助開發者 (Vibe Coders)** 打造的跨平台資安防護外掛與代理人工具包，預設聚焦於 **PostgreSQL / Supabase + Node.js** 技術棧，協助及早揪出邏輯漏洞與權限破口。

---

## 🌟 核心特色與防護機制

- **跨平台雙生態系支援**：原生支援 **Claude Code (`SKILL.md`)** 與 **Google ADK (Agent Development Kit)**。
- **LLM 語意數據流審查**：執行全案資料流追蹤（Taint Analysis），超越傳統語法檢查，針對商業邏輯漏洞、權限缺失與併發時間差（Race Condition）進行審查。
- **資安威脅建模 (`security.md`)**：依循 5 大核心維度（Assets、Permissions、Trust Boundaries、Invariants、Attack Surface）建立並維護專案資安憲法。
- **修改前 Diff 預覽**：套用任何修補程式前，強制產出差異報告並等待人工確認，避免 AI 誤刪既有程式碼。
- **最高安全憲法 (Security Invariants)**：
  1. **Row Level Security (RLS)**：所有使用者資料表皆須啟用底層 RLS 門禁隔離。
  2. **制度性預扣 / 樂觀鎖 (Optimistic Locking)**：點數扣除與敏感交易須在後端立即鎖定與預扣，防止併發請求導致的資源濫用。
  3. **信任邊界防護**：前端輸入皆不可信，權限驗證與點數計算須完全封閉於後端伺服器。

---

## 📁 目錄結構

```text
vibe-security-skills/
├── README.md                      ← 專案說明文件
├── claude-code/                   ← Claude Code 開發環境配置
│   └── .claude/
│       └── skills/
│           └── vibe-security/
│               └── SKILL.md       ← Skill 定義與工作流規範
└── google-adk/                    ← Google ADK 代理人開發生態系
    ├── requirements.txt           ← Python 依賴套件
    └── security_agent/
        ├── __init__.py
        ├── agent.py               ← ADK LlmAgent 定義
        └── tools.py               ← 強型別 FunctionTools (掃描/Diff/修復)