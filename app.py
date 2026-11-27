import streamlit as st
import pandas as pd
from pathlib import Path
import html
st.set_page_config(
   page_title="Reinicia | Vuelve a empezar",
   page_icon="🟠",
   layout="wide",
   initial_sidebar_state="expanded"
)
st.title("Reinicia")
st.write("Vuelve a empezar.")
 


# ==================================================
# CONFIGURACIÓN
# ==================================================

st.set_page_config(
    page_title="Reinicia | Vuelve a empezar",
    page_icon="🏀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# DISEÑO VISUAL CSS
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --azul: #252D91;
    --turquesa: #258F91;
    --rojo: #922222;
    --oliva: #858B26;
    --fondo: #F8F9F6;
    --texto: #30345F;
}

.stApp {
    background-color: var(--fondo);
    color: var(--texto);
    font-family: 'Poppins', sans-serif;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
}

h1, h2 {
    color: var(--azul);
    font-family: 'Playfair Display', serif;
}

section[data-testid="stSidebar"] {
    background: white;
}

.brand {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 40px;
}

.brand-icon {
    border: 4px solid var(--turquesa);
    border-radius: 50%;
    width: 58px;
    height: 58px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 30px;
}

.brand-name {
    color: var(--azul);
    font-size: 24px;
    font-weight: 600;
    letter-spacing: 3px;
}

.brand-subtitle {
    color: var(--turquesa);
    font-size: 10px;
    letter-spacing: 3px;
}

.eyebrow {
    color: var(--rojo);
    font-size: 12px;
    letter-spacing: 2px;
    margin-bottom: 16px;
}

.hero-title {
    font-family: 'Playfair Display', serif;
    color: var(--azul);
    font-size: 38px;
    line-height: 1.2;
    font-weight: 700;
}

.hero-description {
    color: var(--texto);
    line-height: 1.8;
    margin-top: 20px;
}

.color-lines {
    display: flex;
    gap: 10px;
    margin-top: 25px;
}

.color-line {
    width: 43px;
    height: 6px;
    border-radius: 10px;
}

.menu-card {
    background: white;
    padding: 25px;
    border-radius: 24px;
    box-shadow: 0 8px 30px #252D9110;
    margin-bottom: 15px;
}

.menu-caption {
    color: #62678E;
    font-size: 14px;
    margin-bottom: 20px;
}

div.stButton > button {
    width: 100%;
    min-height: 56px;
    border-radius: 16px;
    border: none;
    color: white;
    font-family: 'Poppins', sans-serif;
    font-weight: 600;
    transition: 0.2s;
}

div.stButton > button:hover {
    filter: brightness(1.1);
    color: white;
    transform: translateY(-2px);
}

div.stButton > button[kind="primary"] {
    background-color: var(--turquesa);
}

div.stButton > button[kind="secondary"] {
    background-color: var(--azul);
}

.action-card {
    background: white;
    border: 1px solid #E7E8E3;
    border-radius: 18px;
    padding: 22px;
    margin-bottom: 15px;
}

.action-card h3 {
    color: var(--azul);
    font-family: 'Poppins', sans-serif;
    font-size: 18px;
}

.action-card p {
    color: #515575;
    font-size: 14px;
    line-height: 1.8;
}

.emotion-tag {
    display: inline-block;
    background: #F0F0DB;
    color: #686D20;
    border-radius: 20px;
    padding: 5px 12px;
    font-size: 12px;
    margin: 5px 0 12px;
}

.section-label {
    color: var(--rojo);
    font-size: 12px;
    letter-spacing: 2px;
    font-weight: 600;
}

div[data-testid="stMetric"] {
    background: white;
    border-radius: 14px;
    padding: 15px;
    border: 1px solid #E7E8E3;
}

hr {
    border-color: #E7E8E3;
}

@media (max-width: 768px) {
    .hero-title {
        font-size: 29px;
    }
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# CARGAR BASE DE DATOS CSV
# ==================================================

@st.cache_data
def cargar_datos():
    archivos = [
        Path("datos.csv"),
        Path("datos.scv"),
        Path("data/datos.csv"),
        Path("data/datos.scv")
    ]

    archivo = next(
        (a for a in archivos if a.exists()),
        None
    )

    if archivo is None:
        return pd.DataFrame(), None

    for encoding in ["utf-8-sig", "latin-1"]:
        try:
            df = pd.read_csv(archivo, encoding=encoding)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise ValueError("No se pudo leer la codificación del archivo.")

    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
    )

    for columna in df.select_dtypes(include="object").columns:
        df[columna] = df[columna].apply(
            lambda x: x.strip() if isinstance(x, str) else x
        )

    return df, str(archivo)


try:
    df, archivo_cargado = cargar_datos()
except Exception as error:
    st.error(f"Error al cargar el CSV: {error}")
    df, archivo_cargado = pd.DataFrame(), None


# ==================================================
# ENCABEZADO
# ==================================================

