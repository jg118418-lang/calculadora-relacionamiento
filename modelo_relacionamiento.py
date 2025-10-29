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
    "Baja": 1, "Media": 2, "Alta": 3,
    "Bajo": 1, "Medio": 2, "Alto": 3,
    "Poco": 1, "Ni poco ni mucho": 2, "Mucho": 3
}

# --- MODELOS DE RELACIONAMIENTO ---
modelos = {
    "Retos de innovación y Hackatones": {
        "Alineación técnico-académica": "Alta", "Tiempo de formalización": "Ni poco ni mucho", "Recursos requeridos": "Medio",
        "Probabilidad de riesgo reputacional": "Baja", "Impacto del riesgo": "Bajo", "Compatibilidad normativa": "Alta", "Protección de propiedad intelectual": "Media"
    },
    "Semillero de investigación": {
        "Alineación técnico-académica": "Alta", "Tiempo de formalización": "Poco", "Recursos requeridos": "Medio",
        "Probabilidad de riesgo reputacional": "Baja", "Impacto del riesgo": "Bajo", "Compatibilidad normativa": "Alta", "Protección de propiedad intelectual": "Media"
    },
    "Pasantías": {
        "Alineación técnico-académica": "Alta", "Tiempo de formalización": "Poco", "Recursos requeridos": "Bajo",
        "Probabilidad de riesgo reputacional": "Baja", "Impacto del riesgo": "Bajo", "Compatibilidad normativa": "Media", "Protección de propiedad intelectual": "Media"
    },
    "Estancias doctorales y posdoctorales": {
        "Alineación técnico-académica": "Alta", "Tiempo de formalización": "Ni poco ni mucho", "Recursos requeridos": "Medio",
        "Probabilidad de riesgo reputacional": "Media", "Impacto del riesgo": "Bajo", "Compatibilidad normativa": "Media", "Protección de propiedad intelectual": "Alta"
    },
    "Contratos de Innovación y Desarrollo (I+D)": {
        "Alineación técnico-académica": "Alta", "Tiempo de formalización": "Mucho", "Recursos requeridos": "Alto",
        "Probabilidad de riesgo reputacional": "Alta", "Impacto del riesgo": "Alto", "Compatibilidad normativa": "Alta", "Protección de propiedad intelectual": "Alta"
    },
    "Células de Innovación": {
        "Alineación técnico-académica": "Media", "Tiempo de formalización": "Ni poco ni mucho", "Recursos requeridos": "Medio",
        "Probabilidad de riesgo reputacional": "Media", "Impacto del riesgo": "Medio", "Compatibilidad normativa": "Media", "Protección de propiedad intelectual": "Media"
    },
    "Uso de Infraestructura y Capacidades físicas": {
        "Alineación técnico-académica": "Media", "Tiempo de formalización": "Poco", "Recursos requeridos": "Medio",
        "Probabilidad de riesgo reputacional": "Baja", "Impacto del riesgo": "Bajo", "Compatibilidad normativa": "Media", "Protección de propiedad intelectual": "Media"
    }
}

# --- FORMULARIO ---
with st.form("formulario_modelo"):
    st.subheader("📝 Responde las siguientes preguntas:")

    alineacion = st.selectbox("1. Nivel de alineación técnico-académica:", ["Baja", "Media", "Alta"])
    temporalidad = st.selectbox("2. Tiempo de formalización:", ["Poco", "Ni poco ni mucho", "Mucho"])
    recursos = st.selectbox("3. Nivel de recursos requeridos:", ["Bajo", "Medio", "Alto"])
    riesgo_prob = st.selectbox("4. Probabilidad de riesgo reputacional:", ["Baja", "Media", "Alta"])
    riesgo_impacto = st.selectbox("5. Impacto del riesgo:", ["Bajo", "Medio", "Alto"])
    normativa = st.selectbox("6. Compatibilidad normativa:", ["Baja", "Media", "Alta"])
    propiedad = st.selectbox("7. Necesidad de protección de propiedad intelectual:", ["Baja", "Media", "Alta"])

    submitted = st.form_submit_button("Calcular modelo")

# --- PROCESAMIENTO ---
if submitted:
    respuestas = {
        "Alineación técnico-académica": alineacion,
        "Tiempo de formalización": temporalidad,
        "Recursos requeridos": recursos,
        "Probabilidad de riesgo reputacional": riesgo_prob,
        "Impacto del riesgo": riesgo_impacto,
        "Compatibilidad normativa": normativa,
        "Protección de propiedad intelectual": propiedad
    }

    respuestas_val = {k: mapa_valores[v] for k, v in respuestas.items()}
    modelos_val = {m: {k: mapa_valores[v] for k, v in perfil.items()} for m, perfil in modelos.items()}

    # --- CÁLCULO DE DISTANCIAS Y AFINIDAD ---
    distancias = {}
    afinidades = {}
    max_dist = np.sqrt(len(respuestas_val) * (3 - 1) ** 2)

    for modelo, perfil in modelos_val.items():
        diff = np.sqrt(sum((respuestas_val[k] - v) ** 2 for k, v in perfil.items()))
        distancias[modelo] = diff
        afinidades[modelo] = round((1 - diff / max_dist) * 100, 1)

    mejor_modelo = min(distancias, key=distancias.get)

    # --- DESCRIPCIONES DE MODELOS ---
    descripciones = {
        "Retos de innovación y Hackatones": "Espacios colaborativos para resolver desafíos empresariales con soluciones innovadoras de alto impacto en corto tiempo.",
        "Semillero de investigación": "Iniciativas académicas orientadas a fortalecer capacidades investigativas con participación estudiantil y acompañamiento docente.",
        "Pasantías": "Experiencias formativas en entornos laborales que fortalecen habilidades prácticas y vinculan el talento joven con el sector productivo.",
        "Estancias doctorales y posdoctorales": "Procesos de colaboración científica avanzada con intercambio de conocimiento especializado y desarrollo de proyectos de investigación.",
        "Contratos de Innovación y Desarrollo (I+D)": "Alianzas estratégicas para la creación de nuevos productos, servicios o tecnologías bajo acuerdos formales y de propiedad intelectual.",
        "Células de Innovación": "Equipos multidisciplinarios que generan soluciones experimentales aplicando metodologías ágiles de innovación abierta.",
        "Uso de Infraestructura y Capacidades físicas": "Aprovechamiento compartido de laboratorios, equipos o instalaciones especializadas para proyectos académicos o empresariales."
    }

    # --- RESULTADO CON DESCRIPCIÓN DENTRO DEL RECUADRO ---
    st.markdown(f"""
        <div class="success-box">
            <b>✅ Modelo recomendado:</b> {mejor_modelo}<br>
            <i>{descripciones[mejor_modelo]}</i>
        </div>
    """, unsafe_allow_html=True)

    # --- GRAFICAR UN RADAR POR MODELO ---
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
                radialaxis=dict(
                    visible=True, range=[0, 3],
                    tickvals=[1, 2, 3],
                    ticktext=["Bajo", "Medio", "Alto"],
                    gridcolor="lightgray"
                ),
                angularaxis=dict(
                    tickfont=dict(size=12, color='black'),
                    rotation=90
                ),
                bgcolor="white"
            ),
            showlegend=False,
            title=dict(
                text=f"<b>{modelo}</b>",
                x=0.5, xanchor='center',
                font=dict(size=15, color='#333333')
            ),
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
    st.info("🔎 Cada radar muestra tu perfil comparado con el modelo respectivo. El porcentaje indica la afinidad global con cada tipo de relacionamiento.")
