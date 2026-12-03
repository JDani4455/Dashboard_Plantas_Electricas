
import streamlit as st
import pandas as pd
from pathlib import Path
import seaborn as sns
import matplotlib.pyplot as plt

# Configuración de la página
st.set_page_config(
    page_title="Dashboard de Plantas Eléctricas",
    page_icon="⚡",
    layout="wide"
)

# Título principal
st.title("⚡ Análisis de Plantas Eléctricas Globales")
st.write(
    "Dashboard interactivo del Global Power Plant Database."
)

# Ruta del dataset
ruta_archivo = Path(__file__).parent / "global_power_plant_database.csv"

# Cargar datos
@st.cache_data
def cargar_datos(ruta):
    return pd.read_csv(ruta, low_memory=False)

if ruta_archivo.exists():
    df = cargar_datos(ruta_archivo)

    st.success("Dataset cargado correctamente.")

    # Información general
    st.header("Exploración de datos")

    col1, col2, col3 = st.columns(3)

    col1.metric("Número de registros", f"{df.shape[0]:,}")
    col2.metric("Número de variables", df.shape[1])
    col3.metric("Valores faltantes", f"{df.isna().sum().sum():,}")

    # Vista previa
    st.subheader("Vista previa del dataset")
    st.dataframe(df.head(10), width="stretch")

else:
    st.error("No se encontró el archivo CSV.")
    st.write("Verifica que esté junto al archivo app.py.")

# Estructura del dataset
st.subheader("Estructura y calidad de los datos")

col1, col2 = st.columns(2)

with col1:
    st.write("**Tipos de variables**")
    st.dataframe(
        df.dtypes.astype(str).reset_index().rename(
            columns={"index": "Variable", 0: "Tipo"}
        ),
        width="stretch"
    )

with col2:
    st.write("**Valores faltantes por variable**")
    faltantes = df.isna().sum().sort_values(ascending=False)
    faltantes = faltantes[faltantes > 0]

    st.dataframe(
        faltantes.reset_index().rename(
            columns={"index": "Variable", 0: "Valores faltantes"}
        ),
        width="stretch"
    )


# ==========================================
# COMPONENTE 2: ANÁLISIS INTERACTIVO
# ==========================================

st.header("Análisis interactivo por país y fuente")

# Copia de trabajo para los filtros
datos_filtrados = df.copy()

# Filtros interactivos
col1, col2 = st.columns(2)

with col1:
    paises = ["Todos"] + sorted(
        datos_filtrados["country_long"]
        .dropna()
        .unique()
        .tolist()
    )

    pais_seleccionado = st.selectbox(
        "Seleccionar país",
        paises
    )

with col2:
    fuentes = ["Todas"] + sorted(
        datos_filtrados["primary_fuel"]
        .dropna()
        .unique()
        .tolist()
    )

    fuente_seleccionada = st.selectbox(
        "Seleccionar fuente energética",
        fuentes
    )

# Aplicar filtros
if pais_seleccionado != "Todos":
    datos_filtrados = datos_filtrados[
        datos_filtrados["country_long"] == pais_seleccionado
    ]

if fuente_seleccionada != "Todas":
    datos_filtrados = datos_filtrados[
        datos_filtrados["primary_fuel"] == fuente_seleccionada
    ]

# Asegurar que la capacidad sea numérica
datos_filtrados["capacity_mw"] = pd.to_numeric(
    datos_filtrados["capacity_mw"],
    errors="coerce"
)

# Indicadores
total_plantas = len(datos_filtrados)

capacidad_total = datos_filtrados[
    "capacity_mw"
].sum()

capacidad_promedio = datos_filtrados[
    "capacity_mw"
].mean()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Plantas seleccionadas",
    f"{total_plantas:,}"
)

col2.metric(
    "Capacidad total (MW)",
    f"{capacidad_total:,.2f}"
)

col3.metric(
    "Capacidad promedio (MW)",
    f"{capacidad_promedio:,.2f}"
)

# Gráfico de capacidad por fuente
st.subheader("Capacidad instalada por fuente energética")

