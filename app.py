import streamlit as st
import pandas as pd
from services.triage import triage_dataframe

if "triaged_df" not in st.session_state:
    st.session_state.triaged_df = None

st.set_page_config(page_title="AI Ticket Auto-Triage", page_icon="🗂️")

st.title("🗂️ AI Ticket Auto-Triage System")
st.caption("上傳 IT 工單 CSV，由 AI 自動判斷類別、優先級與建議指派團隊。")

st.markdown(
    """
本系統示範如何利用 LLM 來協助 IT Service Desk：
- 解析工單主旨與描述
- 自動分類（Network / Email / Hardware / Software / Access / Others）
- 判斷優先級（High / Medium / Low）
- 建議應由哪個團隊處理
"""
)

uploaded_file = st.file_uploader("請上傳工單 CSV 檔案（需包含 subject, description 欄位）", type=["csv"])

df = None
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("✅ 已成功讀取檔案！")
    st.write("### 原始工單資料預覽")
    st.dataframe(df)

    st.info("檢查欄位是否包含：subject, description。如欄位名稱不同，可在未來版本加入欄位對應設定。")

if df is not None:
    if st.button("🚀 執行 AI 自動分類"):
        with st.spinner("AI 正在分析工單，請稍候..."):
            triaged_df = triage_dataframe(df, subject_col="subject", desc_col="description")

        st.session_state.triaged_df = triaged_df  # ✅ 儲存到 session_state

        st.success("🎉 AI 自動分類完成！")
        st.write("### 分類後的工單結果")
        st.dataframe(triaged_df)

        # 提供下載功能
        csv = triaged_df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="📥 下載分類結果 CSV",
            data=csv,
            file_name="ticket_triage_result.csv",
            mime="text/csv",
        )

else:
    st.info("請先上傳一個 CSV 檔案，範例可使用 sample_data/sample_tickets.csv。")

# === 統計與篩選區 ===
triaged_df = st.session_state.triaged_df

if triaged_df is not None:
    st.markdown("---")
    st.subheader("📊 工單分類統計")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**各類別工單數量（category）**")
        cat_counts = triaged_df["category"].value_counts()
        st.dataframe(cat_counts.rename_axis("category").reset_index(name="count"))

    with col2:
        st.markdown("**優先級分佈（priority）**")
        prio_counts = triaged_df["priority"].value_counts()
        st.dataframe(prio_counts.rename_axis("priority").reset_index(name="count"))

    st.markdown("### 🔍 篩選查看特定優先級工單")

    selected_priority = st.selectbox(
        "選擇要查看的優先級：",
        options=["All"] + sorted(triaged_df["priority"].dropna().unique().tolist()),
    )

    if selected_priority != "All":
        filtered = triaged_df[triaged_df["priority"] == selected_priority]
    else:
        filtered = triaged_df

    st.write(f"目前顯示工單數量：{len(filtered)}")
    st.dataframe(filtered)

