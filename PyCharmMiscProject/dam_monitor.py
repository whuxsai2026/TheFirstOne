streamimport streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import time

# --- 1. 页面配置 ---
# 设置页面标题和图标（浏览器标签页上的小图标）
st.set_page_config(
    page_title="三峡水电站监控",
    page_icon="🌊",
    layout="wide" # 宽屏模式
)

# --- 2. 侧边栏 (用于交互控件) ---
st.sidebar.title("⚙️ 控制面板")
st.sidebar.markdown("调整参数查看模拟数据")

# 创建侧边栏滑块
water_level = st.sidebar.slider("当前水位 (米)", 145, 175, 160)
turbine_speed = st.sidebar.slider("机组转速 (RPM)", 50, 100, 75)
time_range = st.sidebar.selectbox("时间范围", ["过去24小时", "过去7天", "过去30天"])

# 侧边栏分隔线
st.sidebar.markdown("---")
st.sidebar.info("这是一个 Streamlit 演示应用。")

# --- 3. 主页面内容 ---

# 标题和简介
st.title("🏭 水电站实时经济运行监控")
st.markdown("### 实时监测水位、流量与发电效率")

# 使用列布局展示关键指标 (KPI)
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label="⚡ 实时出力", value="12.5 MW", delta="+2.1 MW")
with col2:
    st.metric(label="💧 库区水位", value=f"{water_level} m", delta="0.5 m")
with col3:
    st.metric(label="🔄 机组状态", value="正常", delta=None)
with col4:
    st.metric(label="💰 经济效益", value="¥ 2.4M", delta="+10%")

st.markdown("---") # 分隔线

# --- 4. 模拟数据与图表 ---

# 模拟过去24小时的水位数据
hours = pd.date_range(start="now", periods=24, freq="H")
# 这里用随机数模拟波动，实际应用中这里会是你的数据库查询结果
water_data = np.random.normal(loc=water_level, scale=2, size=24).cumsum() / 10 + 150

df = pd.DataFrame({"时间": hours, "水位 (米)": water_data})

# 使用 Plotly 绘制交互式图表
fig = px.line(df, x='时间', y='水位 (米)', title='库区水位变化趋势')
fig.update_traces(line_color='#1f77b4')
st.plotly_chart(fig, use_container_width=True)

# --- 5. 状态指示灯 ---
st.subheader("🚨 异常检测")
if water_level > 170:
    st.error("警告：水位过高！请开启泄洪闸。")
elif water_level < 150:
    st.warning("提示：水位偏低，建议调整发电策略。")
else:
    st.success("一切正常！水库运行平稳。")

# --- 6. 底部 ---
st.markdown("---")
st.caption("数据更新时间: " + time.strftime("%Y-%m-%d %H:%M:%S"))