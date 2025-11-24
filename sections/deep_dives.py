#深度分析
import streamlit as st
import pandas as pd
import plotly.express as px
from utils.viz import create_box_plot, create_scatter_plot, create_bar_chart

#判断是分类数据还是数值数据
def data_categories(data_multiselect):
    classification_categories = {
        'Parental_Involvement', 'Access_to_Resources', 'Extracurricular_Activities', 
        'Motivation_Level', 'Internet_Access', 'Family_Income', 'Teacher_Quality', 
        'School_Type', 'Peer_Influence', 'Learning_Disabilities', 'Parental_Education_Level', 
        'Distance_from_Home', 'Gender'}
    
    i = []
    j = []
    for x in data_multiselect:
        if x in classification_categories:
            i.append(x)
        else :
            j.append(x)
    categories = [i, j]
    return categories

#with col:的缩写函数(分类类型)
def col_types0(i, df, categories):
    types = st.multiselect(     #下拉多选框
        categories[0][i],   #标题
        options=df[categories[0][i]].unique(),  #选项  .unique() 返回该列的所有唯一值，去除重复项
        default=df[categories[0][i]].unique()   #默认
    )
    return types

#with col:的缩写函数(数值类型)
def col_num(i, df, categories):
    #数值数据的范围选择器
    col_name = categories[1][i]
    # 获取最小值和最大值
    min_val = float(df[col_name].min())
    max_val = float(df[col_name].max())
    
    # 创建滑块
    selected_range = st.slider(
        f"Select range:{col_name}",
        min_value=min_val,
        max_value=max_val,
        value=(min_val, max_val),
        key=f"slider_{col_name}_{i}"  # 添加i确保key唯一
    )
    
    return selected_range
    

#应用过滤器的缩写函数
def filtered_data(df, categories, filtered_types, numerical_filters=None):
    #完整的过滤函数，处理分类和数值数据
    # 初始化条件
    condition = pd.Series([True] * len(df))
    
    # 处理分类数据过滤
    for i in range(min(len(categories[0]), len(filtered_types))):
        if filtered_types[i]:  # 只有当有选择的值时才应用过滤
            category_condition = df[categories[0][i]].isin(filtered_types[i])
            condition = condition & category_condition
    
    # 处理数值数据过滤
    if numerical_filters:
        for filter_obj in numerical_filters:
            col_name = filter_obj['column']
            min_val, max_val = filter_obj['range']
            numerical_condition = (df[col_name] >= min_val) & (df[col_name] <= max_val)
            condition = condition & numerical_condition
    
    return condition

def show_analysis(df):
    st.title("Deep analysis")
    
    # 分析维度选择
    analysis_type = st.selectbox(
        "Select analysis dimension:",
        ["Analysis of learning habits", "Family background analysis", "School resource analysis", "Personal characteristic analysis"]
    )
    st.header(analysis_type)

    # 过滤器
    st.markdown("---")
    if analysis_type == "Analysis of learning habits":#"学习时长","出勤率","睡眠时间","辅导课程","体育活动"
        data_multiselect=["Hours_Studied","Attendance","Sleep_Hours","Tutoring_Sessions","Physical_Activity"]
    elif analysis_type == "Family background analysis":#"家长参与","互联网接入","家庭收入","父母教育水平","离家距离"
        data_multiselect=["Parental_Involvement","Internet_Access","Family_Income","Parental_Education_Level","Distance_from_Home"]
    elif analysis_type == "School resource analysis":#"资源访问","课外活动","教师素质","学校类型"
        data_multiselect=["Access_to_Resources","Extracurricular_Activities","Teacher_Quality","School_Type"]
    elif analysis_type == "Personal characteristic analysis":#"先前得分","动机水平","同伴影响","学习障碍","性别"
        data_multiselect=["Previous_Scores","Motivation_Level","Peer_Influence","Learning_Disabilities","Gender"]
    
    categories = data_categories(data_multiselect)
    filtered_types = []
    numerical_filters = []
    if len(categories[0])>0:
        st.write("Data filter")
        n = len(categories[0])
        coln = st.columns(n)
        for i,col in enumerate(coln):
            with col:
                filtered_types.append(col_types0(i, df, categories))
    if len(categories[1])>0:
        st.write("Data selector")
        n = len(categories[1])
        coln = st.columns(n)
        for i,col in enumerate(coln):
            with col:
                selected_range = col_num(i, df, categories)
                numerical_filters.append({
                    'column': categories[1][i],
                    'range': selected_range
                })
    # 应用过滤器    判断是否在所选择的类型里面
    filtered_df = df[filtered_data(df, categories, filtered_types, numerical_filters)]
    st.markdown("---")


    if analysis_type == "Analysis of learning habits":
        show_study_habits_analysis(filtered_df)
    elif analysis_type == "Family background analysis":
        show_family_background_analysis(filtered_df)
    elif analysis_type == "School resource analysis":
        show_school_resources_analysis(filtered_df)
    elif analysis_type == "Personal characteristic analysis":
        show_personal_characteristics_analysis(filtered_df)


