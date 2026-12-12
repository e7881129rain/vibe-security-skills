# 專案資安憲法 (`security.md`) 範本

1. **貴重資產 (Assets)**：API 金鑰、資料庫憑證、用戶個資、帳戶點數／餘額。
2. **角色與權限 (Permissions)**：訪客、一般登入用戶、付費用戶、管理員之存取邊界。
3. **信任邊界 (Trust Boundary)**：不可信前端與可信後端 API／資料庫之間的鑑權關卡。
4. **最高安全憲法 (Security Invariants)**：該專案絕對不可打破的核心商業規則（如 RLS 隔離、原子預扣）。
5. **外部攻擊面 (Attack Surface)**：公開 API 端點、Webhook、登入註冊與檔案上傳介面。
