# app.py
import streamlit as st
import pandas as pd
import altair as alt
from datetime import date, datetime, timedelta

# 引入我们自己写的模块
import config
import data_manager

# --- 页面基础设置 ---
st.set_page_config(page_title="Life OS v2", page_icon="🧬", layout="wide")

# --- 侧边栏 (User Profile) ---
with st.sidebar:
    st.markdown("## 🧬 User Core")
    st.info(f"**{config.THEME_2025}**\n\n**{config.THEME_2026}**")
    
    # 读取数据计算等级
    df = data_manager.load_data()
    total_shares = df["Shares"].sum() if not df.empty else 0
    
    st.markdown("### 🏆 资产等级")
    col_v, col_g, col_t = st.columns(3)
    col_v.metric("Venti", int(total_shares // 10000))
    col_g.metric("Grande", int((total_shares % 10000) // 100))
    col_t.metric("Tall", int(total_shares % 100))
    
    st.divider()
    st.caption(f"总持有: {total_shares:.1f} 股")
    st.download_button("备份数据 (CSV)", df.to_csv().encode('utf-8'), "backup.csv")

# --- 顶部布局 (解决右上角空缺问题) ---
st.title("Life System Dashboard")

# 使用 2:1 的比例，右边放状态栏
top_left, top_right = st.columns([2, 1])

with top_left:
    st.success(f"💬 **Current State**: {config.MOTTO}")
    
    # 倒计时模块
    t1, t2, t3 = st.columns(3)
    today = date.today()
    deadline = date(2026, 12, 12) # 示例日期
    
    t1.metric("SCI 倒计时", f"{(deadline - today).days} 天")
    
    # 本周进度计算
    if not df.empty:
        df['DateObj'] = pd.to_datetime(df['Date'])
        curr_week = datetime.now().isocalendar()[1]
        weekly_shares = df[df['DateObj'].dt.isocalendar().week == curr_week]['Shares'].sum()
    else:
        weekly_shares = 0
    
    t2.metric("本周进度", f"{weekly_shares:.1f} / 720 股", delta=weekly_shares-720)
    t3.metric("当前体重", "68.0 kg", "Goal: 有肉")

with top_right:
    # 这里是右上角的“补强”
    with st.container(border=True):
        st.markdown("### 🧠 核心汇率")
        st.markdown(f"""
        - **1 股** = {config.MINUTES_PER_SHARE} min = 5 CNY
        - **1 小时** = {config.SHARES_PER_HOUR} 股
        - **Vector**: 方向与生长
        - **Feeling**: 体验与连接
        """)

st.divider()

# --- 核心交互区 (联动下拉菜单) ---
st.subheader("⏱️ 价值转换 (Clock In)")

with st.container(border=True):
    col_input, col_guide = st.columns([2, 1])
    
    with col_input:
        with st.form("clock_in_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            
            # 1. 第一级：维度 (Vector/Feeling/Spirit)
            with c1:
                dimension = st.selectbox("1. 维度 (Dimension)", list(config.LIFE_SYSTEM.keys()))
            
            # 2. 第二级：领域 (根据第一级动态变化)
            # 注意：Streamlit form里无法实时刷新二级菜单，
            # 这是一个权衡。为了流畅，我们这里使用“先提交后修正”或者改为不在Form里。
            # 为了交互体验最好，我们将 selectbox 移出 form，或者接受全量展示。
            # 💡 优化方案：这里展示当前维度下的所有子类
            available_domains = config.LIFE_SYSTEM[dimension]
            
            with c2:
                domain = st.selectbox("2. 领域 (Domain)", list(available_domains.keys()))
            
            with c3:
                # 3. 第三级：具体项目
                items = available_domains[domain]
                item = st.selectbox("3. 项目 (Item)", items)
            
            # 输入时间和备注
            c_time, c_note = st.columns([1, 2])
            minutes = c_time.number_input("投入时间 (Min)", value=60, step=5)
            note = c_note.text_input("备注 (Log)", placeholder="例如：背了100个单词 / 跑了5公里")
            
            # 提交按钮
            if st.form_submit_button("💰 确认入账 (Execute)", type="primary"):
                earned = data_manager.save_entry(dimension, domain, item, minutes, note)
                st.toast(f"✅ 成功! {dimension}-{item} 入账 {earned} 股")
                st.rerun()

    with col_guide:
        # 显示简单的今日统计
        st.markdown("#### 📅 今日概览")
        if not df.empty:
            today_str = datetime.now().strftime("%Y-%m-%d")
            today_df = df[df['Date'].str.contains(today_str)]
            if not today_df.empty:
                total_today = today_df['Shares'].sum()
                st.metric("今日收益", f"{total_today:.1f} 股", f"约 {total_today * 5} 元")
                # 简易列表
                st.dataframe(today_df[['Item', 'Minutes', 'Shares']], hide_index=True, height=150)
            else:
                st.info("今日尚未开市")

# --- 数据可视化区 ---
st.divider()
tab1, tab2, tab3 = st.tabs(["📊 矢量 (Vector)", "❤️ 感受 (Feeling)", "✨ 精神 (Spirit)"])

def show_chart(dim_name):
    if df.empty:
        st.write("暂无数据")
        return
    # 筛选对应维度的数据
    sub_df = df[df['Dimension'].str.contains(dim_name, regex=False)]
    if sub_df.empty:
        st.write("该维度暂无数据")
        return
        
    # 按项目分组统计
    chart_data = sub_df.groupby('Item')['Minutes'].sum().reset_index()
    chart_data['Hours'] = chart_data['Minutes'] / 60
    
    # 柱状图
    c = alt.Chart(chart_data).mark_bar().encode(
        x=alt.X('Item', sort='-y'),
        y='Hours',
        color=alt.Color('Item', legend=None),
        tooltip=['Item', 'Hours']
    ).properties(height=300)
    
    st.altair_chart(c, use_container_width=True)

with tab1:
    st.caption("生长方向：语言、身体、科研、工作、经济")
    show_chart("Vector")
with tab2:
    st.caption("生命体验：厨艺、书影音、感情")
    show_chart("Feeling")
with tab3:
    st.caption("精神定格：摄影、书法、围棋")
    show_chart("Spirit")