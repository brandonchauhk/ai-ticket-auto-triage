# services/triage.py
import pandas as pd
from typing import Dict
from .openai_client import call_llm

SYSTEM_PROMPT = """
你是一位企業 IT Service Desk Manager，負責閱讀 IT 工單內容，並根據描述自動標註：

1. category：工單類別之一（必須用英文給出以下其中一個值）：
   - "Network"
   - "Email"
   - "Hardware"
   - "Software"
   - "Access"
   - "Others"

2. priority：優先級（必須用以下其中一個值）：
   - "High"
   - "Medium"
   - "Low"

3. assigned_team：建議指派的團隊（英文即可），例如：
   - "Network Team"
   - "Service Desk"
   - "Desktop Support"
   - "System Admin"
   - "Application Support"

4. tags：以英文逗號分隔的 2–4 個簡短關鍵字（例如 "vpn, remote access"）

請僅以「單一 JSON 物件」輸出，格式如下：
{
  "category": "...",
  "priority": "...",
  "assigned_team": "...",
  "tags": "tag1, tag2, tag3"
}
不要加上多餘說明或文字。
"""

def triage_single_ticket(subject: str, description: str) -> Dict[str, str]:
    """
    給一張工單（subject + description），回傳 AI 產生的分類結果 dict。
    """
    user_content = f"""
工單主旨 (subject)：{subject}

工單描述 (description)：{description}
"""

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_content},
    ]

    raw = call_llm(messages)

    # 嘗試把 AI 回傳的 JSON 轉成 dict
    import json
    try:
        data = json.loads(raw)
        # 確保必要欄位存在，缺的就補預設值
        return {
            "category": data.get("category", "Others"),
            "priority": data.get("priority", "Medium"),
            "assigned_team": data.get("assigned_team", "Service Desk"),
            "tags": data.get("tags", ""),
        }
    except Exception:
        # 如果解析失敗，給一組安全的預設值
        return {
            "category": "Others",
            "priority": "Medium",
            "assigned_team": "Service Desk",
            "tags": "",
        }

def triage_dataframe(df: pd.DataFrame,
                     subject_col: str = "subject",
                     desc_col: str = "description") -> pd.DataFrame:
    """
    對整個 DataFrame 做 AI 自動分類，回傳多了分類結果欄位的新 DataFrame。
    """
    results = []
    for _, row in df.iterrows():
        subject = str(row.get(subject_col, ""))
        desc = str(row.get(desc_col, ""))
        result = triage_single_ticket(subject, desc)
        results.append(result)

    result_df = pd.DataFrame(results)
    return pd.concat([df.reset_index(drop=True), result_df], axis=1)