def show_study_habits_analysis(df):
    col1, col2 = st.columns(2)   
    with col1:
        # 学习时间 vs 成绩
        fig = create_scatter_plot(df, 'Hours_Studied', 'Exam_Score', 'Motivation_Level', 'The relationship between study time and exam scores')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # 出勤率 vs 成绩
        fig = create_scatter_plot(df, 'Attendance', 'Exam_Score', 'Performance_Level', 'The relationship between attendance rate and exam scores')
        st.plotly_chart(fig, use_container_width=True)
    
    col3, col4 = st.columns(2)
    
    with col3:
        # 睡眠时间分析
        fig = create_box_plot(df, 'Performance_Level', 'Sleep_Hours', 'Distribution of sleep duration across different levels of performance')
        st.plotly_chart(fig, use_container_width=True)
    
    with col4:
        # 动机水平分析
        motivation_scores = df.groupby('Motivation_Level')['Exam_Score'].mean().reset_index()
        fig = create_bar_chart(motivation_scores, 'Motivation_Level', 'Exam_Score', 'Scores for different levels of motivation')
        st.plotly_chart(fig, use_container_width=True)

def show_family_background_analysis(df):    
    col1, col2 = st.columns(2)  
    with col1:
        # 家长参与度分析
        fig = create_box_plot(df, 'Parental_Involvement', 'Exam_Score','The impact of parental involvement on academic performance')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # 家庭收入分析
        income_scores = df.groupby('Family_Income')['Exam_Score'].mean().reset_index()
        fig = create_bar_chart(income_scores, 'Family_Income', 'Exam_Score', 'The relationship between family income and  academic performance')
        st.plotly_chart(fig, use_container_width=True)
    
    col3, col4 = st.columns(2)
    
    with col3:
        # 家长教育水平
        edu_scores = df.groupby('Parental_Education_Level')['Exam_Score'].mean().reset_index()
        fig = create_bar_chart(edu_scores, 'Parental_Education_Level', 'Exam_Score', 'Parental education level and academic performance')
        st.plotly_chart(fig, use_container_width=True)
    
    with col4:
        # 资源获取分析
        resource_scores = df.groupby('Access_to_Resources')['Exam_Score'].mean().reset_index()
        fig = create_bar_chart(resource_scores, 'Access_to_Resources', 'Exam_Score', 'Resource acquisition and grade')
        st.plotly_chart(fig, use_container_width=True)

def show_school_resources_analysis(df):  
    col1, col2 = st.columns(2) 
    with col1:
        # 学校类型比较
        school_scores = df.groupby('School_Type')['Exam_Score'].mean().reset_index()
        fig = create_bar_chart(school_scores, 'School_Type', 'Exam_Score', 'Scores of different types of schools')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # 教师质量分析
        teacher_scores = df.groupby('Teacher_Quality')['Exam_Score'].mean().reset_index()
        fig = create_bar_chart(teacher_scores, 'Teacher_Quality', 'Exam_Score', 'Teacher quality and grades')
        st.plotly_chart(fig, use_container_width=True)
    
    col3, col4 = st.columns(2)
    
    with col3:
        # 互联网接入影响
        internet_scores = df.groupby('Internet_Access')['Exam_Score'].mean().reset_index()
        fig = create_bar_chart(internet_scores, 'Internet_Access', 'Exam_Score', 'The impact of Internet access on academic performance')
        st.plotly_chart(fig, use_container_width=True)
    
    with col4:
        # 辅导课程效果
        fig = create_scatter_plot(df, 'Tutoring_Sessions', 'Exam_Score', 'Performance_Level', 'The relationship between the number of tutoring sessions and academic performance')
        st.plotly_chart(fig, use_container_width=True)

def show_personal_characteristics_analysis(df):
    col1, col2 = st.columns(2)
    with col1:
        # 性别差异
        gender_scores = df.groupby('Gender')['Exam_Score'].mean().reset_index()
        fig = create_bar_chart(gender_scores, 'Gender', 'Exam_Score', 'Gender and score')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # 体育活动分析
        fig = create_scatter_plot(df, 'Physical_Activity', 'Exam_Score', 'Gender', 'The relationship between sports activities and academic performance')
        st.plotly_chart(fig, use_container_width=True)
    
    col3, col4 = st.columns(2)
    
    with col3:
        # 学习障碍影响
        disability_scores = df.groupby('Learning_Disabilities')['Exam_Score'].mean().reset_index()
        fig = create_bar_chart(disability_scores, 'Learning_Disabilities', 'Exam_Score', 'The impact of learning disabilities on academic performance')
        st.plotly_chart(fig, use_container_width=True)
    
    with col4:
        # 同伴影响
        peer_scores = df.groupby('Peer_Influence')['Exam_Score'].mean().reset_index()
        fig = create_bar_chart(peer_scores, 'Peer_Influence', 'Exam_Score', 'Peer influence and academic performance')
        st.plotly_chart(fig, use_container_width=True)