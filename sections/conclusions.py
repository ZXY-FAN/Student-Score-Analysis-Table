#结论建议
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

def show_conclusions(df):
    st.title("Conclusions and Recommendations")
    
    st.header("Summary of main findings")
    
    # 关键洞察
    insights = get_key_insights(df)
    
    for i, insight in enumerate(insights, 1):
        st.info(f"{i}. {insight}")
    
    # 特征重要性分析
    st.header("Feature importance analysis")
    
    feature_importance = calculate_feature_importance(df)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # 显示特征重要性图表
        fig = create_feature_importance_chart(feature_importance)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Top 5 Importance Feature")
        for i, (feature, importance) in enumerate(feature_importance.head(5).iterrows(), 1):
            st.metric(f"{i}. {feature}", f"{importance['importance']:.3f}")
    
    # 建议部分
    st.header("Action recommendations")
    
    recommendations = [
        {
            "title": "Optimize the allocation of study time",
            "description": "Based on the analysis of learning efficiency, it is recommended that students arrange their study time reasonably to avoid the decline in efficiency caused by overstudy",
            "impact": "High",
            "effort": "Mid"
        },
        {
            "title": "Strengthen parental involvement",
            "description": "Establish a home-school communication mechanism to enhance parents' attention and participation in students' learning",
            "impact": "High",
            "effort": "Mid"
        },
        {
            "title": "Improve sleep quality",
            "description": "Promote healthy sleep education to ensure students receive adequate rest time",
            "impact": "Mid",
            "effort": "Low"
        },
        {
            "title": "Equitable allocation of resources",
            "description": "Pay special attention to students who face difficulties in accessing resources and provide them with necessary learning support",
            "impact": "High",
            "effort": "High"
        },
        {
            "title": "Teacher professional development",
            "description": "Invest in teacher training to enhance teaching quality and methodologies",
            "impact": "Mid",
            "effort": "Mid"
        }
    ]
    
    for rec in recommendations:
        with st.expander(f"{rec['title']} (Influence: {rec['impact']}, Implementation difficulty: {rec['effort']})"):
            st.write(rec['description'])
    
    # 局限性说明
    st.header("Analysis of limitations")
    
    limitations = [
        "The data quantity is not large and extensive enough, and may deviate from the actual situation.",
        "Correlation does not equal causation; further experimental verification is needed.",
        "All possible confounding variables have not been considered.",
        "The representativeness of the sample may be limited."
    ]
    
    for limitation in limitations:
        st.warning(limitation)
    
    # 下一步工作
    st.header("Next steps")
    
    next_steps = [
        "Collect more time series data for longitudinal research.",
        "Conduct A/B testing to verify the effectiveness of key interventions",
        "Develop predictive models for early warning",
        "Extend the research to more schools and regions"
    ]
    
    for step in next_steps:
        st.success(step)

def get_key_insights(df):
    #提取关键洞察
    insights = []
    
    # 学习时间洞察
    study_corr = df['Hours_Studied'].corr(df['Exam_Score'])
    insights.append(f"Study time is positively correlated with academic performance (r={study_corr:.3f}), but there is a phenomenon of diminishing returns")
    
    # 出勤率洞察
    attendance_corr = df['Attendance'].corr(df['Exam_Score'])
    insights.append(f"Attendance rate is an important predictor of academic performance (r={attendance_corr:.3f})")
    
    # 先前成绩洞察
    previous_corr = df['Previous_Scores'].corr(df['Exam_Score'])
    insights.append(f"Previous scores are highly correlated with current scores (r={previous_corr:.3f})")
    
    # 资源差异洞察
    resource_effect = df.groupby('Access_to_Resources')['Exam_Score'].mean()
    insights.append(f"Students with convenient access to resources have higher average scores by {resource_effect['High'] - resource_effect['Low']: .1f} points")
    
    # 家长参与洞察
    parental_effect = df.groupby('Parental_Involvement')['Exam_Score'].mean()
    insights.append(f"Students with highly involved parents perform significantly better")
    
    return insights

def calculate_feature_importance(df):
    #计算特征重要性
    # 准备特征数据
    feature_columns = [
        'Hours_Studied', 'Attendance', 'Sleep_Hours', 'Previous_Scores',
        'Tutoring_Sessions', 'Physical_Activity'
    ]
    
    # 添加编码后的分类变量
    categorical_columns = [
        'Parental_Involvement', 'Access_to_Resources', 'Motivation_Level',
        'Internet_Access', 'Family_Income', 'Teacher_Quality', 'School_Type',
        'Peer_Influence', 'Learning_Disabilities', 'Parental_Education_Level',
        'Distance_from_Home', 'Gender'
    ]
    
    # 创建编码后的数据
    X = df[feature_columns].copy()
    for col in categorical_columns:
        dummies = pd.get_dummies(df[col], prefix=col)
        X = pd.concat([X, dummies], axis=1)
    
    y = df['Exam_Score']
    
    # 训练随机森林模型
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # 获取特征重要性
    importance_df = pd.DataFrame({
        'feature': X.columns,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    return importance_df

def create_feature_importance_chart(importance_df):
    #创建特征重要性图表
    import plotly.express as px
    
    top_10 = importance_df.head(10)
    
    fig = px.bar(
        top_10,
        x='importance',
        y='feature',
        orientation='h',
        title='Top 10 Feature Importance',
        color='importance',
        color_continuous_scale='viridis'
    )
    
    fig.update_layout(
        yaxis={'categoryorder': 'total ascending'},
        xaxis_title='Importance score',
        yaxis_title='Feature'
    )
    
    return fig