st.markdown("""
<div class="brand">
    <div class="brand-icon">🏀</div>
    <div>
        <div class="brand-name">REINICIA</div>
        <div class="brand-subtitle">VUELVE A EMPEZAR</div>
    </div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# BARRA LATERAL Y FILTROS
# ==================================================

with st.sidebar:
    st.markdown("## 🏀 REINICIA")
    st.caption("Vuelve a empezar")
    st.divider()

    st.subheader("Encuentra tu consejo")
    st.write("Filtra por deporte y emoción.")

    if not df.empty:

        if "deporte" in df.columns:
            lista_deportes = sorted(
                df["deporte"].dropna().astype(str).unique()
            )
            deporte = st.selectbox(
                "🏅 Deporte",
                ["Todos"] + lista_deportes
            )
        else:
            deporte = "Todos"

        if "emocion" in df.columns:
            lista_emociones = sorted(
                df["emocion"].dropna().astype(str).unique()
            )
            emocion = st.selectbox(
                "💭 Emoción",
                ["Todas"] + lista_emociones
            )
        else:
            emocion = "Todas"

        if "situacion" in df.columns:
            lista_situaciones = sorted(
                df["situacion"].dropna().astype(str).unique()
            )
            situacion = st.selectbox(
                "🎯 Situación",
                ["Todas"] + lista_situaciones
            )
        else:
            situacion = "Todas"

        if st.button("🔄 Restablecer filtros"):
            st.session_state["reiniciar_filtros"] = True
            st.rerun()

    else:
        st.warning(
            "No se encontró datos.csv. "
            "Coloca el archivo en la misma carpeta que app.py."
        )
        deporte = "Todos"
        emocion = "Todas"
        situacion = "Todas"


# ==================================================
# APLICAR FILTROS
# ==================================================

filtrado = df.copy()

if not filtrado.empty:

    if deporte != "Todos" and "deporte" in filtrado.columns:
        filtrado = filtrado[
            filtrado["deporte"].astype(str) == deporte
        ]

    if emocion != "Todas" and "emocion" in filtrado.columns:
        filtrado = filtrado[
            filtrado["emocion"].astype(str) == emocion
        ]

    if situacion != "Todas" and "situacion" in filtrado.columns:
        filtrado = filtrado[
            filtrado["situacion"].astype(str) == situacion
        ]


# ==================================================
# PANTALLA PRINCIPAL
# ==================================================

col_izquierda, col_derecha = st.columns(
    [1.1, 1],
    gap="large"
)

with col_izquierda:
    st.markdown("""
    <div class="eyebrow">TU SIGUIENTE JUGADA EMPIEZA AQUÍ</div>

    <div class="hero-title">
        La frustración también es parte del juego
    </div>

    <div class="hero-description">
        Respira, reconoce lo que sientes y vuelve a intentarlo.
        Cada error es una oportunidad para aprender, mejorar
        y confiar en tu proceso.
    </div>

    <div class="color-lines">
        <div class="color-line" style="background:#922222;"></div>
        <div class="color-line" style="background:#858B26;"></div>
        <div class="color-line" style="background:#258F91;"></div>
        <div class="color-line" style="background:#252D91;"></div>
    </div>
    """, unsafe_allow_html=True)

with col_derecha:
    st.markdown("""
    <div class="menu-card">
        <div class="menu-caption">
            Elige cómo quieres empezar
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("〰️  Respira  ↗", type="primary"):
        st.session_state["seccion"] = "respira"

    if st.button("♡  Reconoce lo que sientes", type="secondary"):
        st.session_state["seccion"] = "emociones"

    if st.button("🏆  Vuelve al juego"):
        st.session_state["seccion"] = "juego"


# ==================================================
# SECCIONES INTERACTIVAS
# ==================================================

seccion = st.session_state.get("seccion", "")

if seccion:
    st.divider()

    if seccion == "respira":
        st.header("🌬️ Respira y recupera la calma")

        a, b, c = st.columns(3)

        with a:
            st.markdown("""
            <div class="action-card">
                <h3>1. Inhala</h3>
                <p>Respira lentamente por la nariz durante cuatro segundos.</p>
            </div>
            """, unsafe_allow_html=True)

        with b:
            st.markdown("""
            <div class="action-card">
                <h3>2. Haz una pausa</h3>
                <p>Mantén una respiración cómoda sin forzar el aire.</p>
            </div>
            """, unsafe_allow_html=True)

        with c:
            st.markdown("""
            <div class="action-card">
                <h3>3. Exhala</h3>
                <p>Suelta el aire lentamente y vuelve a concentrarte.</p>
            </div>
            """, unsafe_allow_html=True)

        st.info("Repite varias veces a un ritmo cómodo.")

    elif seccion == "emociones":
        st.header("❤️ Reconoce lo que sientes")

        sentimiento = st.selectbox(
            "¿Qué emoción estás sintiendo?",
            [
                "Frustración",
                "Ansiedad",
                "Enojo",
                "Inseguridad",
                "Nervios",
                "Decepción",
                "Culpa",
                "Irritación"
            ]
        )

        mensajes = {
            "Frustración": "Acepta lo que sientes y concéntrate en tu siguiente oportunidad.",
            "Ansiedad": "Respira con calma y enfócate en una acción que puedas controlar.",
            "Enojo": "Haz una pausa y expresa lo que sientes con respeto.",
            "Inseguridad": "Recuerda lo que has practicado. Un error no define tu capacidad.",
            "Nervios": "Utiliza tu rutina habitual y concéntrate en el presente.",
            "Decepción": "Aprende de la experiencia sin juzgar todo tu rendimiento.",
            "Culpa": "Reconoce el error, repara lo necesario y continúa.",
            "Irritación": "Evita reaccionar impulsivamente y vuelve a concentrarte."
        }

        st.markdown(f"""
        <div class="action-card">
            <div class="emotion-tag">{html.escape(sentimiento)}</div>
            <h3>Un consejo para ti</h3>
            <p>{html.escape(mensajes[sentimiento])}</p>
        </div>
        """, unsafe_allow_html=True)

    elif seccion == "juego":
        st.header("🏆 Vuelve al juego")

        compromiso = st.radio(
            "¿Qué harás en tu siguiente jugada?",
            [
                "Respirar antes de actuar",
                "Concentrarme en la técnica",
                "Hablar con respeto con mi equipo",
                "Aprender del error y continuar",
                "Recordar mis objetivos"
            ]
        )

        if st.button("Confirmar mi compromiso", type="primary"):
            st.success(
                f"Has elegido: {compromiso}. "
                "¡Una jugada a la vez!"
            )


# ==================================================
# CONSEJOS DE LA BASE DE DATOS
# ==================================================

st.divider()

st.markdown("""
<div class="section-label">TU HERRAMIENTA DE APOYO</div>
""", unsafe_allow_html=True)

st.header("Encuentra tu siguiente paso")

st.write(
    "Consulta los consejos relacionados con tu deporte, "
    "tu situación y tus emociones."
)

if df.empty:
    st.warning(
        "No hay datos disponibles. Guarda tu base de datos "
        "como datos.csv junto al archivo app.py."
    )

else:
    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric("Consejos encontrados", len(filtrado))

    with m2:
        cantidad = (
            filtrado["deporte"].nunique()
            if "deporte" in filtrado.columns else 0
        )
        st.metric("Deportes", cantidad)

    with m3:
        cantidad = (
            filtrado["emocion"].nunique()
            if "emocion" in filtrado.columns else 0
        )
        st.metric("Emociones", cantidad)

    if filtrado.empty:
        st.info("No hay resultados con los filtros seleccionados.")

    else:
        # Tarjetas visuales con los consejos.
        columnas = st.columns(2)

        for indice, (_, fila) in enumerate(filtrado.iterrows()):
            with columnas[indice % 2]:

                deporte_txt = html.escape(
                    str(fila.get("deporte", "Deporte"))
                )
                situacion_txt = html.escape(
                    str(fila.get("situacion", ""))
                )
                emocion_txt = html.escape(
                    str(fila.get("emocion", ""))
                )
                consejo_txt = html.escape(
                    str(fila.get("consejo", ""))
                )

                st.markdown(f"""
                <div class="action-card">
                    <div class="section-label">{deporte_txt}</div>
                    <h3>{situacion_txt}</h3>
                    <div class="emotion-tag">{emocion_txt}</div>
                    <p><strong>Consejo:</strong> {consejo_txt}</p>
                </div>
                """, unsafe_allow_html=True)

                fuente = fila.get("fuente", "")

                if pd.notna(fuente) and str(fuente).strip():
                    url = str(fuente).strip()

                    if url.startswith(("https://", "http://")):
                        st.link_button(
                            "Consultar fuente ↗",
                            url,
                            use_container_width=True
                        )

        # Tabla de datos.
        with st.expander("📋 Ver tabla completa"):
            st.dataframe(
                filtrado,
                use_container_width=True,
                hide_index=True
            )

        # Descargar CSV filtrado.
        st.download_button(
            "⬇️ Descargar resultados CSV",
            data=filtrado.to_csv(
                index=False,
                encoding="utf-8-sig"
            ),
            file_name="consejos_reinicia.csv",
            mime="text/csv"
        )


# ==================================================
# PIE DE PÁGINA
# ==================================================

st.divider()

st.markdown("""
<div style="text-align:center;padding:20px;">
    <div style="color:#252D91;font-size:22px;
                font-weight:600;letter-spacing:3px;">
        REINICIA
    </div>
    <p style="color:#62678E;font-size:12px;">
        Vuelve a empezar. Aprende de cada jugada y confía en tu proceso.
    </p>
    <div class="color-lines" style="justify-content:center;">
        <div class="color-line" style="background:#922222;"></div>
        <div class="color-line" style="background:#858B26;"></div>
        <div class="color-line" style="background:#258F91;"></div>
        <div class="color-line" style="background:#252D91;"></div>
    </div>
</div>
""", unsafe_allow_html=True)