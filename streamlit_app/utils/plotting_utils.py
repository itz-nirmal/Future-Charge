"""
Plotting utilities for the Future-Charge Streamlit application
"""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple

def create_time_series_plot(data: pd.DataFrame, 
                           x_col: str = 'Date', 
                           y_col: str = 'Demand',
                           title: str = 'EV Charging Demand Over Time') -> go.Figure:
    """
    Create an interactive time series plot
    """
    fig = px.line(data, x=x_col, y=y_col, 
                  title=title,
                  color_discrete_sequence=['#667eea'])
    
    fig.update_layout(
        height=500,
        xaxis_title="Date",
        yaxis_title="Demand Score",
        hovermode='x unified',
        showlegend=False
    )
    
    return fig

def create_hourly_pattern_plot(data: pd.DataFrame) -> go.Figure:
    """
    Create hourly demand pattern visualization
    """
    fig = px.line(data, x='Hour', y='Demand', color='DayType',
                  title='Demand Patterns: Weekday vs Weekend',
                  color_discrete_map={'Weekday': '#667eea', 'Weekend': '#764ba2'})
    
    # Add peak hour annotations
    fig.add_vrect(x0=7, x1=9, fillcolor="rgba(255,0,0,0.2)", 
                  layer="below", line_width=0,
                  annotation_text="Morning Peak", annotation_position="top left")
    fig.add_vrect(x0=17, x1=19, fillcolor="rgba(255,0,0,0.2)", 
                  layer="below", line_width=0,
                  annotation_text="Evening Peak", annotation_position="top right")
    
    fig.update_layout(
        height=400,
        xaxis_title="Hour of Day",
        yaxis_title="Average Demand",
        hovermode='x unified'
    )
    
    return fig

def create_geographic_scatter_map(data: pd.DataFrame) -> go.Figure:
    """
    Create geographic scatter plot on map
    """
    fig = px.scatter_mapbox(data, 
                           lat='Latitude', lon='Longitude',
                           size='Demand', color='StationType',
                           hover_data=['Demand', 'UtilizationRate'],
                           title='EV Charging Stations - Demand Distribution',
                           mapbox_style='carto-positron',
                           height=600,
                           size_max=20,
                           color_discrete_map={
                               'Fast': '#e74c3c',
                               'Standard': '#3498db', 
                               'Super': '#f39c12'
                           })
    
    # Center map on data
    fig.update_layout(
        mapbox_center={"lat": data['Latitude'].mean(), "lon": data['Longitude'].mean()},
        mapbox_zoom=10
    )
    
    return fig

def create_correlation_heatmap(correlation_matrix: np.ndarray, 
                             feature_names: List[str]) -> go.Figure:
    """
    Create correlation heatmap
    """
    fig = px.imshow(correlation_matrix, 
                   x=feature_names, y=feature_names,
                   title="Feature Correlation Matrix",
                   color_continuous_scale='RdBu_r',
                   aspect='auto',
                   text_auto=True)
    
    fig.update_layout(height=600)
    return fig

def create_feature_importance_plot(importance_data: pd.DataFrame) -> go.Figure:
    """
    Create feature importance horizontal bar chart
    """
    fig = px.bar(importance_data, 
                 x='Importance', y='Feature', 
                 orientation='h',
                 title='Feature Importance in Best Model',
                 color='Importance', 
                 color_continuous_scale='viridis')
    
    fig.update_layout(
        height=400,
        yaxis={'categoryorder': 'total ascending'}
    )
    
    return fig

