import streamlit as st

# Configuración de la aplicación
st.set_page_config(
    page_title="YouTube Automation Studio",
    page_icon="🚀",
    layout="wide"
)

# Título
st.title("🚀 YouTube Automation Studio")

st.subheader("Tu plataforma inteligente de creación de vídeos")

st.write(
    "Investiga, planifica y produce contenido para YouTube "
    "con ayuda de la inteligencia artificial."
)

st.divider()

# Configuración del vídeo
st.header("🎬 Crear nuevo vídeo")

tema = st.text_input(
    "¿Sobre qué quieres crear tu vídeo?",
    placeholder="Ejemplo: Las 5 inteligencias artificiales más sorprendentes"
)

col1, col2 = st.columns(2)

with col1:
    duracion = st.selectbox(
        "Duración del vídeo",
        ["Short (menos de 60 segundos)", "5 minutos", "8 minutos", "10 minutos", "15 minutos"]
    )

with col2:
    estilo = st.selectbox(
        "Estilo del vídeo",
        ["Documental", "Informativo", "Entretenimiento", "Noticias tecnológicas"]
    )

publico = st.text_input(
    "Público objetivo",
    placeholder="Ejemplo: Personas interesadas en tecnología e IA"
)

if st.button("🚀 Preparar proyecto de vídeo"):
    if tema:
        st.success("¡Proyecto creado correctamente!")
        st.write("**Temática:**", tema)
        st.write("**Duración:**", duracion)
        st.write("**Estilo:**", estilo)
        st.write("**Público:**", publico)
        st.info("Próximamente: generación automática de guiones con IA.")
    else:
        st.warning("Primero introduce una temática.")

st.divider()

st.caption("YouTube Automation Studio | Open Source Project")