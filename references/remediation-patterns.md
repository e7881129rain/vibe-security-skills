# 高風險漏洞標準修補模式

## Pattern 1: Missing Row Level Security (`SEC-RLS-*`)
- **風險**：未啟用 RLS 導致竄改請求參數即可跨租戶讀取資料。
- **修補範式**：
  ```sql
  ALTER TABLE <table_name> ENABLE ROW LEVEL SECURITY;
  CREATE POLICY "Users access own rows" ON <table_name>
    FOR ALL USING (auth.uid() = user_id);
  ```

## Pattern 2: Race Condition 併發扣點 (`SEC-RACE-*`)
- **風險**：先呼叫外部 AI/付費 API 再扣點，遭毫秒級併發請求透支額度。
- **修補範式**：改用資料庫層級原子預扣（`UPDATE balances SET credits = credits - $cost WHERE user_id = $uid AND credits >= $cost RETURNING credits`），確認影響列數為 `1` 後才發起外部 API 請求。