capacidad_fuente = (
    datos_filtrados
    .groupby("primary_fuel")["capacity_mw"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(capacidad_fuente)


# ==========================================
# COMPONENTE: VISUALIZACIONES
# ==========================================

st.header("Visualizaciones del análisis exploratorio")

# -------------------------------
# FILTROS DEL SIDEBAR
# -------------------------------

st.sidebar.header("Filtros de análisis")

lista_paises = sorted(df["country_long"].dropna().unique())
lista_fuentes = sorted(df["primary_fuel"].dropna().unique())

pais = st.sidebar.selectbox(
    "País",
    ["Todos"] + lista_paises
)

fuente = st.sidebar.selectbox(
    "Fuente energética",
    ["Todas"] + lista_fuentes
)

# Aplicar filtros
datos = df.copy()

if pais != "Todos":
    datos = datos[datos["country_long"] == pais]

if fuente != "Todas":
    datos = datos[datos["primary_fuel"] == fuente]

datos["capacity_mw"] = pd.to_numeric(
    datos["capacity_mw"], errors="coerce"
)

# Identificar variable de generación disponible
if "estimated_generation_gwh" in datos.columns:
    variable_generacion = "estimated_generation_gwh"
else:
    columnas_generacion = [
        col for col in datos.columns
        if col.startswith("generation_gwh_")
    ]

    variable_generacion = (
        sorted(columnas_generacion)[-1]
        if columnas_generacion
        else None
    )

# -------------------------------
# GRÁFICO 1: VIOLÍN
# -------------------------------

st.subheader("1. Distribución de capacidad por fuente")

fuentes_frecuentes = (
    datos["primary_fuel"]
    .value_counts()
    .head(8)
    .index
)

datos_violin = datos[
    datos["primary_fuel"].isin(fuentes_frecuentes)
].dropna(subset=["primary_fuel", "capacity_mw"])

fig1, ax1 = plt.subplots(figsize=(10, 5))

sns.violinplot(
    data=datos_violin,
    x="primary_fuel",
    y="capacity_mw",
    cut=0,
    density_norm="width",
    ax=ax1
)

ax1.set_title("Distribución de capacidad instalada")
ax1.set_xlabel("Fuente energética")
ax1.set_ylabel("Capacidad instalada (MW)")
ax1.tick_params(axis="x", rotation=35)

st.pyplot(fig1)
plt.close(fig1)

# -------------------------------
# GRÁFICO 2: DISPERSIÓN
# -------------------------------

st.subheader("2. Capacidad instalada y generación")

if variable_generacion is not None:

    datos_dispersion = datos[
        ["capacity_mw", variable_generacion]
    ].dropna()

    # Limitar puntos para mejorar la visualización
    if len(datos_dispersion) > 5000:
        datos_dispersion = datos_dispersion.sample(
            5000, random_state=42
        )

    fig2, ax2 = plt.subplots(figsize=(10, 5))

    sns.scatterplot(
        data=datos_dispersion,
        x="capacity_mw",
        y=variable_generacion,
        alpha=0.5,
        ax=ax2
    )

    ax2.set_title("Capacidad instalada frente a generación")
    ax2.set_xlabel("Capacidad instalada (MW)")
    ax2.set_ylabel(f"{variable_generacion} (GWh)")

    st.pyplot(fig2)
    plt.close(fig2)

else:
    st.warning("No se encontró una variable de generación.")

# -------------------------------
# GRÁFICO 3: BARRAS
# -------------------------------

st.subheader("3. Capacidad instalada por fuente")

capacidad_fuente = (
    datos.groupby("primary_fuel")["capacity_mw"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig3, ax3 = plt.subplots(figsize=(10, 5))

capacidad_fuente.plot(
    kind="bar",
    ax=ax3
)

ax3.set_title("Principales fuentes por capacidad acumulada")
ax3.set_xlabel("Fuente energética")
ax3.set_ylabel("Capacidad total (MW)")
ax3.tick_params(axis="x", rotation=35)

st.pyplot(fig3)
plt.close(fig3)



# Gráfico 2: Número de plantas por fuente energética
st.subheader("Número de plantas por fuente energética")

conteo_plantas = (
    datos_filtrados["primary_fuel"]
    .value_counts()
    .reset_index()
)

conteo_plantas.columns = ["Fuente energética", "Número de plantas"]

fig, ax = plt.subplots(figsize=(10, 5))

sns.barplot(
    data=conteo_plantas,
    x="Fuente energética",
    y="Número de plantas",
    ax=ax
)

ax.set_xlabel("Fuente energética")
ax.set_ylabel("Número de plantas")
ax.set_title("Distribución de plantas por fuente energética")
plt.xticks(rotation=45)

st.pyplot(fig)
plt.close(fig)



# ==========================================================
# COMPONENTE 2: NARRATIVA ANALÍTICA
# ==========================================================

st.divider()

st.header("Componente 2: Interpretación de los resultados")

st.write(
    "En esta sección se presentan los principales resultados "
    "del análisis de las plantas eléctricas, utilizando un "
    "lenguaje sencillo para facilitar su comprensión. "
    "Los resultados se actualizan según los filtros seleccionados."
)

# Utilizar el DataFrame filtrado por el sidebar
datos_narrativa = datos.copy()

# Preparar variables
datos_narrativa["capacity_mw"] = pd.to_numeric(
    datos_narrativa["capacity_mw"],
    errors="coerce"
)

datos_narrativa["primary_fuel"] = (
    datos_narrativa["primary_fuel"]
    .fillna("Sin especificar")
)

if not datos_narrativa.empty:

    total_plantas = len(datos_narrativa)

    capacidad_total = datos_narrativa["capacity_mw"].sum()

    # Capacidad acumulada por fuente
    capacidad_fuentes = (
        datos_narrativa
        .groupby("primary_fuel")["capacity_mw"]
        .sum()
        .sort_values(ascending=False)
    )

    # Cantidad de plantas por fuente
    cantidad_fuentes = (
        datos_narrativa["primary_fuel"]
        .value_counts()
    )

    fuente_mayor_capacidad = capacidad_fuentes.index[0]
    capacidad_mayor_fuente = capacidad_fuentes.iloc[0]

    fuente_mayor_cantidad = cantidad_fuentes.index[0]
    cantidad_mayor_fuente = cantidad_fuentes.iloc[0]

    # ------------------------------------------------------
    # ¿QUÉ ANALIZAMOS?
    # ------------------------------------------------------

    st.subheader("¿Qué analizamos?")

    st.write(
        f"Analizamos {total_plantas:,} registros de plantas "
        "eléctricas correspondientes a la selección actual. "
        "El estudio considera la capacidad instalada de las "
        "centrales y las fuentes energéticas utilizadas. "
        "También se examina cómo se distribuyen las instalaciones "
        "entre las diferentes tecnologías de generación."
    )

    # ------------------------------------------------------
    # ¿QUÉ ENCONTRAMOS?
    # ------------------------------------------------------

    st.subheader("¿Qué encontramos?")

    st.write(
        f"La fuente energética que concentra la mayor capacidad "
        f"instalada es **{fuente_mayor_capacidad}**, con "
        f"aproximadamente **{capacidad_mayor_fuente:,.0f} MW**. "
        f"Por otro lado, **{fuente_mayor_cantidad}** registra "
        f"la mayor cantidad de plantas, con "
        f"**{cantidad_mayor_fuente:,} instalaciones**. "
        "Esta diferencia evidencia que tener más plantas no "
        "significa necesariamente concentrar más capacidad "
        "eléctrica."
    )

    # ------------------------------------------------------
    # VISUALIZACIÓN 1: CAPACIDAD
    # ------------------------------------------------------

    st.subheader("Capacidad instalada por fuente energética")

    datos_capacidad = capacidad_fuentes.head(8).sort_values()

    fig_narrativa1, ax1 = plt.subplots(figsize=(10, 5))

    datos_capacidad.plot(
        kind="barh",
        ax=ax1
    )

    ax1.set_xlabel("Capacidad instalada (MW)")
    ax1.set_ylabel("Fuente energética")
    ax1.set_title("Fuentes con mayor capacidad acumulada")

    fig_narrativa1.tight_layout()

    st.pyplot(fig_narrativa1)
    plt.close(fig_narrativa1)

    # ------------------------------------------------------
    # VISUALIZACIÓN 2: CANTIDAD DE PLANTAS
    # ------------------------------------------------------

    st.subheader("Cantidad de plantas por fuente energética")

    datos_cantidad = cantidad_fuentes.head(8).sort_values()

    fig_narrativa2, ax2 = plt.subplots(figsize=(10, 5))

    datos_cantidad.plot(
        kind="barh",
        ax=ax2
    )

    ax2.set_xlabel("Número de plantas")
    ax2.set_ylabel("Fuente energética")
    ax2.set_title("Fuentes con mayor número de instalaciones")

    fig_narrativa2.tight_layout()

    st.pyplot(fig_narrativa2)
    plt.close(fig_narrativa2)

    # ------------------------------------------------------
    # ¿QUÉ SIGNIFICA?
    # ------------------------------------------------------

    st.subheader("¿Qué significa?")

    st.write(
        "Los resultados permiten comprender cómo se distribuye "
        "la infraestructura eléctrica entre las distintas "
        "fuentes de energía. Algunas tecnologías pueden contar "
        "con numerosas instalaciones de capacidad reducida, "
        "mientras que otras pueden tener menos centrales, pero "
        "con una capacidad individual o acumulada superior. "
        "Por ello, es importante analizar conjuntamente el "
        "número de plantas y la capacidad instalada. "
        "Debe tenerse presente que la capacidad representa "
        "el potencial de generación y no necesariamente la "
        "electricidad producida realmente durante un periodo."
    )

    # ------------------------------------------------------
    # ¿QUÉ RECOMENDAMOS?
    # ------------------------------------------------------

    st.subheader("¿Qué recomendamos?")

    st.write(
        "Se recomienda utilizar estos resultados como punto "
        "de partida para comparar las tecnologías energéticas "
        "y reconocer cuáles concentran mayor infraestructura. "
        "Para profundizar en el análisis, conviene incorporar "
        "información sobre generación efectiva, antigüedad, "
        "ubicación y disponibilidad operativa de las centrales. "
        "También sería útil estudiar las diferencias entre "
        "países y evaluar cómo influyen los recursos naturales "
        "y las condiciones regionales. Estas conclusiones "
        "describen los registros disponibles y no deben "
        "interpretarse, por sí solas, como una evaluación "
        "del desempeño actual o de la rentabilidad de cada "
        "tecnología."
    )

else:

    st.warning(
        "No hay registros disponibles para los filtros seleccionados."
    )



st.divider()
st.header("PRUEBA: COMPONENTE 2")
st.success("La sección narrativa está llegando al final del código.")