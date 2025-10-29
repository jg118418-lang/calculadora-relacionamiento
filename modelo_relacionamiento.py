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
    .info-box {
        background-color: #F1F8FF;
        padding: 1.5rem;
        border-radius: 8px;
        border-left: 5px solid #1E88E5;
        margin-bottom: 1.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# --- LOGO Y TÍTULO ---
st.image("connect_logo.png", width=300)
st.title("🤝 Calculadora de Modelo de Relacionamiento Universidad - Empresa")

st.markdown("""
Esta herramienta tiene como propósito **ayudarle a identificar el modelo de relacionamiento más adecuado entre su empresa y la universidad**, 
según las características de su necesidad o proyecto.  

A continuación, se le presentarán una serie de **preguntas guía** relacionadas con:  
- La **naturaleza del reto o necesidad** que desea abordar mediante la colaboración.  
- El **nivel de complejidad técnica y estratégica** del proyecto.  
- La **disponibilidad de recursos y capacidades** por parte de su organización.  
- El **grado de experiencia y continuidad** que espera mantener en el tiempo.  

Con base en sus respuestas, el sistema calculará automáticamente **el modelo de relacionamiento con mayor afinidad**, brindándole una orientación inicial 
sobre el tipo de colaboración que podría resultar más efectiva.  

👉 **Responda con la mayor sinceridad posible**, seleccionando las opciones que mejor representen su situación actual.  
No existen respuestas correctas o incorrectas: el objetivo es **reflejar de manera precisa las condiciones de su empresa** 
para obtener una recomendación útil y ajustada a la realidad.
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
        "Retos de innovación y Hackatones": "Espacios colaborativos donde equipos interdisciplinarios desarrollan soluciones creativas y prototipos funcionales frente a retos empresariales o sociales.",
        "Semillero de investigación": "Grupos de formación e investigación conformados por estudiantes y docentes que desarrollan capacidades investigativas y fomentan la cultura de innovación.",
        "Pasantías": "Experiencias formativas donde estudiantes aplican sus conocimientos y fortalecen habilidades técnicas y profesionales mientras aportan a los objetivos de la organización.",
        "Estancias doctorales y posdoctorales": "Proyectos avanzados de investigación desarrollados por doctores o posdoctores vinculados con empresas para generar transferencia de conocimiento.",
        "Contratos de Innovación y Desarrollo (I+D)": "Acuerdos formales entre universidades y empresas para desarrollar proyectos de innovación tecnológica, compartiendo riesgos y beneficios.",
        "Células de Innovación": "Equipos interdisciplinarios que co-crean soluciones a retos reales mediante metodologías ágiles y prototipado.",
        "Uso de Infraestructura y Capacidades físicas": "Acceso colaborativo de empresas a laboratorios y recursos universitarios para validación o experimentación."
    }

    # --- RESULTADO ---
    st.markdown(f"""
        <div class="success-box">
            <b>✅ Modelo recomendado:</b> {mejor_modelo}<br>
            <i>{descripciones[mejor_modelo]}</i>
        </div>
    """, unsafe_allow_html=True)

    # --- INTERPRETACIÓN DE RESULTADOS ---
    st.markdown("""
    <div class="info-box">
    <h3>📊 Interpretación de los resultados</h3>
    <p>
    A continuación podrá visualizar <b>gráficos comparativos tipo radar</b> que muestran 
    qué tan alineadas están las características de su empresa con cada modelo de relacionamiento 
    disponible entre universidad y empresa.
    </p>

    <ul>
    <li><b>Ejes del radar:</b> criterios evaluados (complejidad técnica, nivel estratégico, recursos, etc.).</li>
    <li><b>Color azul:</b> perfil actual de su empresa.</li>
    <li><b>Color naranja:</b> perfil típico del modelo.</li>
    <li><b>Porcentaje de afinidad:</b> indica el nivel de coincidencia global (100 % = coincidencia total).</li>
    </ul>

    <p>
    Entre mayor sea el porcentaje, más alineado está su perfil con el modelo de relacionamiento sugerido.
    </p>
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
