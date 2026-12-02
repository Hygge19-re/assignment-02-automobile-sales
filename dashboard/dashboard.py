#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 22 03:10:38 2026

@author: cynthia
"""
import pandas as pd
import plotly.express as px
import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output

df = pd.read_csv('automobile-sales.csv')

app = dash.Dash(__name__)

app.layout = html.Div(children=[
    html.H1('Automobile Sales Statistics Dashboard', 
            style={'textAlign': 'center', 'color': '#503D36', 'font-size': 24}),
    
    html.Div([
        html.Label("Select Statistics:"),
        dcc.Dropdown(
            id='dropdown-statistics',
            options=[
                {'label': 'Yearly Statistics', 'value': 'Yearly Statistics'},
                {'label': 'Recession Period Statistics', 'value': 'Recession Period Statistics'}
            ],
            value='Yearly Statistics',
            placeholder='Select a report type',
            style={'width': '80%', 'padding': '3px', 'font-size': '20px', 'text-align-last': 'center'}
        )
    ]),
    
    html.Div([
        html.Label("Select Year:"),
        dcc.Dropdown(
            id='select-year',
            options=[{'label': i, 'value': i} for i in sorted(df['Year'].unique())],
            value=2020,
            placeholder='Select a year',
            style={'width': '80%', 'padding': '3px', 'font-size': '20px', 'text-align-last': 'center'}
        )
    ]),
    
    html.Div([
        dcc.Graph(id='graph1'),
        dcc.Graph(id='graph2'),
        dcc.Graph(id='graph3'),
        dcc.Graph(id='graph4')
    ], id='output-container', className='chart-grid', style={'display': 'flex', 'flex-wrap': 'wrap'})
])

@app.callback(
    Output(component_id='select-year', component_property='disabled'),
    Input(component_id='dropdown-statistics', component_property='value')
)
def update_input_container(selected_statistics):
    if selected_statistics == 'Yearly Statistics':
        return False
    else:
        return True

@app.callback(
    [Output(component_id='graph1', component_property='figure'),
     Output(component_id='graph2', component_property='figure'),
     Output(component_id='graph3', component_property='figure'),
     Output(component_id='graph4', component_property='figure')],
    [Input(component_id='dropdown-statistics', component_property='value'),
     Input(component_id='select-year', component_property='value')]
)
def update_output_container(selected_statistics, input_year):
    if selected_statistics == 'Recession Period Statistics':
        recession_data = df[df['Recession'] == 1]
        
        yearly_rec = recession_data.groupby('Year')['Automobile_Sales'].mean().reset_index()
        R_chart1 = px.line(yearly_rec, x='Year', y='Automobile_Sales', title='Average Automobile Sales during Recession')
        
        average_sales = recession_data.groupby('Vehicle_Type')['Automobile_Sales'].mean().reset_index()
        R_chart2 = px.bar(average_sales, x='Vehicle_Type', y='Automobile_Sales', title='Average Sales by Vehicle Type (Recession)')
        
        exp_rec = recession_data.groupby('Vehicle_Type')['Advertising_Expenditure'].sum().reset_index()
        R_chart3 = px.pie(exp_rec, values='Advertising_Expenditure', names='Vehicle_Type', title='Advertising Expenditure Share by Vehicle Type')
        
        R_chart4 = px.scatter(recession_data, x='unemployment_rate', y='Automobile_Sales', color='Vehicle_Type', title='Effect of Unemployment Rate on Sales')
        
        return R_chart1, R_chart2, R_chart3, R_chart4

    elif selected_statistics == 'Yearly Statistics' and input_year is not None:
        yearly_data = df[df['Year'] == int(input_year)]
        
        monthly_sales = yearly_data.groupby('Month')['Automobile_Sales'].sum().reset_index()
        Y_chart1 = px.line(monthly_sales, x='Month', y='Automobile_Sales', title=f'Automobile Sales by Month for Year {input_year}')
        
        total_yearly = yearly_data.groupby('Vehicle_Type')['Automobile_Sales'].sum().reset_index()
        Y_chart2 = px.bar(total_yearly, x='Vehicle_Type', y='Automobile_Sales', title='Total Yearly Sales by Vehicle Type')
        
        exp_year = yearly_data.groupby('Vehicle_Type')['Advertising_Expenditure'].sum().reset_index()
        Y_chart3 = px.pie(exp_year, values='Advertising_Expenditure', names='Vehicle_Type', title=f'Advertising Expenditure by Vehicle Type in {input_year}')
        
        Y_chart4 = px.bar(yearly_data, x='Month', y='Automobile_Sales', title=f'Monthly Sales for Year {input_year}')
        
        return Y_chart1, Y_chart2, Y_chart3, Y_chart4
        
    return px.line(), px.line(), px.line(), px.line()

if __name__ == '__main__':
    app.run(debug=True, port=8057)
