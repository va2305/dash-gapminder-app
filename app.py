import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
import pandas as pd

#Sample data
df = px.data.gapminder()

#Create Dash app
app = dash.Dash(__name__)

#Layout
app.layout = html.Div([
    html.H1("Gapminder Data Visualization"),
    dcc.Dropdown(
        id= 'country-dropdown',
        options=[{'label': c, 'value': c} for c in df['country'].unique()],
        value = 'India'
    ),
    dcc.Graph(id='line-plot')
])

#Callback
@app.callback(
    Output('line-plot', 'figure'),
    [Input('country-dropdown', 'value')]

)
def update_line_plot(selected_country):
    filtered_df = df[df['country'] == selected_country]
    fig = px.line(filtered_df, x='year', y='gdpPercap', title=f'GDP Per Capita Over Time for {selected_country}')
    return  fig

#Run app
if __name__ == '__main__':
    app.run(debug=True)

