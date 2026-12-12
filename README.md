# 🛡️ Vibe Coding 資安防護 Skill 模組 (Vibe Coding Security Skill Suite)

專為 **非技術人員** 與 **AI 輔助開發者 (Vibe Coders)** 打造的跨平台資安防護工具包。預設聚焦於 **PostgreSQL / Supabase + Node.js** 技術棧，協助在開發與部署前完成威脅建模、語意數據流審查（Taint Analysis）、`git diff` 變更人工審核與修補驗證。

---

## 📁 專案結構

```text
.
├── README.md                          ← 專案說明與安裝教學
├── LICENSE                            ← MIT 授權條款
├── claude-code-skill.md               ← Claude Code CLI 專用 Skill 定義檔
├── chat-skill.md                      ← 對話型 AI（Gem / Projects / 網頁對話）精煉版主檔
├── references/                        ← 對話型 AI 隨需加載參考資源
│   ├── security-policy-template.md    ← security.md 五大資安問題範本
│   └── remediation-patterns.md        ← RLS 與 Race Condition 標準修補範式
└── google-adk/                        ← Google ADK Python 代理人模組
    ├── requirements.txt
    ├── agent.py
    └── tools.py
```

---

## 🔒 最高安全憲法 (Security Invariants)

1. **Row Level Security (RLS) 資料庫層級隔離**：所有儲存使用者資料的資料表（如 `users`、`orders`、`user_files`）必須啟用底層 RLS 門禁政策並綁定 `auth.uid()`，不可僅依賴前端過濾或未驗證的 `user_id`。
2. **制度性預扣 / 樂觀鎖 (Optimistic Locking)**：扣點數或呼叫付費外部 API 前，必須先在後端資料庫交易或原子預扣中完成扣款，嚴防毫秒級併發請求（Race Condition）透支額度。
3. **信任邊界防護**：前端輸入（Body / Query / Headers）一律視為不可信，身份鑑權、角色判定與計費邏輯必須完全封閉於後端執行。

---

## 🚀 各平台快速部署指南

### 1. Claude Code CLI 環境
為避免 GitHub 網頁版阻擋隱藏資料夾，本儲存庫將定義檔攤平為 `claude-code-skill.md`。請在您的專案根目錄建立對應資料夾並放入檔案：

```bash
mkdir -p .claude/skills/vibe-security
cp claude-code-skill.md .claude/skills/vibe-security/SKILL.md
```

**常用指令**：
- `/vibe-security define`：建立專案資安憲法 `security.md`
- `/vibe-security scan`：執行全案語意與邏輯漏洞掃描
- `/vibe-security fix SEC-RLS-001`：產出修復 `git diff` 並等待人工確認
- `/vibe-security verify SEC-RLS-001`：重新模擬攻擊路徑驗證修復結果

---

### 2. 對話型 AI 環境（網頁版 Gemini / Gem / Claude Projects / ChatGPT）
1. 將 `chat-skill.md` 的內容貼入對話框或自訂系統指令（System Instructions）。
2. 建立 `security.md` 時一併提供 `references/security-policy-template.md`；需要標準 SQL／併發修補範式時可參考 `references/remediation-patterns.md`。
3. 貼上待審查的 SQL Schema、API 路由或程式碼，指定 `mode=scan`、`mode=define`、`mode=fix` 或 `mode=verify` 進行互動審查；若缺少必要檔案，AI 會明確列出待補齊項目而不自行腦補。

---

### 3. Google ADK (Agent Development Kit) 環境
將 `google-adk/` 資料夾複製到您的 Python 專案中，安裝依賴並設定 `GEMINI_API_KEY` 環境變數：

```bash
pip install -r google-adk/requirements.txt
export GEMINI_API_KEY="your_gemini_api_key_here"
```

```python
from google_adk.agent import root_agent

result = root_agent.run("請稽核目前的專案並修正資安漏洞")
print(result)
```

---

## 🛠️ 互動工作流與安全護欄

* **`define`**：盤點 Assets、Permissions、Trust Boundary、Invariants 與 Attack Surface，產出 `security.md`。
* **`scan`**：比對 `security.md` 與程式碼／SQL，輸出含編號、風險等級與攻擊情境的漏洞清單。
* **`fix`**：針對指定 `finding_id` 產出最小變更的 `git diff` 並暫停，需明確回覆「確認修改」後才輸出完整修改後檔案。
* **`verify`**：針對修補後內容重新模擬原攻擊向量並檢查迴歸風險，給出 `PASS` 或 `FAIL` 判定。

---

## 📄 授權條款 (License)

本專案採用 **MIT License** 授權釋出，詳見 [LICENSE](LICENSE)。