def create_model_comparison_subplot(results_df: pd.DataFrame) -> go.Figure:
    """
    Create comprehensive model comparison subplot
    """
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('R² Score', 'RMSE', 'MAE', 'Training Time (s)'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    colors = ['#667eea', '#764ba2', '#f093fb', '#f5576c']
    
    # R² Score
    fig.add_trace(
        go.Bar(x=results_df['Model'], y=results_df['R² Score'], 
               name='R² Score', marker_color=colors[0]),
        row=1, col=1
    )
    
    # RMSE
    fig.add_trace(
        go.Bar(x=results_df['Model'], y=results_df['RMSE'], 
               name='RMSE', marker_color=colors[1]),
        row=1, col=2
    )
    
    # MAE
    fig.add_trace(
        go.Bar(x=results_df['Model'], y=results_df['MAE'], 
               name='MAE', marker_color=colors[2]),
        row=2, col=1
    )
    
    # Training Time
    fig.add_trace(
        go.Bar(x=results_df['Model'], y=results_df['Training Time (s)'], 
               name='Training Time', marker_color=colors[3]),
        row=2, col=2
    )
    
    fig.update_layout(height=600, showlegend=False, 
                     title_text="Model Performance Comparison")
    
    return fig

def create_demand_distribution_plot(data: pd.DataFrame, 
                                   column: str = 'demand_score') -> go.Figure:
    """
    Create demand distribution histogram
    """
    fig = px.histogram(data, x=column, 
                      title=f'{column.title()} Distribution',
                      color_discrete_sequence=['#667eea'],
                      nbins=50)
    
    # Add statistics annotations
    mean_val = data[column].mean()
    median_val = data[column].median()
    
    fig.add_vline(x=mean_val, line_dash="dash", line_color="red",
                  annotation_text=f"Mean: {mean_val:.2f}")
    fig.add_vline(x=median_val, line_dash="dash", line_color="green",
                  annotation_text=f"Median: {median_val:.2f}")
    
    fig.update_layout(height=400, showlegend=False)
    return fig

def create_seasonal_analysis_plot(data: pd.DataFrame) -> go.Figure:
    """
    Create seasonal demand analysis
    """
    # Group by month for seasonal analysis
    monthly_data = data.groupby('Month')['Demand'].agg(['mean', 'std']).reset_index()
    
    fig = go.Figure()
    
    # Add mean line
    fig.add_trace(go.Scatter(
        x=monthly_data['Month'], 
        y=monthly_data['mean'],
        mode='lines+markers',
        name='Average Demand',
        line=dict(color='#667eea', width=3),
        marker=dict(size=8)
    ))
    
    # Add error bars for standard deviation
    fig.add_trace(go.Scatter(
        x=monthly_data['Month'], 
        y=monthly_data['mean'] + monthly_data['std'],
        mode='lines',
        line=dict(width=0),
        showlegend=False,
        hovertemplate='Upper Bound'
    ))
    
    fig.add_trace(go.Scatter(
        x=monthly_data['Month'], 
        y=monthly_data['mean'] - monthly_data['std'],
        mode='lines',
        line=dict(width=0),
        fill='tonexty',
        fillcolor='rgba(102, 126, 234, 0.2)',
        showlegend=False,
        hovertemplate='Lower Bound'
    ))
    
    fig.update_layout(
        title='Seasonal Demand Variation',
        xaxis_title='Month',
        yaxis_title='Demand Score',
        height=400,
        hovermode='x unified'
    )
    
    return fig

def create_prediction_gauge(predicted_value: float, 
                           min_val: float = 0, 
                           max_val: float = 200) -> go.Figure:
    """
    Create a gauge chart for demand prediction
    """
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = predicted_value,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Predicted Demand Score"},
        delta = {'reference': 100},
        gauge = {
            'axis': {'range': [None, max_val]},
            'bar': {'color': "#667eea"},
            'steps': [
                {'range': [0, 50], 'color': "lightgray"},
                {'range': [50, 100], 'color': "gray"},
                {'range': [100, 150], 'color': "orange"},
                {'range': [150, 200], 'color': "red"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 150
            }
        }
    ))
    
    fig.update_layout(height=400)
    return fig

def create_peak_analysis_pie(hourly_data: pd.DataFrame) -> go.Figure:
    """
    Create pie chart for peak vs off-peak analysis
    """
    # Define peak hours
    peak_hours = [7, 8, 9, 17, 18, 19]
    
    peak_demand = hourly_data[hourly_data['Hour'].isin(peak_hours)]['Demand'].sum()
    off_peak_demand = hourly_data[~hourly_data['Hour'].isin(peak_hours)]['Demand'].sum()
    
    total_demand = peak_demand + off_peak_demand
    peak_percentage = (peak_demand / total_demand) * 100
    off_peak_percentage = (off_peak_demand / total_demand) * 100
    
    fig = px.pie(
        values=[peak_percentage, off_peak_percentage],
        names=['Peak Hours', 'Off-Peak Hours'],
        title='Peak vs Off-Peak Demand Distribution',
        color_discrete_sequence=['#e74c3c', '#3498db']
    )
    
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=400)
    
    return fig

