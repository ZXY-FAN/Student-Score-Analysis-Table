#数据概览
import streamlit as st
import pandas as pd
import plotly.express as px
from utils.viz import create_distribution_chart, create_correlation_heatmap

def show_overview(df):
    st.title("Data Overview")
    
    # KPI指标
    st.header("Key performance indicators")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_score = df['Exam_Score'].mean()
        st.metric("Average score", f"{avg_score:.1f}")
    
    with col2:
        pass_rate = (df['Exam_Score'] >= 60).mean() * 100
        st.metric("Pass rate", f"{pass_rate:.1f}%")
    
    with col3:
        avg_study_hours = df['Hours_Studied'].mean()
        st.metric("Average learning time", f"{avg_study_hours:.1f}hour/week")
    
    with col4:
        avg_attendance = df['Attendance'].mean()
        st.metric("Average attendance rate", f"{avg_attendance:.1f}%")
    
    # 成绩分布
    st.header("Exam_Score")
    col1, col2 = st.columns([2, 1]) #将页面分为2：1的宽比
    
    with col1:
        fig = create_distribution_chart(df, 'Exam_Score', 'Distribution of Exam_scores')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Grade Statistics")
        st.metric("Max", f"{df['Exam_Score'].max():.1f}")
        st.metric("Min", f"{df['Exam_Score'].min():.1f}")
        st.metric("Mid", f"{df['Exam_Score'].median():.1f}")
        st.metric("SD", f"{df['Exam_Score'].std():.1f}")

    # 数值数据查看
    st.header("Data View")
    colums_select = st.select_slider(
        'Select colum what you want to konw',
        options=['Hours_Studied', 'Attendance', 'Sleep_Hours', 'Previous_Scores',
        'Tutoring_Sessions', 'Physical_Activity', 'Exam_Score', 'Parental_Involvement', 
        'Access_to_Resources', 'Extracurricular_Activities', 'Motivation_Level', 
        'Internet_Access', 'Family_Income', 'Teacher_Quality', 'School_Type', 
        'Peer_Influence', 'Learning_Disabilities', 'Parental_Education_Level', 
        'Distance_from_Home', 'Gender']
    )
    st.write('Select:',colums_select)
    fig = create_distribution_chart(df, colums_select, 'Data')
    st.plotly_chart(fig, use_container_width=True)

    # 相关性分析
    st.header("Correlation analysis of numerical column features")
    
    # 选择数值列进行相关性分析
    numeric_columns = [
        'Hours_Studied', 'Attendance', 'Sleep_Hours', 'Previous_Scores',
        'Tutoring_Sessions', 'Physical_Activity', 'Exam_Score'
    ]
    
    fig = create_correlation_heatmap(df, numeric_columns,'Heatmap')
    st.plotly_chart(fig, use_container_width=True)