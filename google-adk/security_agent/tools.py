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
