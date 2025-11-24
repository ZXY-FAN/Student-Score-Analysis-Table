#可视化工具
import plotly.express as px
import plotly.graph_objects as go
import plotly.figure_factory as ff
import pandas as pd
import streamlit as st

def create_correlation_heatmap(df, numeric_columns, title):
    #创建相关性热力图
    corr_matrix = df[numeric_columns].corr()
    
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.columns,
        colorscale='RdBu',
        zmid=0,
        hoverongaps=False,
        hovertemplate='%{x} vs %{y}: %{z:.3f}<extra></extra>'
    ))
    #更新图表的布局设置
    fig.update_layout(
        title=title,
        width=600,
        height=600
    )
    
    return fig

def create_distribution_chart(df, column, title):
    #创建分布图表
    fig = px.histogram(
        df, 
        x=column,
        title=title,
        nbins=30,
        color_discrete_sequence=['#1f77b4']
    )
    fig.update_layout(
        bargap=0.1,     #设置柱状图之间的间距为0.1
        xaxis_title=column,
        yaxis_title='Num'
    )
    return fig

def create_line_chart(df, x_col, y_col, title):
    #创建折线图
    fig = px.line(
        df,
        x=x_col,
        y=y_col,
        title=title,
    )
    fig.update_layout(
        xaxis_title=x_col,
        yaxis_title=y_col,
        hovermode='x unified' # 设置悬停模式，在X轴位置统一显示所有线的值
    )
    return fig

def create_box_plot(df, x_col, y_col, title):
    #创建箱线图
    fig = px.box(
        df, 
        x=x_col, 
        y=y_col,
        title=title,
        color=x_col
    )
    return fig

def create_scatter_plot(df, x_col, y_col, color_col, title):
    #创建散点图
    fig = px.scatter(
        df, 
        x=x_col, 
        y=y_col,
        color=color_col,
        title=title,
        opacity=0.7
    )
    return fig

def create_bar_chart(df, x_col, y_col, title):
    #创建柱状图
    fig = px.bar(
        df,
        x=x_col,
        y=y_col,
        title=title,
        color=x_col
    )
    return fig