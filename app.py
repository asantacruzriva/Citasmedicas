import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de página de Streamlit
st.set_page_config(page_title="Dashboard Hospital", layout="wide")

# Título Principal de la Interfaz Web
st.title('Hospital de Lima Norte - Dashboard de Gestión de Citas Médicas')
st.markdown("Analítica de datos interactiva para optimización y toma de decisiones.")
st.markdown("---")

# Cargar los datos de manera interna optimizada
@st.cache_data
def cargar_datos():
    df = pd.read_csv('citas_medicas.csv')
    df['fecha'] = pd.to_datetime(df['fecha'])
    df['mes'] = df['fecha'].dt.month
    return df

df = cargar_datos()

# Diseño de dos columnas para los primeros indicadores gráficos
col1, col2 = st.columns(2)

with col1:
    st.subheader('📊 Citas por Especialidad')
    df_esp = df['especialidad'].value_counts().reset_index()
    df_esp.columns = ['Especialidad', 'Cantidad']
    
    fig1 = px.bar(
        df_esp, 
        x='Especialidad', 
        y='Cantidad', 
        color='Especialidad',
        text_auto=True,
        template="plotly_white"
    )
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader('🎯 Estado de las Citas')
    fig2 = px.pie(
        df, 
        names='estado', 
        hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# Gráfico de Línea Temporal en la sección inferior
st.subheader('📈 Tendencia Histórica: Citas por Mes')
citas_mes = df.groupby('mes').size().reset_index(name='Cantidad de Citas')
citas_mes.columns = ['Mes', 'Cantidad de Citas']

fig3 = px.line(
    citas_mes, 
    x='Mes', 
    y='Cantidad de Citas', 
    markers=True,
    labels={'Mes': 'Número de Mes (1-12)'},
    template="plotly_white"
)
st.plotly_chart(fig3, use_container_width=True)
