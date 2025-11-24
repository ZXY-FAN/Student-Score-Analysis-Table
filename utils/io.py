#数据加载
import streamlit as st
import pandas as pd

@st.cache_data
def load_data():
    #加载学生数据集
    try:
        # 从本地文件加载
        df = pd.read_csv('data/Student.csv')
        return df
    except FileNotFoundError:
        st.error("数据文件未找到，请确保Student.csv在正确位置")
        return pd.DataFrame()

def get_data_info(df):
    #获取数据基本信息
    info = {
        'shape': df.shape,
        'columns': list(df.columns),
        'missing_values': df.isnull().sum(),
        'data_types': df.dtypes
    }
    return info