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
