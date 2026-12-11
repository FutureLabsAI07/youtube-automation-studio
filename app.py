import streamlit as st
from database import init_db, save_project, get_projects, delete_project

st.set_page_config(
    page_title="YouTube Automation Studio",
    page_icon="🚀",
    layout="wide"
)

init_db()

st.title("🚀 YouTube Automation Studio")

st.sidebar.title("Panel de control")

pagina = st.sidebar.radio(
    "Navegación",
    ["Inicio", "Crear vídeo", "Mis proyectos"]
)

if pagina == "Inicio":

    st.header("Panel principal")

    st.write(
        "Bienvenido a tu plataforma inteligente "
        "de creación de vídeos."
    )

    proyectos = get_projects()

    col1, col2 = st.columns(2)

    col1.metric("Proyectos totales", len(proyectos))

    col2.metric(
        "Proyectos pendientes",
        sum(p["estado"] == "Pendiente" for p in proyectos)
    )

elif pagina == "Crear vídeo":

    st.header("🎬 Crear nuevo vídeo")

    with st.form("nuevo_proyecto"):

        tema = st.text_input("Temática del vídeo")

        col1, col2 = st.columns(2)

        with col1:
            duracion = st.selectbox(
                "Duración",
                [
                    "Short (menos de 60 segundos)",
                    "5 minutos",
                    "8 minutos",
                    "10 minutos",
                    "15 minutos"
                ]
            )

        with col2:
            estilo = st.selectbox(
                "Estilo",
                [
                    "Documental",
                    "Informativo",
                    "Entretenimiento",
                    "Noticias tecnológicas"
                ]
            )

        publico = st.text_input("Público objetivo")

        guardar = st.form_submit_button("💾 Guardar proyecto")

        if guardar:
            if tema.strip():
                save_project(
                    tema.strip(),
                    duracion,
                    estilo,
                    publico
                )
                st.success("¡Proyecto guardado correctamente!")
            else:
                st.warning("Introduce una temática.")

elif pagina == "Mis proyectos":

    st.header("📂 Mis proyectos")

    proyectos = get_projects()

    if not proyectos:
        st.info("Todavía no tienes proyectos guardados.")

    for proyecto in proyectos:

        with st.expander(
            f"🎬 {proyecto['tema']}"
        ):

            st.write("**ID:**", proyecto["id"])
            st.write("**Duración:**", proyecto["duracion"])
            st.write("**Estilo:**", proyecto["estilo"])
            st.write("**Público:**", proyecto["publico"])
            st.write("**Fecha:**", proyecto["fecha"])
            st.write("**Estado:**", proyecto["estado"])

            confirmar = st.checkbox(
                "Confirmar eliminación",
                key=f"confirmar_{proyecto['id']}"
            )

            if st.button(
                "🗑️ Eliminar proyecto",
                key=f"eliminar_{proyecto['id']}",
                disabled=not confirmar
            ):
                delete_project(proyecto["id"])
                st.rerun()

st.divider()

st.caption(
    "YouTube Automation Studio | Versión 0.2.0"
)