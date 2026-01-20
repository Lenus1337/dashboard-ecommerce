import pandas as pd
import dash
from dash import dcc, html
import plotly.express as px

# Lendo o CSV
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, 'ecommerce_estatistica.csv')
df = pd.read_csv(csv_path)


# Remover coluna inútil
if 'Unnamed: 0' in df.columns:
    df = df.drop(columns=['Unnamed: 0'])

# Criando gráficos com Plotly
fig_hist = px.histogram(df, x='Preço', title='Distribuição de Preços')

fig_disp = px.scatter(
    df,
    x='Preço',
    y='Nota',
    title='Relação entre Preço e Nota'
)

df_barra = df['Marca'].value_counts().reset_index()
df_barra.columns = ['Marca', 'Quantidade']

fig_barra = px.bar(
    df_barra,
    x='Marca',
    y='Quantidade',
    title='Quantidade por Marca'
)


df_pizza = df['Material'].value_counts().reset_index()
df_pizza.columns = ['Material', 'Quantidade']

fig_pizza = px.pie(
    df_pizza,
    names='Material',
    values='Quantidade',
    title='Distribuição por Material'

)

fig_linha = px.line(
    df,
    x=df.index,
    y='Preço',
    title='Variação de Preço'
)

fig_calor = px.imshow(
    df.corr(numeric_only=True),
    title='Mapa de Calor de Correlação'
)

# Criando a aplicação
app = dash.Dash(__name__)

app.layout = html.Div(children=[
    html.H1('Dashboard - Ecommerce Estatística'),

    dcc.Graph(figure=fig_hist),
    dcc.Graph(figure=fig_disp),
    dcc.Graph(figure=fig_barra),
    dcc.Graph(figure=fig_pizza),
    dcc.Graph(figure=fig_linha),
    dcc.Graph(figure=fig_calor),
])

# Rodando o servidor
if __name__ == '__main__':
    app.run(debug=True)

