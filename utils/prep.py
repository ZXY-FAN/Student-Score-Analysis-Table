#数据预处理
import pandas as pd
import numpy as np

#数据清洗和预处理
def prepare_data(df):
    df_clean = df.copy()
    
    # 处理缺失值
    df_clean = handle_missing_values(df_clean)

    # 验证数据范围和有效性
    df_clean = validate_data_ranges(df_clean)
    
    # 数据类型转换
    df_clean = convert_data_types(df_clean)
    
    # 创建新特征
    df_clean = create_features(df_clean)
    
    return df_clean

#处理缺失值
def handle_missing_values(df):
    # 对于数值列，用中位数填充
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())
    
    # 对于分类列，用众数填充
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        df[col] = df[col].fillna(df[col].mode()[0] if len(df[col].mode()) > 0 else 'Unknown')
    
    return df

#验证数据范围和有效性
def validate_data_ranges(df):
    #验证考试成绩 (Exam_Score) 必须在 0-100 范围内
    #移除无效成绩记录
    df = df[
        (df['Exam_Score'] >= 0) &  # 成绩大于等于0
        (df['Exam_Score'] <= 100) &  # 成绩小于等于100
        (df['Exam_Score'].notnull())  # 成绩不为空
    ]

    #验证学习时间 (Hours_Studied) 的合理性 (0-168小时/周)
    #将超出范围的学习时间限制在合理范围内
    df['Hours_Studied'] = df['Hours_Studied'].clip(lower=0, upper=168)

    #验证出勤率 (Attendance) 必须在 0-100% 范围内
    df['Attendance'] = df['Attendance'].clip(lower=0, upper=100)

    #验证睡眠时间 (Sleep_Hours) 的合理性 (0-24小时/天)
    df['Sleep_Hours'] = df['Sleep_Hours'].clip(lower=0, upper=24)

    #验证先前成绩 (Previous_Scores) 必须在 0-100 范围内
    df['Previous_Scores'] = df['Previous_Scores'].clip(lower=0, upper=100)

    #验证辅导课程次数 (Tutoring_Sessions) 不能为负数
    df['Tutoring_Sessions'] = df['Tutoring_Sessions'].clip(lower=0)

    #验证体育活动时间 (Physical_Activity) 不能为负数
    df['Physical_Activity'] = df['Physical_Activity'].clip(lower=0)

    #验证分类变量的有效性
    valid_categories = {
        'Parental_Involvement': ['Low', 'Medium', 'High'],  # 家长参与度的有效值
        'Access_to_Resources': ['Low', 'Medium', 'High'],  # 资源获取的有效值
        'Extracurricular_Activities': ['Yes', 'No'],  # 课外活动的有效值
        'Motivation_Level': ['Low', 'Medium', 'High'],  # 动机水平的有效值
        'Internet_Access': ['Yes', 'No'],  # 互联网接入的有效值
        'Family_Income': ['Low', 'Medium', 'High'],  # 家庭收入的有效值
        'Teacher_Quality': ['Low', 'Medium', 'High'],  # 教师质量的有效值
        'School_Type': ['Public', 'Private'],  # 学校类型的有效值
        'Peer_Influence': ['Positive', 'Neutral', 'Negative'],  # 同伴影响的有效值
        'Learning_Disabilities': ['Yes', 'No'],  # 学习障碍的有效值
        'Parental_Education_Level': ['High School', 'College', 'Postgraduate'],  # 家长教育水平的有效值
        'Distance_from_Home': ['Near', 'Moderate', 'Far'],  # 家庭距离的有效值
        'Gender': ['Male', 'Female']  # 性别的有效值
    }
    for column, valid_values in valid_categories.items():
         # 用众数替换无效值
        if not df[column].mode().empty:  # 检查是否存在众数
            mode_value = df[column].mode()[0]  # 获取众数
        else:
            mode_value = valid_values[0]  # 如果没有众数，使用第一个有效值
        # 替换无效值
        df[column] = df[column].apply(
            lambda x: x if x in valid_values else mode_value  # 如果是有效值则保留，否则替换为众数
        )
    
    #处理重复记录
    df = df.drop_duplicates()

    return df



#转换数据类型
def convert_data_types(df):
    # 确保数值列是数值类型
    numeric_columns = ['Hours_Studied', 'Attendance', 'Sleep_Hours', 'Previous_Scores', 
                     'Tutoring_Sessions', 'Physical_Activity', 'Exam_Score']
    
    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    
    return df

#创建新特征
def create_features(df):
    # 创建表现等级
    df['Performance_Level'] = pd.cut(
        df['Exam_Score'],
        bins=[0, 60, 70, 80, 90, 100],
        labels=['Fail', 'Pass', 'Good', 'Excellent', 'Outstanding']
    )
    
    # 创建学习效率特征
    df['Study_Efficiency'] = df['Exam_Score'] / df['Hours_Studied']
    df['Study_Efficiency'] = df['Study_Efficiency'].replace([np.inf, -np.inf], np.nan)
    df['Study_Efficiency'] = df['Study_Efficiency'].fillna(df['Study_Efficiency'].median())
    
    return df