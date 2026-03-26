import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px

# Load your data
df = pd.read_csv("SDG_cleaned.csv")
df['year'] = df['year'].astype(int)

# Initialize Dash app
app = Dash(__name__)
server = app.server  # Important for deployment

# Get unique countries and years
countries = sorted(df['country'].unique())
years = sorted(df['year'].unique())

app.layout = html.Div([
    html.H1("🌍 Global Development Tracker", 
            style={'textAlign': 'center', 'color': '#2E86AB', 'marginBottom': 30}),
    
    html.Div([
        html.Div([
            html.Label("Select Country:"),
            dcc.Dropdown(
                id='country-dropdown',
                options=[{'label': country, 'value': country} for country in countries],
                value='Kenya' if 'Kenya' in countries else countries[0]
            )
        ], style={'width': '48%', 'display': 'inline-block'}),
        
        html.Div([
            html.Label("Select Year:"),
            dcc.Dropdown(
                id='year-dropdown',
                options=[{'label': year, 'value': year} for year in years],
                value=years[-1]  # Latest year
            )
        ], style={'width': '48%', 'display': 'inline-block', 'float': 'right'})
    ], style={'marginBottom': 30}),
    
    dcc.Graph(id='trend-chart'),
    
    html.Div([
        html.Div([
            dcc.Graph(id='goals-chart')
        ], style={'width': '49%', 'display': 'inline-block'}),
        
        html.Div([
            dcc.Graph(id='ranking-chart')
        ], style={'width': '49%', 'display': 'inline-block', 'float': 'right'})
    ]),
    
    html.Div([
        html.H3("Country Comparison"),
        dcc.Dropdown(
            id='compare-dropdown',
            options=[{'label': country, 'value': country} for country in countries],
            multi=True,
            placeholder="Select countries to compare..."
        ),
        dcc.Graph(id='comparison-chart')
    ], style={'marginTop': 50})
])

# Callback for trend chart
@app.callback(
    Output('trend-chart', 'figure'),
    Input('country-dropdown', 'value')
)
def update_trend_chart(selected_country):
    country_data = df[df['country'] == selected_country].sort_values('year')
    
    fig = px.line(
        country_data, 
        x='year', 
        y='sdg_score',
        title=f'Development Score Trend - {selected_country}',
        markers=True
    )
    fig.update_layout(
        xaxis_title='Year',
        yaxis_title='Development Score',
        template='plotly_white'
    )
    return fig

# Callback for goals chart
@app.callback(
    Output('goals-chart', 'figure'),
    [Input('country-dropdown', 'value'),
     Input('year-dropdown', 'value')]
)
def update_goals_chart(selected_country, selected_year):
    country_year_data = df[(df['country'] == selected_country) & (df['year'] == selected_year)]
    
    if country_year_data.empty:
        return px.bar(title="No data available")
    
    row = country_year_data.iloc[0]
    goals_data = []
    
    for i in range(1, 18):
        goal_col = f'goal{i}'
        if goal_col in row and pd.notna(row[goal_col]):
            goal_names = {
                'goal1': 'No Poverty', 'goal2': 'Zero Hunger', 'goal3': 'Good Health',
                'goal4': 'Quality Education', 'goal5': 'Gender Equality', 'goal6': 'Clean Water',
                'goal7': 'Affordable Energy', 'goal8': 'Economic Growth', 'goal9': 'Industry & Innovation',
                'goal10': 'Reduced Inequality', 'goal11': 'Sustainable Cities', 'goal12': 'Responsible Consumption',
                'goal13': 'Climate Action', 'goal14': 'Life Below Water', 'goal15': 'Life on Land',
                'goal16': 'Peace & Justice', 'goal17': 'Partnerships'
            }
            goals_data.append({
                'Goal': goal_names.get(goal_col, f'Goal {i}'),
                'Score': row[goal_col]
            })
    
    if goals_data:
        goals_df = pd.DataFrame(goals_data).sort_values('Score')
        fig = px.bar(
            goals_df, 
            x='Score', 
            y='Goal', 
            orientation='h',
            title=f'SDG Goals - {selected_country} ({selected_year})',
            color='Score'
        )
        fig.update_layout(template='plotly_white', height=400)
    else:
        fig = px.bar(title="No goal data available")
    
    return fig

# Callback for rankings
@app.callback(
    Output('ranking-chart', 'figure'),
    Input('year-dropdown', 'value')
)
def update_rankings(selected_year):
    year_data = df[df['year'] == selected_year].dropna(subset=['sdg_score'])
    top_countries = year_data.nlargest(10, 'sdg_score')
    
    fig = px.bar(
        top_countries,
        y='country',
        x='sdg_score',
        orientation='h',
        title=f'Top 10 Countries - {selected_year}',
        color='sdg_score'
    )
    fig.update_layout(template='plotly_white', height=400)
    return fig

# Callback for comparison
@app.callback(
    Output('comparison-chart', 'figure'),
    Input('compare-dropdown', 'value')
)
def update_comparison(selected_countries):
    if not selected_countries:
        return px.bar(title="Select countries to compare")
    
    compare_data = df[df['country'].isin(selected_countries)]
    fig = px.line(
        compare_data,
        x='year',
        y='sdg_score',
        color='country',
        title='Country Comparison',
        markers=True
    )
    fig.update_layout(template='plotly_white')
    return fig

if __name__ == '__main__':
    app.run(debug=True)