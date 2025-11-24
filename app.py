import streamlit as st
from utils.io import load_data
from utils.prep import prepare_data
import sections.intro as intro
import sections.overview as overview
import sections.deep_dives as analysis
import sections.conclusions as conclusions

# 页面配置
st.set_page_config(
    page_title="Student Score Analysis Table",    #网页名称
    page_icon="practice",
    layout="wide",      #使用整个屏幕宽度
    initial_sidebar_state="expanded"    #默认侧边栏打开
)

# 加载数据
@st.cache_data  #缓存结果，防止每次调用都要重新运行一遍
def get_data():
    df = load_data()
    df_clean = prepare_data(df)
    return df_clean

# 侧边栏导航
#侧边栏两个校标
st.markdown(
    """
    <style>
    [data-testid="stSidebar"] {
        background-color: lightyellow;
    }
    </style>
    """,
    unsafe_allow_html=True
)
col1, col2= st.sidebar.columns([1,2])
with col1:
    st.image("assets/WUT-Logo.png", caption="WUT", width=60)
with col2:
    st.image("assets/Efrei校标.png", caption="EFREI", width=140)
#侧边栏切换页面
st.sidebar.title("Navigation")
section = st.sidebar.radio(
    "Selection analysis section:",
    ["Project Introduction", "Data Overview", "Deep Analysis", "Conclusion and Recommendations"]
)

st.sidebar.title("Information")
st.sidebar.write("Student：XiaoYang Zou")
st.sidebar.write("Email：xiaoyang.zou@efrei.net")
st.sidebar.write("Data source：")
st.sidebar.write("https://www.kaggle.com/datasets/ayeshaseherr/student-performance/data")
st.sidebar.write("github URL:https://github.com/ZXY-FAN/Student-Score-Analysis-Table")

# 数据加载
with st.spinner('Data loading in progress...'):
    df = get_data()

# 根据选择显示不同部分
if section == "Project Introduction":
    intro.show_intro(df)
elif section == "Data Overview":
    overview.show_overview(df)
elif section == "Deep Analysis":
    analysis.show_analysis(df)
elif section == "Conclusion and Recommendations":
    conclusions.show_conclusions(df)