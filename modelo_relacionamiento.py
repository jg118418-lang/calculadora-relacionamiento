import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import numpy as np

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(
    page_title="Calculadora de Modelo de Relacionamiento",
    page_icon="🤝",
    layout="wide"
)

# --- ESTILOS PERSONALIZADOS ---
st.markdown("""
    <style>
    body { background-color: #f9f9f9; }
    .main {
        background-color: #ffffff;
        border-radius: 15px;
        padding: 2rem;
        box-shadow: 0px 0px 15px rgba(0,0,0,0.08);
    }
    h1, h2, h3, h4 {
        color: #333333;
        font-family: "Arial", sans-serif;
        text-align: center;
    }
    .stButton>button {
        background-color: #EB5B25;
        color: white;
        border-radius: 8px;
        font-weight: bold;
        height: 3em;
        width: 100%;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #D94E1F;
    }
    .success-box {
        background-color: #E8F5E9;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        border-left: 5px solid #34A853;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# --- LOGO Y TÍTULO ---
st.image("connect_logo.png", width=300)
st.title("🤝 Calculadora de Modelo de Relacionamiento Universidad - Empresa")
st.markdown("""
Esta herramienta te ayuda a identificar el **modelo de relacionamiento más adecuado**
según tus respuestas.  
Selecciona la opción que más se acerque a tu situación en cada pregunta.
""")

# --- MAPEOS NUMÉRICOS ---
mapa_valores = {
    "Bajo": 1, "Medio": 2, "Alto": 3,
    "Puntual (menos de 6 meses)": 1,
    "Mediano plazo (6 - 24 meses)": 3,
    "Permanente (más de 24 meses)": 5,
    "Inmediato": 1, "Desarrollo": 3, "Largo plazo": 5,
    "No": 1, "Parcialmente": 3, "Si": 5,
    "Depende parcialmente": 3, "Depende totalmente": 5,
    "Puede": 2
}

# --- MODELOS DE RELACIONAMIENTO ---
modelos = {
    "Retos de innovación y Hackatones": {
        "Complejidad técnica": 2, "Estrategia": "Medio", "Experticia": 2,
        "Continuidad": "Puntual (menos de 6 meses)", "Horizonte de resultados": 1, "Desarrollo prolongado": "No",
        "Propiedad intelectual": 1, "Confidencialidad": "No",
        "Recursos": 2, "Aporte de recursos": "Puede",
        "Probabilidad de fracaso": 3, "Impacto del fallo": "Bajo",
        "Trayectoria": 1, "Aprendizajes previos": "No"
    },
    "Semillero de investigación": {
        "Complejidad técnica": 3, "Estrategia": "Medio", "Experticia": 3,
        "Continuidad": "Mediano plazo (6 - 24 meses)", "Horizonte de resultados": 3, "Desarrollo prolongado": "Si",
        "Propiedad intelectual": 3, "Confidencialidad": "Parcialmente",
        "Recursos": 3, "Aporte de recursos": "Depende parcialmente",
        "Probabilidad de fracaso": 3, "Impacto del fallo": "Medio",
        "Trayectoria": 3, "Aprendizajes previos": "Parcialmente"
    },
    "Pasantías": {
        "Complejidad técnica": 2, "Estrategia": "Medio", "Experticia": 2,
        "Continuidad": "Puntual (menos de 6 meses)", "Horizonte de resultados": 1, "Desarrollo prolongado": "Parcialmente",
        "Propiedad intelectual": 2, "Confidencialidad": "Parcialmente",
        "Recursos": 2, "Aporte de recursos": "Puede",
        "Probabilidad de fracaso": 2, "Impacto del fallo": "Bajo",
        "Trayectoria": 3, "Aprendizajes previos": "Parcialmente"
    },
    "Estancias doctorales y posdoctorales": {
        "Complejidad técnica": 5, "Estrategia": "Alto", "Experticia": 5,
        "Continuidad": "Permanente (más de 24 meses)", "Horizonte de resultados": 5, "Desarrollo prolongado": "Si",
        "Propiedad intelectual": 5, "Confidencialidad": "Si",
        "Recursos": 5, "Aporte de recursos": "Depende totalmente",
        "Probabilidad de fracaso": 3, "Impacto del fallo": "Medio",
        "Trayectoria": 4, "Aprendizajes previos": "Si"
    },
    "Contratos de Innovación y Desarrollo (I+D)": {
        "Complejidad técnica": 5, "Estrategia": "Alto", "Experticia": 5,
        "Continuidad": "Permanente (más de 24 meses)", "Horizonte de resultados": 5, "Desarrollo prolongado": "Si",
        "Propiedad intelectual": 5, "Confidencialidad": "Si",
        "Recursos": 5, "Aporte de recursos": "Depende parcialmente",
        "Probabilidad de fracaso": 4, "Impacto del fallo": "Alto",
        "Trayectoria": 5, "Aprendizajes previos": "Si"
    },
    "Células de Innovación": {
        "Complejidad técnica": 3, "Estrategia": "Medio", "Experticia": 3,
        "Continuidad": "Mediano plazo (6 - 24 meses)", "Horizonte de resultados": 3, "Desarrollo prolongado": "Parcialmente",
        "Propiedad intelectual": 3, "Confidencialidad": "Parcialmente",
        "Recursos": 3, "Aporte de recursos": "Depende parcialmente",
        "Probabilidad de fracaso": 3, "Impacto del fallo": "Medio",
        "Trayectoria": 3, "Aprendizajes previos": "Si"
    },
    "Uso de Infraestructura y Capacidades físicas": {
        "Complejidad técnica": 2, "Estrategia": "Bajo", "Experticia": 2,
        "Continuidad": "Puntual (menos de 6 meses)", "Horizonte de resultados": 1, "Desarrollo prolongado": "No",
        "Propiedad intelectual": 2, "Confidencialidad": "No",
        "Recursos": 4, "Aporte de recursos": "Depende totalmente",
        "Probabilidad de fracaso": 2, "Impacto del fallo": "Bajo",
        "Trayectoria": 2, "Aprendizajes previos": "No"
    }
}

# --- FORMULARIO ---
with st.form("formulario_modelo"):
    st.subheader("📝 Responde las siguientes preguntas:")

    respuestas = {}
    respuestas["Complejidad técnica"] = st.slider("1️⃣ ¿Qué nivel de complejidad técnica tiene la necesidad? (1=Bajo, 5=Alto)", 1, 5, 3)
    respuestas["Estrategia"] = st.selectbox("2️⃣ ¿Qué tan estratégico es este reto para tu empresa?", ["Bajo", "Medio", "Alto"])
    respuestas["Experticia"] = st.slider("3️⃣ ¿Qué nivel de experticia considera necesario? (1=Generalista, 5=Experto académico o científico)", 1, 5, 3)
    respuestas["Continuidad"] = st.selectbox("4️⃣ ¿Qué nivel de continuidad necesita el proyecto?", 
        ["Puntual (menos de 6 meses)", "Mediano plazo (6 - 24 meses)", "Permanente (más de 24 meses)"])
    respuestas["Horizonte de resultados"] = st.slider("5️⃣ ¿En qué horizonte de tiempo espera obtener resultados? (1=Inmediato, 5=Largo plazo)", 1, 5, 3)
    respuestas["Desarrollo prolongado"] = st.selectbox("6️⃣ ¿El reto permite un desarrollo prolongado con investigación y validación?", ["No", "Parcialmente", "Si"])
    respuestas["Propiedad intelectual"] = st.slider("7️⃣ ¿Qué tan importante es salvaguardar los desarrollos derivados? (1=Poco importante, 5=Muy importante)", 1, 5, 3)
    respuestas["Confidencialidad"] = st.selectbox("8️⃣ ¿Requiere acuerdos de confidencialidad o propiedad intelectual?", ["No", "Parcialmente", "Si"])
    respuestas["Recursos"] = st.slider("9️⃣ ¿Qué nivel de insumos considera indispensables? (1=Bajo, 5=Alto)", 1, 5, 3)
    respuestas["Aporte de recursos"] = st.selectbox("🔟 ¿La empresa puede aportar los recursos necesarios?", ["Puede", "Depende parcialmente", "Depende totalmente"])
    respuestas["Probabilidad de fracaso"] = st.slider("1️⃣1️⃣ ¿Qué probabilidad existe de no alcanzar los resultados? (1=Muy baja, 5=Muy alta)", 1, 5, 3)
    respuestas["Impacto del fallo"] = st.selectbox("1️⃣2️⃣ En caso de fallar, ¿qué impacto tendría?", ["Bajo", "Medio", "Alto"])
    respuestas["Trayectoria"] = st.slider("1️⃣3️⃣ ¿Qué nivel de trayectoria tiene su empresa en proyectos con universidades? (1=Ninguna, 5=Amplia trayectoria)", 1, 5, 3)
    respuestas["Aprendizajes previos"] = st.selectbox("1️⃣4️⃣ ¿Existen aprendizajes o referencias previas?", ["No", "Parcialmente", "Si"])

    submitted = st.form_submit_button("Calcular modelo")

# --- PROCESAMIENTO ---
if submitted:
    respuestas_val = {k: mapa_valores.get(v, v) for k, v in respuestas.items()}
    modelos_val = {m: {k: mapa_valores.get(v, v) for k, v in perfil.items()} for m, perfil in modelos.items()}

    # --- CÁLCULO DE DISTANCIAS Y AFINIDAD ---
    distancias = {}
    afinidades = {}
    max_dist = np.sqrt(len(respuestas_val) * (5 - 1) ** 2)

    for modelo, perfil in modelos_val.items():
        diff = np.sqrt(sum((respuestas_val[k] - v) ** 2 for k, v in perfil.items()))
        distancias[modelo] = diff
        afinidades[modelo] = round((1 - diff / max_dist) * 100, 1)

    mejor_modelo = min(distancias, key=distancias.get)

    # --- DESCRIPCIONES DE LOS MODELOS ---
    descripciones = {
        "Retos de innovación y Hackatones": "Espacios colaborativos donde equipos interdisciplinarios desarrollan soluciones creativas y prototipos funcionales frente a retos empresariales o sociales. Fomentan la co-creación, la experimentación rápida y la conexión entre academia, empresa y comunidad.",
        "Semillero de investigación": "Grupos de formación integrados por estudiantes y docentes enfocados en desarrollar capacidades investigativas y proyectos académicos que trascienden el aula, fortaleciendo la cultura de innovación.",
        "Pasantías": "Experiencias formativas en entornos laborales reales donde los estudiantes aplican sus conocimientos y fortalecen habilidades técnicas y profesionales mientras aportan a los objetivos de la organización.",
        "Estancias doctorales y posdoctorales": "Etapas avanzadas de formación investigativa en las que el investigador desarrolla un proyecto autónomo vinculado a una organización que brinda condiciones óptimas para su ejecución y transferencia de resultados.",
        "Contratos de Innovación y Desarrollo (I+D)": "Acuerdos formales entre universidades, empresas y el Estado para desarrollar proyectos de investigación aplicada o innovación tecnológica, compartiendo riesgos, recursos y beneficios.",
        "Células de Innovación": "Equipos interdisciplinarios conformados por estudiantes, docentes y representantes empresariales que co-crean soluciones a retos reales en periodos cortos, usando metodologías ágiles y prototipado.",
        "Uso de Infraestructura y Capacidades físicas": "Acceso temporal o colaborativo de empresas a laboratorios, equipos y recursos universitarios para validación, experimentación o formación, fomentando la transferencia tecnológica."
    }

    # --- RESULTADO ---
    st.markdown(f"""
        <div class="success-box">
            <b>✅ Modelo recomendado:</b> {mejor_modelo}<br>
            <i>{descripciones[mejor_modelo]}</i>
        </div>
    """, unsafe_allow_html=True)

    # --- RADAR CHART ---
    categorias = list(respuestas_val.keys())
    cols = st.columns(2)
    i = 0

    for modelo, perfil in modelos_val.items():
        fig = go.Figure()

        fig.add_trace(go.Scatterpolar(
            r=list(perfil.values()) + [list(perfil.values())[0]],
            theta=categorias + [categorias[0]],
            fill='toself',
            name=modelo,
            line=dict(color='rgba(235,91,37,0.6)', width=2),
            fillcolor='rgba(235,91,37,0.2)'
        ))

        fig.add_trace(go.Scatterpolar(
            r=list(respuestas_val.values()) + [list(respuestas_val.values())[0]],
            theta=categorias + [categorias[0]],
            fill='toself',
            name='Tus respuestas',
            line=dict(color='rgba(63,81,181,1)', width=3),
            fillcolor='rgba(63,81,181,0.4)'
        ))

        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 5],
                    tickvals=[1, 2, 3, 4, 5],
                    ticktext=["1", "2", "3", "4", "5"],
                    gridcolor="lightgray"
                ),
                angularaxis=dict(tickfont=dict(size=12, color='black')),
                bgcolor="white"
            ),
            showlegend=False,
            title=dict(text=f"<b>{modelo}</b>", x=0.5, font=dict(size=15, color='#333333')),
            margin=dict(l=40, r=40, t=80, b=50),
            height=400
        )

        cols[i % 2].plotly_chart(fig, use_container_width=True)
        cols[i % 2].markdown(
            f"<center><b>🔹 Afinidad: {afinidades[modelo]}%</b></center>",
            unsafe_allow_html=True
        )
        i += 1

    st.markdown("---")
    st.info("🔎 Cada radar muestra tu perfil (azul) comparado con el modelo respectivo (naranja). El porcentaje indica la afinidad global con cada tipo de relacionamiento.")
