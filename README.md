# 🗂️ AI Ticket Auto-Triage System

這是一個模擬企業 IT Service Desk 的 **工單自動分類系統**。  
系統會閱讀工單的主旨（subject）與描述（description），並利用大型語言模型（LLM）自動判斷：

- 工單類別（category）
- 優先級（priority）
- 建議指派團隊（assigned_team）
- 關鍵字標籤（tags）

本專案示範如何把 AI 技術應用於企業日常 IT 支援流程，減少人工閱讀工單的時間，提高準確度與效率。

---

## 🌟 功能特色

- ✅ 上傳 CSV 工單資料（subject + description）
- ✅ 使用 LLM 自動產生分類結果：
  - `category`：Network / Email / Hardware / Software / Access / Others
  - `priority`：High / Medium / Low
  - `assigned_team`：Network Team / Service Desk / System Admin / Desktop Support 等
  - `tags`：2–4 個關鍵字
- ✅ 支援結果匯出 CSV
- ✅ 內建統計儀表板：
  - category 分佈
  - priority 分佈
- ✅ 內建篩選器，可依優先級快速查看 High / Medium / Low 工單

---

## 🧱 技術架構

- 語言：Python 3.11
- 介面：Streamlit
- AI 模型：OpenAI Chat Completions API
- 設定與機密管理：
  - `.env` 存放 `OPENAI_API_KEY`
  - `config.py` 載入環境變數

---

## 📂 專案結構

```
ticket_triage/
├─ app.py                # Streamlit 主介面
├─ config.py             # 載入 .env
├─ requirements.txt      # 套件清單
├─ .env                  # API Key（不應加入版控）
├─ services/
│  ├─ __init__.py
│  ├─ openai_client.py   # OpenAI API 封裝
│  └─ triage.py          # 單筆/批次工單分類邏輯
└─ sample_data/
   └─ sample_tickets.csv # 測試用工單樣本
```

---

## 🚀 安裝與執行方式

### 1️⃣ 建立虛擬環境

```
python -m venv venv
venv\Scripts\activate     # Windows
# 或 macOS/Linux：
source venv/bin/activate
```

### 2️⃣ 安裝套件

```
pip install -r requirements.txt
```

### 3️⃣ 建立 `.env`，設定 API Key

```
OPENAI_API_KEY=your_openai_api_key_here
```

⚠️ `.env` 不應加入 GitHub。

### 4️⃣ 啟動系統

```
streamlit run app.py
```

---

## 🧠 AI 分類邏輯說明

分類邏輯位於 `services/triage.py`：

### ✔ triage_single_ticket(subject, description)

- 呼叫 LLM
- 要求回傳 JSON 格式：
  - category / priority / assigned_team / tags

### ✔ triage_dataframe(df)

- 逐筆呼叫 triage_single_ticket
- 合併回 DataFrame

可延伸為：

- 替換模型
- 增加欄位（例如 SLA、預估處理時間）
- 與工單系統串接（ServiceNow, JIRA）

---

## 📊 分析與篩選功能

AI 分類完成後，畫面會顯示：

- category 統計表
- priority 統計表
- 優先級篩選器（All / High / Medium / Low）

用途：

- Service Desk 優先處理 High 級工單
- 管理者查看工單分佈與趨勢

---

## 📌 未來 Roadmap

- 多語言工單支援（英文/中文）
- subject/description 欄位自訂
- 串接正式工單平台（ServiceNow / JIRA / Freshservice）
- 建立向量資料庫，提供推薦解決方案
- 加入可視化儀表板（Bar/Pie/Trend）

---

## 👤 作者簡介

- 20+ 年企業 IT Support / Information Systems 經驗
- 熟悉工單分類、企業 IT 流程與使用者支援
- 實作多個 AI 專案（Helpdesk Chatbot、Ticket Auto-Triage）
- 專注將 LLM 技術落地於企業 IT 與自動化場景

## 🖼️ 介面截圖

![AI IT Helpdesk Chatbot Screenshot](./screenshot.png)

---
