import streamlit as st 
st.title("你好，Streamlit!") 
st.write("这是你的第一个Streamlit应用。")
st.title("主标题")          # 一级标题
st.header("副标题")        # 二级标题
st.markdown("**Markdown格式文本**") # 支持Markdown语法
st.code("print('Hello')", language='python') # 代码块高亮
# 文本输入
user_name = st.text_input("请输入你的名字", "默认名称")
# 滑块选择
slider_val = st.slider("选择数值", 0, 100, 50)
# 下拉选择
option = st.selectbox("选择编程语言", ["Python", "JavaScript", "Java"])
# 按钮事件
if st.button("点击我"):
    st.write("按钮被点击了！")
import pandas as pd
import numpy as np
# 展示数据框
data = pd.DataFrame(np.random.randn(20,3), columns=['A','B','C'])
st.dataframe(data)
# 绘制图表
st.line_chart(data) # 折线图
# 集成Matplotlib
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.plot(data['A'])
st.pyplot(fig)
if 'count' not in st.session_state:
    st.session_state.count = 0
def increment_counter():
    st.session_state.count += 1
st.button('计数器', on_click=increment_counter)
st.write('当前计数:', st.session_state.count)
# 侧边栏
with st.sidebar:
    st.write("这是侧边栏内容")
# 多列布局
col1, col2 = st.columns(2)
with col1:
    st.write("第一列内容")
with col2:
    st.write("第二列内容")