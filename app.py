import streamlit as st
from database import (
    init_db,
    update_database,
    save_project,
    get_projects,
    delete_project,
    save_script,
    get_script
)
from ai_engine import generate_script

st.set_page_config(
    page_title="YouTube Automation Studio",
    page_icon="🚀",
    layout="wide"
)

init_db()
update_database()

st.title("🚀 YouTube Automation Studio")

st.sidebar.title("Panel de control")

pagina = st.sidebar.radio(
    "Navegación",
    ["Inicio", "Crear vídeo", "Mis proyectos"]
)

if pagina == "Inicio":

    st.header("Panel principal")

    st.write("Tu plataforma inteligente de creación de vídeos.")

    proyectos = get_projects()

    col1, col2, col3 = st.columns(3)

    col1.metric("Proyectos totales", len(proyectos))

    col2.metric(
        "Pendientes",
        sum(p["estado"] == "Pendiente" for p in proyectos)
    )

    col3.metric(
        "Guiones generados",
        sum(p["estado"] == "Guion generado" for p in proyectos)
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

        pid = proyecto["id"]

        with st.expander(f"🎬 {proyecto['tema']}"):

            st.write("**ID:**", pid)
            st.write("**Duración:**", proyecto["duracion"])
            st.write("**Estilo:**", proyecto["estilo"])
            st.write("**Público:**", proyecto["publico"])
            st.write("**Fecha:**", proyecto["fecha"])
            st.write("**Estado:**", proyecto["estado"])

            st.divider()

            st.subheader("🤖 Generador de guiones")

            if st.button(
                "Generar guion con IA",
                key=f"generar_{pid}"
            ):

                with st.spinner("Generando guion..."):

                    resultado = generate_script(
                        proyecto["tema"],
                        proyecto["duracion"],
                        proyecto["estilo"],
                        proyecto["publico"]
                    )

                if resultado["success"] and resultado["script"].strip():

                    save_script(pid, resultado["script"])
                    st.rerun()

                else:
                    st.error(
                        resultado.get("error", "El modelo no ha generado texto.")
                    )

            guion = get_script(pid)

            if guion:

                st.subheader("📝 Guion generado")

                st.text_area(
                    "Contenido del guion",
                    value=guion,
                    height=400,
                    disabled=True,
                    key=f"guion_{pid}"
                )

                st.download_button(
                    "⬇️ Descargar guion",
                    data=guion,
                    file_name=f"guion_{pid}.txt",
                    mime="text/plain",
                    key=f"descargar_{pid}"
                )

            st.divider()

            confirmar = st.checkbox(
                "Confirmar eliminación",
                key=f"confirmar_{pid}"
            )

            if st.button(
                "🗑️ Eliminar proyecto",
                key=f"eliminar_{pid}",
                disabled=not confirmar
            ):
                delete_project(pid)
                st.rerun()

st.divider()

st.caption("YouTube Automation Studio | Versión 0.3.0")