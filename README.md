🗂️ AI Ticket Auto-Triage System

這是一個模擬企業 IT Service Desk 的 工單自動分類系統。
系統會閱讀工單的「主旨 subject」與「描述 description」，並利用大型語言模型（LLM）自動判斷：

工單類別（category）

優先級（priority）

建議指派團隊（assigned_team）

關鍵字標籤（tags）

此專案展示如何把 AI 應用在日常 IT 運維工作中，減少人工閱讀與分類工單的時間。

🌟 功能簡介

✅ 上傳 CSV 工單資料（subject + description）

✅ 使用 LLM 自動產生：

category：Network / Email / Hardware / Software / Access / Others

priority：High / Medium / Low

assigned_team：如 Network Team / Service Desk / System Admin 等

tags：2–4 個關鍵字（以逗號分隔）

✅ 支援結果匯出為新的 CSV

✅ 內建統計視圖：

各 category 的工單數量

各 priority 分佈

✅ 內建篩選器，可快速查看 High / Medium / Low 工單

🧱 技術架構

語言：Python 3.11

UI：Streamlit

LLM：OpenAI Chat Completions API

設定與機密：

.env 用於存放 OPENAI_API_KEY

config.py 載入環境變數

📂 專案結構
ticket_triage/
├─ app.py # Streamlit 主介面（上傳 CSV、AI 分類、統計、篩選）
├─ config.py # 載入 .env 中的 API Key
├─ requirements.txt # 專案相依套件
├─ .env # 環境變數（不應納入版控）
├─ services/
│ ├─ **init**.py
│ ├─ openai_client.py # 封裝 OpenAI API 呼叫
│ └─ triage.py # 單筆 & 批次工單分類邏輯
└─ sample_data/
└─ sample_tickets.csv # 測試用工單樣本

🚀 安裝與執行方式
1️⃣ 建立虛擬環境
python -m venv venv
venv\Scripts\activate # Windows

# 或（macOS / Linux）

source venv/bin/activate

2️⃣ 安裝相依套件
pip install -r requirements.txt

3️⃣ 建立 .env 並設定 OpenAI API Key

在 ticket_triage 根目錄建立 .env：

OPENAI_API_KEY=your_openai_api_key_here

⚠️ .env 不應加入 Git 或公開儲存庫。

4️⃣ 準備工單資料 CSV

CSV 文件需至少包含兩個欄位：

subject：工單主旨

description：工單描述

範例（可複製為 sample_data/sample_tickets.csv）：

ticket_id,subject,description
1001,VPN Access Issue,User unable to connect to VPN from home network.
1002,Email Not Syncing,Outlook stopped syncing new messages since yesterday.
1003,Printer Jam,Office printer at 3/F keeps showing paper jam error.
1004,Password Reset Request,User forgot password and needs reset.
1005,Software Installation,Need installation for Adobe Acrobat Pro on company laptop.
1006,Account Locked,Account locked after multiple failed login attempts.

5️⃣ 啟動系統
streamlit run app.py

瀏覽器會開啟 http://localhost:8501：

上傳 CSV 檔案

按下「🚀 執行 AI 自動分類」

查看新增的欄位：

category

priority

assigned_team

tags

下載已分類的 CSV（可給主管或轉入工單系統）

🧠 AI 分類邏輯概述

AI 分類邏輯實作於 services/triage.py：

✔ triage_single_ticket(subject, description)

呼叫 LLM

請模型輸出 JSON 格式結果，包括：

category

priority

assigned_team

tags

✔ triage_dataframe(df)

逐筆呼叫 triage_single_ticket

將結果合併回原始 DataFrame

此設計具彈性，方便未來：

替換模型（例如使用 Azure OpenAI）

加入更多欄位

在企業內部自動化流程中串接

📊 分析與篩選功能

完成 AI 自動分類後，系統會展示：

各 category 工單統計

各 priority 工單分佈

下拉選單快速篩選：

All / High / Medium / Low

表格會依選擇動態顯示

這些功能有助於：

Service Desk 快速掌握高優先級工單

管理者了解不同類型問題的比例

提升工單處理效率與透明度

📌 未來可延伸方向（Roadmap）

支援多語言工單（英文／中文自動辨識）

增加欄位對應設定（subject/description 可自訂欄位）

串接真實工單系統（ServiceNow、JIRA、Freshservice）

加入向量資料庫，提供推薦解決方案

更完整儀表板（Pie / Bar / Trend Charts）

👤 作者簡介

具 20+ 年企業 IT Support / Information Systems 經驗

熟悉企業 IT 工單流程與常見問題分類

實作多項 AI 專案（Helpdesk Chatbot、Ticket Auto-Triage 等）

專注於將 LLM 技術落地於企業 IT、運維與自動化場景
