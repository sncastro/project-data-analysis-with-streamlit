#%%
import pandas as pd
import streamlit as st
from sklearn import datasets
from sklearn.datasets import fetch_california_housing
import plotly.express as px

housing = fetch_california_housing()

df_california = pd.DataFrame(housing.data, columns=housing.feature_names)
df_california["MedHouseVal"] = housing.target

st.title("Análisis Interactivo de Datos - California Housing")

st.subheader("Verificación de Datos")
valores_faltantes = df_california.isnull().sum()
st.write("Valores faltantes por columna:")
st.write(valores_faltantes)

st.write("Primeras filas del Data Frame:")
st.dataframe(df_california.head())
st.write("Tipo de dato de las columnas:")
st.write(df_california.dtypes)


st.sidebar.markdown("## Filtros para el análisis")

rango_edad = st.sidebar.slider("Selecciona un rango de la edad mediana de la casa: ", min_value=(int(df_california['HouseAge'].min())), max_value= (int(df_california['HouseAge'].max())), value=(10,20))
edad_min, edad_max = rango_edad
df_california_filtrado = df_california[(df_california['HouseAge'] <= edad_max) & (df_california['HouseAge'] >= edad_min)]

mostrar_filtro_vecindario = st.sidebar.checkbox("Activar Filtro de Vecindario")

if mostrar_filtro_vecindario:
    latitud_minima = st.sidebar.number_input("Latitud Mínima:", min_value=float(df_california['Latitude'].min()), max_value=float(df_california['Latitude'].max()), value=float(df_california['Latitude'].min()), step=0.1)
    df_california_filtrado = df_california_filtrado[df_california_filtrado['Latitude'] >= latitud_minima]

st.subheader("Datos Filtrados")
st.dataframe(df_california_filtrado)

st.subheader("Resumen Descriptivo")

mediana_valor = df_california_filtrado['MedHouseVal'].median()
rango_valor = df_california_filtrado['MedHouseVal'].max() - df_california_filtrado['MedHouseVal'].min()

st.write(f"**Mediana del Valor de Vivienda:** ${mediana_valor:.2f} (cientos de miles)")
st.write(f"**Rango del Valor de Vivienda:** ${rango_valor:.2f} (cientos de miles)")

st.subheader("Visualizaciones")

fig_hist = px.histogram(
    df_california_filtrado,
    x='MedHouseVal',
    title='Distribución del Valor Mediano de Vivienda',
    labels={'MedHouseVal': 'Valor Mediano (cientos de miles)'},
    color_discrete_sequence=['#1f77b4']
)
fig_hist.update_yaxes(title_text='Cantidad de Viviendas')
st.plotly_chart(fig_hist)


fig_scatter = px.scatter(
    df_california_filtrado,
    x='MedInc',
    y='MedHouseVal',
    title='Relación entre Ingreso Mediano y Valor Mediano de Vivienda',
    labels={'MedInc': 'Ingreso Mediano', 'MedHouseVal': 'Valor Mediano (cientos de miles)'},
    color='MedHouseVal',
    color_continuous_scale='Viridis'
)
st.plotly_chart(fig_scatter)

st.write("**Distribución Geográfica**")

st.map(df_california_filtrado, latitude='Latitude', longitude='Longitude')






