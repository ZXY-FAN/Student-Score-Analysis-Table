#项目介绍
import streamlit as st
import pandas as pd

def show_intro(df):
    st.title("Introduction to student performance analysis")
    
    st.markdown("""
    ## Project Overview             
    This dashboard aims to analyze various factors that affect students' exam scores, providing data-driven insights for educators, parents, and policymakers.             
    ###  Research Question        
    - What factors have the greatest impact on students' exam scores?
    - What are the differences in performance among different student groups?
    - How to optimize the allocation of educational resources to improve overall performance?
    ###  Dataset Information
    """)
    
    # 显示数据基本信息
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total numbel of students", len(df))
    
    with col2:
        st.metric("Number of features", len(df.columns) - 2)  # 减去多余列
    
    with col3:
        avg_score = df['Exam_Score'].mean()
        st.metric("Average exam score", f"{avg_score:.1f}")
    
    st.markdown("""
    ### Analysis Objectives
    1. **Identify key influencing factors**: Determine the most important predictors of exam scores
    2. **Group difference analysis**: comparing the performance of students from different backgrounds
    3. **Resource optimization suggestions**: Based on data findings, propose improvement suggestions

    ### Analysis Method
    - Descriptive statistical analysis
    - Correlation analysis
    - Group comparison
    - Visual exploration

    ### Data description
    - Data source: Simulated student dataset
    - Time range: cross-sectional data
    - Sample size: {} student records
    - Including features: 20 dimensions such as learning time, attendance rate, family support, resource acquisition, etc
    """.format(len(df)))
    
    # 显示数据预览
    with st.expander("View data samples"):
        st.dataframe(df.head(10).set_axis(range(1,11)))
    
    # 显示数据字典
    with st.expander("Data dictionary"):
        data_dict = {
        'Feature': [
            'Hours_Studied', 'Attendance', 'Parental_Involvement', 'Access_to_Resources',
            'Extracurricular_Activities', 'Sleep_Hours', 'Previous_Scores', 'Motivation_Level',
            'Internet_Access', 'Tutoring_Sessions', 'Family_Income', 'Teacher_Quality',
            'School_Type', 'Peer_Influence', 'Physical_Activity', 'Learning_Disabilities',
            'Parental_Education_Level', 'Distance_from_Home', 'Gender', 'Exam_Score'
        ],
        'Description': [
            'Hours of study per week', 'Attendance rate in percentage', 'Level of parental involvement', 'Convenience of resource access',
            'Participation in extracurricular activities', 'Hours of sleep per night', 'Previous academic scores', 'Level of learning motivation',
            'Is there Internet access?', 'Number of tutoring sessions', 'Family income level', 'Teacher quality',
            'School type', 'Peer influence', 'Hours of physical activity per week', 'Whether there is a learning disability',
            'Parental education level', 'Distance between home and school', 'Gender', 'Exam scores'
        ],
        'Type': [
            'Value', 'Value', 'Class', 'Class',
            'Class', 'Value', 'Value', 'Class',
            'Class', 'Value', 'Class', 'Class',
            'Class', 'Class', 'Value', 'Class',
            'Class', 'Class', 'Class', 'Value'
        ]
        }
        st.table(pd.DataFrame(data_dict, index=range(1,21)))
    