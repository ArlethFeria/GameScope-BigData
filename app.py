
import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from pathlib import Path

st.set_page_config(
    page_title="GameScope | Steam Analytics",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ♡ Nuestro estilito visual ♡

st.markdown("""
<style>
    .stApp {
        background-color: #0D0D14;
    }

    [data-testid="stSidebar"] {
        background-color: #15121C;
        border-right: 1px solid #35243B;
    }

    [data-testid="stMetric"] {
        background: #18151F;
        border: 1px solid #39263E;
        border-radius: 16px;
        padding: 22px;
    }

    [data-testid="stMetricValue"] {
        color: #FF69B4;
    }

    h1, h2, h3 {
        color: #FF69B4 !important;
    }

    .hero {
        background: linear-gradient(
            120deg, #29132E, #18151F, #32152C
        );
        border: 1px solid #63314F;
        border-radius: 20px;
        padding: 35px;
        margin-bottom: 25px;
    }

    .hero h1 {
        font-size: 45px;
        letter-spacing: 5px;
        margin: 0;
    }

    .hero p {
        color: #D8A8C5;
        letter-spacing: 2px;
    }

    .stButton button {
        border-radius: 10px;
        border: 1px solid #FF69B4;
    }

    .piecito {
        color: #85788C;
        text-align: center;
        font-size: 12px;
        letter-spacing: 2px;
        margin-top: 40px;
    }
</style>
""", unsafe_allow_html=True)


# ♡ Cargando nuestros datitos ♡

@st.cache_data
def cargar_datos():
    ruta = (
        Path(__file__).parent
        / "datos"
        / "videojuegos.parquet"
    )

    return pd.read_parquet(ruta)


df = cargar_datos()

colores = [
    "#800080",
    "#AA0088",
    "#CC168C",
    "#E83E8C",
    "#FF69B4",
    "#F78DB5",
    "#FFB6C1"
]


# ♡ Funciones para nuestras graficas ♡

def estilo_grafica(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#18151F",
        plot_bgcolor="#18151F",
        font=dict(color="#F8E7F0"),
        title_font=dict(color="#FF69B4", size=22),
        margin=dict(l=25, r=25, t=65, b=30),
        height=450
    )

    fig.update_xaxes(gridcolor="#302633")
    fig.update_yaxes(gridcolor="#302633")

    return fig


def barras(datos, x, y, titulo):
    fig = px.bar(
        datos,
        x=x,
        y=y,
        orientation="h",
        color=x,
        color_continuous_scale=colores,
        title=titulo,
        text_auto=".2f" if x in ("porcentaje", "porcentaje_aceptacion") else ",d"
    )

    if x in ("porcentaje", "porcentaje_aceptacion"):
        fig.update_traces(texttemplate="%{x:.2f}%", hovertemplate="%{y}: %{x:.2f}%<extra></extra>")
        fig.update_xaxes(range=[0, 105], ticksuffix="%")

    fig.update_layout(
        coloraxis_showscale=False
    )

    fig.update_yaxes(
        autorange="reversed"
    )

    st.plotly_chart(
        estilo_grafica(fig),
        use_container_width=True
    )


@st.cache_data
def separar_generos(datos):
    generos = datos.copy()

    generos["genero"] = (
        generos["generos"]
        .fillna("")
        .str.split(",")
    )

    generos = generos.explode("genero")

    generos["genero"] = (
        generos["genero"].str.strip()
    )

    generos = generos[
        generos["genero"] != ""
    ]

    return generos.drop_duplicates(
        ["id_juego", "genero"]
    )


# ♡ Nuestro menu principal ♡

with st.sidebar:

    st.title("🎮 GAMESCOPE")

    st.caption("STEAM MARKET INTELLIGENCE")

    st.divider()

    pagina = st.radio(
        "Navegacion",
        [
            "Overview",
            "Game Explorer",
            "Market Analytics",
            "Game Details",
            "Data Quality",
            "Data Architecture"
        ]
    )

    st.divider()

    st.caption("BIG DATA PROJECT")
    st.write("Bibiana Arleth y Veronica Susana")
    st.caption("UNII | 2026")


# ♡ Encabezado principal ♡

st.markdown("""
<div class="hero" translate="no">
    <h1>GAMESCOPE</h1>
    <p>EXPLORE · ANALYZE · DISCOVER</p>
    <span>Steam Market Intelligence Platform</span>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 01. OVERVIEW
# ==========================================

if pagina == "Overview":

    st.header("Panorama general del mercado")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Productos analizados",
        f"{len(df):,}"
    )

    c2.metric(
        "Resenas totales",
        f"{df['total_resenas'].sum():,.0f}"
    )

    c3.metric(
        "Productos gratuitos",
        f"{(df['tipo_precio'] == 'Gratuito').sum():,}"
    )

    c4.metric(
        "Aceptacion promedio",
        f"{df['porcentaje_aceptacion'].mean():.2f}%"
    )

    st.divider()

    lanzamientos = (
        df[df["anio_lanzamiento"].between(1990, 2025)]
        .groupby("anio_lanzamiento")
        .size()
        .reset_index(name="cantidad")
    )

    fig = px.area(
        lanzamientos,
        x="anio_lanzamiento",
        y="cantidad",
        title=f"Mayor volumen de lanzamientos: {int(lanzamientos.loc[lanzamientos.cantidad.idxmax(), 'anio_lanzamiento'])}" if len(lanzamientos) else "Sin lanzamientos",
        color_discrete_sequence=["#FF69B4"]
    )

    st.plotly_chart(
        estilo_grafica(fig),
        use_container_width=True
    )

    c1, c2 = st.columns(2)

    with c1:

        top = df.nlargest(10, "total_resenas")

        barras(
            top,
            "total_resenas",
            "nombre",
            "Productos con mas resenas"
        )

    with c2:

        precios = (
            df["tipo_precio"]
            .value_counts()
            .reset_index()
        )

        fig = px.pie(
            precios,
            names="tipo_precio",
            values="count",
            hole=0.65,
            title="Distribucion por tipo de precio",
            color_discrete_sequence=colores
        )

        st.plotly_chart(
            estilo_grafica(fig),
            use_container_width=True
        )


# ==========================================
# 02. GAME EXPLORER
# ==========================================

elif pagina == "Game Explorer":

    st.header("Explorador de videojuegos")
    st.caption("Los precios y reseñas de esta tabla pertenecen a la fuente histórica; no son datos en tiempo real.")

    st.caption(
        "Encuentra productos dentro de nuestro catalogo"
    )

    busqueda = st.text_input(
        "Buscar videojuego",
        placeholder="Ejemplo: Terraria..."
    )

    c1, c2, c3 = st.columns(3)

    tipo = c1.selectbox(
        "Tipo de precio",
        ["Todos", "Gratuito", "De pago"]
    )

    plataforma = c2.selectbox(
        "Plataforma",
        ["Todas", "Windows", "Mac", "Linux"]
    )

    lista_generos = sorted(
        separar_generos(df)["genero"].unique()
    )

    genero = c3.selectbox(
        "Genero",
        ["Todos"] + lista_generos
    )

    filtrados = df.copy()

    if busqueda:
        filtrados = filtrados[
            filtrados["nombre"].str.contains(
                busqueda,
                case=False,
                na=False,
                regex=False
            )
        ]

    if tipo != "Todos":
        filtrados = filtrados[
            filtrados["tipo_precio"] == tipo
        ]

    if plataforma != "Todas":
        filtrados = filtrados[
            filtrados[plataforma.lower()] == True
        ]

    if genero != "Todos":

        ids = separar_generos(df)

        ids = ids.loc[
            ids["genero"] == genero,
            "id_juego"
        ]

        filtrados = filtrados[
            filtrados["id_juego"].isin(ids)
        ]

    anios = st.slider(
        "Periodo de lanzamiento",
        1990, 2030, (1990, 2030)
    )

    filtrados = filtrados[
        filtrados["anio_lanzamiento"].between(
            anios[0], anios[1]
        )
    ]

    st.metric(
        "Resultados encontrados",
        f"{len(filtrados):,}"
    )

    columnas = [
        "id_juego",
        "nombre",
        "generos",
        "precio",
        "tipo_precio",
        "total_resenas",
        "porcentaje_aceptacion",
        "anio_lanzamiento"
    ]

    tabla = filtrados[columnas].sort_values(
        "total_resenas",
        ascending=False
    )

    st.dataframe(
        tabla.head(1000),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Vista limitada a 1,000 resultados. "
        "La descarga incluye todos los resultados filtrados."
    )

    st.download_button(
        "Descargar resultados CSV",
        tabla.to_csv(index=False).encode("utf-8-sig"),
        "gamescope_resultados.csv",
        "text/csv"
    )


# ==========================================
# 03. MARKET ANALYTICS
# ==========================================

elif pagina == "Market Analytics":

    st.header("Inteligencia de mercado")

    pregunta = st.selectbox(
        "Selecciona una pregunta de negocio",
        [
            "1. Generos mas frecuentes",
            "2. Productos mas populares",
            "3. Gratuitos vs de pago",
            "4. Evolucion de lanzamientos",
            "5. Generos mejor valorados",
            "6. Compatibilidad de plataformas",
            "7. Precio y aceptacion",
            "8. Top desarrolladores"
        ]
    )

    minimo = 100
    if pregunta.startswith(("5.", "7.")):
        minimo = st.number_input(
        "Minimo de resenas para analisis de aceptacion",
        min_value=1,
        value=100,
        step=10
    )

    if pregunta.startswith("1."):

        datos = (
            separar_generos(df)
            .groupby("genero")
            .size()
            .reset_index(name="cantidad")
            .nlargest(10, "cantidad")
        )

        barras(
            datos, "cantidad", "genero",
            "Generos mas frecuentes"
        )

    elif pregunta.startswith("2."):

        datos = df.nlargest(10, "total_resenas")

        barras(
            datos, "total_resenas", "nombre",
            "Popularidad por cantidad de resenas"
        )

    elif pregunta.startswith("3."):

        datos = (
            df.groupby("tipo_precio")
            ["porcentaje_aceptacion"]
            .mean()
            .reset_index()
            .sort_values(
                "porcentaje_aceptacion",
                ascending=False
            )
        )

        barras(
            datos,
            "porcentaje_aceptacion",
            "tipo_precio",
            "Aceptacion promedio por tipo de precio"
        )

    elif pregunta.startswith("4."):

        datos = (
            df[df["anio_lanzamiento"].between(1990, 2025)]
            .groupby("anio_lanzamiento")
            .size()
            .reset_index(name="cantidad")
        )

        fig = px.line(
            datos,
            x="anio_lanzamiento",
            y="cantidad",
            markers=True,
            title=f"Mayor volumen de lanzamientos: {int(datos.loc[datos.cantidad.idxmax(), 'anio_lanzamiento'])}" if len(datos) else "Sin lanzamientos",
            color_discrete_sequence=["#FF69B4"]
        )

        st.plotly_chart(
            estilo_grafica(fig),
            use_container_width=True
        )

    elif pregunta.startswith("5."):

        datos = separar_generos(
            df[df["total_resenas"] >= minimo]
        )

        datos = (
            datos.groupby("genero")
            ["porcentaje_aceptacion"]
            .mean()
            .reset_index()
            .nlargest(10, "porcentaje_aceptacion")
        )

        barras(
            datos,
            "porcentaje_aceptacion",
            "genero",
            "Generos mejor valorados"
        )

    elif pregunta.startswith("6."):

        datos = pd.DataFrame({
            "plataforma": ["Windows", "Mac", "Linux"],
            "porcentaje": [
                df["windows"].eq(True).mean() * 100,
                df["mac"].eq(True).mean() * 100,
                df["linux"].eq(True).mean() * 100
            ]
        })

        barras(
            datos,
            "porcentaje",
            "plataforma",
            "Compatibilidad de plataformas"
        )

    elif pregunta.startswith("7."):

        datos = df[
            (df["precio"] > 0) &
            (df["total_resenas"] >= minimo)
        ].dropna(
            subset=["precio", "porcentaje_aceptacion"]
        )

        r = datos["precio"].corr(
            datos["porcentaje_aceptacion"]
        )

        c1, c2 = st.columns(2)

        c1.metric(
            "Correlacion de Pearson",
            f"{r:.4f}" if pd.notna(r) else "No disponible"
        )

        c2.metric(
            "Productos analizados",
            f"{len(datos):,}"
        )

        muestra = datos.sample(
            min(15000, len(datos)),
            random_state=42
        )

        fig = px.scatter(
            muestra,
            x="precio",
            y="porcentaje_aceptacion",
            hover_name="nombre",
            log_x=True,
            opacity=0.4,
            title="Relacion entre precio y aceptacion",
            color_discrete_sequence=["#FF69B4"]
        )

        st.plotly_chart(
            estilo_grafica(fig),
            use_container_width=True
        )

        st.caption(
            "La grafica utiliza hasta 15,000 registros. "
            "Pearson se calcula con todos los registros elegibles "
            "y con el precio sin transformacion logaritmica. "
            "La correlacion no implica causalidad."
        )

    elif pregunta.startswith("8."):

        datos = df[
            ["id_juego", "desarrolladores"]
        ].copy()

        datos["desarrollador"] = (
            datos["desarrolladores"]
            .fillna("")
            .str.replace(
                r"(?i),\s*(Inc\.?|LLC\.?|Ltd\.?|Co\.?|Corp\.?)(?=\s*,|\s*$)",
                r" \1",
                regex=True
            )
            .str.split(",")
        )

        datos = datos.explode("desarrollador")

        datos["desarrollador"] = (
            datos["desarrollador"].str.strip()
        )

        invalidos = [
            "", "inc", "inc.", "llc", "llc.",
            "ltd", "ltd.", "co", "co.",
            "corp", "corp.", "unknown", "n/a",
            "desconocido", "sin informacion",
            "sin información"
        ]

        datos = datos[
            ~datos["desarrollador"]
            .str.lower()
            .isin(invalidos)
        ]

        datos = (
            datos.groupby("desarrollador")
            ["id_juego"]
            .nunique()
            .reset_index(name="cantidad")
            .nlargest(10, "cantidad")
        )

        barras(
            datos,
            "cantidad",
            "desarrollador",
            "Top desarrolladores"
        )

    st.caption(
        "Fuente: catalogo historico de Steam procesado con PySpark."
    )


# ==========================================
# 04. GAME DETAILS
# ==========================================

elif pagina == "Game Details":

    st.header("Ficha de videojuego")

    busqueda = st.text_input(
        "Escribe el nombre de un videojuego",
        "Terraria"
    )

    resultados = df[
        df["nombre"].str.contains(
            busqueda,
            case=False,
            na=False,
            regex=False
        )
    ].nlargest(100, "total_resenas")

    if resultados.empty:

        st.warning("No encontramos ese videojuego :c")

    else:

        nombres = dict(
            zip(
                resultados["id_juego"],
                resultados["nombre"]
            )
        )

        seleccionado = st.selectbox(
            "Selecciona un videojuego",
            list(nombres.keys()),
            format_func=lambda x: f"{nombres[x]} | ID {x}",
            key=f"ficha_{busqueda.strip().lower()}"
        )

        juego = df.loc[df["id_juego"].eq(seleccionado)].iloc[0]
        seleccionado = int(juego["id_juego"])

        st.subheader(str(juego["nombre"]))
        st.caption(f"Steam AppID: {seleccionado}")

        c1, c2 = st.columns([1, 2])

        with c1:

            st.image(
                f"https://cdn.cloudflare.steamstatic.com/steam/apps/{seleccionado}/header.jpg"
            )

            st.link_button(
                "Ver en Steam",
                f"https://store.steampowered.com/app/{seleccionado}/"
            )

        with c2:

            st.write(
                "**Desarrolladores:**",
                juego["desarrolladores"]
            )

            st.write(
                "**Generos:**",
                juego["generos"]
            )

            st.write(
                "**Lanzamiento:**",
                juego["fecha_lanzamiento"]
            )

            st.write(
                "**Tipo de precio:**",
                juego["tipo_precio"]
            )

        a, b, c = st.columns(3)

        a.metric(
            "Resenas positivas",
            f"{juego['resenas_positivas']:,}"
        )

        b.metric(
            "Resenas negativas",
            f"{juego['resenas_negativas']:,}"
        )

        aceptacion = juego["porcentaje_aceptacion"]

        c.metric(
            "Aceptacion",
            f"{aceptacion:.2f}%"
            if pd.notna(aceptacion)
            else "Sin resenas"
        )

        st.subheader("Información complementaria")
        st.metric("Precio registrado en la fuente histórica (moneda de origen)", f"{juego['precio']:,.2f}")
        st.caption("Un precio histórico de cero no confirma que el producto siga siendo gratuito o esté disponible.")

        if pd.notna(juego["precio_mxn"]):

            st.metric(
                "Precio MXN al momento de consulta",
                f"${juego['precio_mxn']:,.2f}"
            )

            st.caption(
                f"Fecha de consulta: {juego['fecha_consulta']}"
            )

        else:

            st.info(
                "No contamos con un precio MXN "
                "disponible para este producto."
            )


# ==========================================
# 05. DATA QUALITY
# ==========================================

elif pagina == "Data Quality":

    st.header("Calidad e integridad de los datos")
    st.caption("Limpieza documentada del dataset final: 154,221 registros originales y 154,219 registros conservados.")

    c1, c2, c3 = st.columns(3)

    c1.metric("Registros finales", f"{len(df):,}")
    c2.metric("Columnas", len(df.columns))
    c3.metric(
        "IDs duplicados",
        int(df["id_juego"].duplicated().sum())
    )

    columnas_api = ["nombre_api", "precio_mxn", "gratuito_api", "recomendaciones_api", "generos_api", "logros_api", "fecha_consulta"]
    consultados = df["fecha_consulta"].notna()
    historicas = df.drop(columns=columnas_api + ["consultado_api"], errors="ignore")

    def perfil(datos):
        return pd.DataFrame({
            "columna": datos.columns,
            "nulos": datos.isna().sum().values,
            "porcentaje": (datos.isna().mean().values * 100).round(2)
        }).sort_values("porcentaje", ascending=False)

    st.subheader("Calidad de la base histórica")
    calidad = perfil(historicas)
    barras(calidad.head(10), "porcentaje", "columna", "Valores nulos de la base histórica")
    st.dataframe(calidad, hide_index=True)
    st.caption("La aceptación permanece nula cuando no existen reseñas; no equivale a una aceptación de cero.")

    st.subheader("Cobertura de la segunda fuente")
    a, b = st.columns(2)
    a.metric("Productos consultados", int(consultados.sum()))
    b.metric("Cobertura del catálogo", f"{consultados.mean()*100:.2f}%")
    if consultados.any():
        calidad_api = perfil(df.loc[consultados, columnas_api])
        barras(calidad_api, "porcentaje", "columna", "Valores nulos dentro de la muestra API")
        st.dataframe(calidad_api, hide_index=True)
    st.info("La API complementa una muestra del catálogo. Los productos no consultados no representan errores de calidad de la fuente histórica.")


# ==========================================
# 06. DATA ARCHITECTURE
# ==========================================

elif pagina == "Data Architecture":

    st.header("Arquitectura de datos")

    st.markdown("""
    GameScope utiliza un flujo de procesamiento
    basado en la arquitectura Medallion.

    ### Bronze
    Datos originales de Kaggle y respuestas JSON
    obtenidas desde Steam.

    ### Silver
    Correccion de encabezados, validacion,
    limpieza y transformacion con Apache Spark.

    ### Gold
    Integracion de fuentes, indicadores de negocio
    y almacenamiento de datos en formato Parquet.

    ### Presentation
    Visualizacion interactiva mediante Streamlit
    y Plotly.
    """)

    st.divider()

    st.subheader("Tecnologias utilizadas")

    c1, c2, c3 = st.columns(3)

    c1.info("Python")
    c2.info("Apache Spark")
    c3.info("Apache Parquet")

    c1.info("Pandas")
    c2.info("Streamlit")
    c3.info("Plotly")

    st.markdown(
        "[Fuente de Kaggle](https://www.kaggle.com/datasets/fronkongames/steam-games-dataset)"
    )

    st.markdown(
        "[Segunda fuente: Steam](https://store.steampowered.com/)"
    )


# ♡ Nuestro piecito de pagina ♡

st.markdown("""
<div class="piecito">
    GAMESCOPE / STEAM MARKET INTELLIGENCE
    <br>
    BIG DATA PROJECT · UNII · 2026
</div>
""", unsafe_allow_html=True)