def create_battery_level_impact_plot(data: pd.DataFrame) -> go.Figure:
    """
    Create plot showing battery level impact on demand
    """
    # Create battery level bins
    data['BatteryBin'] = pd.cut(data['batteryLevel'], 
                               bins=[0, 20, 40, 60, 80, 100], 
                               labels=['0-20%', '20-40%', '40-60%', '60-80%', '80-100%'])
    
    battery_demand = data.groupby('BatteryBin')['demand_score'].mean().reset_index()
    
    fig = px.bar(battery_demand, x='BatteryBin', y='demand_score',
                title='Average Demand by Initial Battery Level',
                color='demand_score',
                color_continuous_scale='viridis')
    
    fig.update_layout(
        height=400,
        xaxis_title='Initial Battery Level',
        yaxis_title='Average Demand Score',
        showlegend=False
    )
    
    return fig

def create_temperature_demand_scatter(data: pd.DataFrame) -> go.Figure:
    """
    Create scatter plot of temperature vs demand
    """
    fig = px.scatter(data, x='temperature', y='demand_score',
                    title='Temperature vs Demand Relationship',
                    trendline='lowess',
                    color='isWeekend',
                    color_discrete_map={0: '#667eea', 1: '#764ba2'},
                    labels={'isWeekend': 'Weekend'})
    
    # Update color legend
    fig.for_each_trace(
        lambda trace: trace.update(name="Weekend" if trace.name == "1" else "Weekday")
    )
    
    fig.update_layout(
        height=400,
        xaxis_title='Temperature (°C)',
        yaxis_title='Demand Score'
    )
    
    return fig

def create_3d_scatter_plot(data: pd.DataFrame) -> go.Figure:
    """
    Create 3D scatter plot for multi-dimensional analysis
    """
    fig = px.scatter_3d(data, 
                       x='chargingDuration', 
                       y='kWhDelivered', 
                       z='demand_score',
                       color='batteryLevel',
                       size='temperature',
                       title='3D Analysis: Duration vs Energy vs Demand',
                       color_continuous_scale='viridis')
    
    fig.update_layout(height=600)
    return fig

def create_comparison_radar_chart(models_data: pd.DataFrame) -> go.Figure:
    """
    Create radar chart comparing model performance
    """
    # Normalize metrics to 0-1 scale for better visualization
    normalized_data = models_data.copy()
    normalized_data['R² Score (normalized)'] = normalized_data['R² Score']
    normalized_data['RMSE (normalized)'] = 1 - (normalized_data['RMSE'] / normalized_data['RMSE'].max())
    normalized_data['MAE (normalized)'] = 1 - (normalized_data['MAE'] / normalized_data['MAE'].max())
    normalized_data['Speed (normalized)'] = 1 - (normalized_data['Training Time (s)'] / normalized_data['Training Time (s)'].max())
    
    categories = ['R² Score', 'Low RMSE', 'Low MAE', 'Speed']
    
    fig = go.Figure()
    
    colors = ['#667eea', '#764ba2', '#f093fb', '#f5576c']
    
    for i, model in enumerate(normalized_data['Model']):
        values = [
            normalized_data.iloc[i]['R² Score (normalized)'],
            normalized_data.iloc[i]['RMSE (normalized)'],
            normalized_data.iloc[i]['MAE (normalized)'],
            normalized_data.iloc[i]['Speed (normalized)']
        ]
        
        fig.add_trace(go.Scatterpolar(
            r=values + [values[0]],  # Close the shape
            theta=categories + [categories[0]],
            fill='toself',
            name=model,
            line_color=colors[i % len(colors)]
        ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1]
            )),
        showlegend=True,
        title="Model Performance Radar Chart",
        height=500
    )
    
    return fig
