# Dashboard interactivo de plantas eléctricas

## Descripción del proyecto

El presente proyecto consiste en el desarrollo de un dashboard interactivo para la exploración, análisis y visualización de datos relacionados con plantas de generación eléctrica. La aplicación permite consultar información sobre la distribución de las plantas, sus fuentes de energía y características operativas, facilitando la identificación de patrones y tendencias mediante herramientas de visualización de datos.

El dashboard fue desarrollado utilizando Python y Streamlit, integrando diferentes recursos de análisis y representación gráfica. Su diseño busca facilitar la interpretación de la información tanto para usuarios con conocimientos técnicos como para personas interesadas en comprender el comportamiento del sector de generación eléctrica.

El proyecto forma parte de una actividad académica orientada al fortalecimiento de competencias en análisis de datos, programación, visualización y comunicación de resultados. La aplicación incorpora filtros interactivos y una sección de narrativa analítica que permite presentar los principales resultados de manera comprensible.

## Dataset utilizado

Para el desarrollo del proyecto se utilizó el **Global Power Plant Database**, un conjunto de datos que reúne información de plantas de generación eléctrica de diferentes regiones del mundo.

La selección de este dataset se fundamenta en su utilidad para analizar la distribución geográfica de las plantas, las fuentes de energía utilizadas y las características asociadas a su capacidad de generación. Además, ofrece variables que permiten realizar comparaciones entre categorías y explorar relaciones entre diferentes características de las instalaciones.

El conjunto de datos resulta pertinente para el propósito académico del proyecto, ya que permite desarrollar visualizaciones, aplicar filtros y comunicar información relevante sobre la generación eléctrica desde una perspectiva exploratoria.

## Objetivos

- Explorar y visualizar información de plantas eléctricas.
- Analizar la distribución de las instalaciones según su fuente de energía.
- Facilitar la consulta de información mediante filtros interactivos.
- Identificar patrones y diferencias entre las características de las plantas.
- Comunicar los resultados del análisis mediante visualizaciones y narrativa analítica.

## Funcionalidades del dashboard

- Filtros interactivos por país y fuente de energía.
- Visualizaciones dinámicas que responden a los filtros seleccionados.
- Gráficos para facilitar la exploración de los datos.
- Sección de narrativa analítica con interpretación de resultados.
- Presentación de información orientada a usuarios técnicos y no técnicos.

## Principales hallazgos del análisis exploratorio

A partir del análisis exploratorio de los datos, se identificaron los siguientes aspectos:

1. **Distribución de la capacidad:** la capacidad instalada presenta una distribución asimétrica, con una concentración de plantas de menor capacidad y un número reducido de instalaciones de gran tamaño.

2. **Diferencias entre fuentes de energía:** se observan diferencias en la capacidad de generación entre las tecnologías energéticas. En el análisis realizado, las plantas hidroeléctricas presentan una capacidad promedio superior a las plantas solares.

3. **Relación entre variables de generación:** se identifica una asociación positiva entre la capacidad instalada y la generación estimada, lo que sugiere que las plantas de mayor capacidad tienden a registrar mayores niveles de generación. Esta relación no implica necesariamente causalidad.

4. **Calidad de los datos:** durante la exploración se identificaron valores atípicos y registros que requieren revisión, especialmente en variables numéricas y geográficas. Estos casos deben considerarse al interpretar los resultados.

## Tecnologías utilizadas

- Python
- Streamlit
- Pandas
- Matplotlib
- Seaborn

## Estructura del repositorio

```text
Dashboard_Plantas_Electricas/
│
├── app.py
├── global_power_plant_database.csv
├── requirements.txt
├── .gitignore
└── README.md
```

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/JDani4455/Dashboard_Plantas_Electricas.git
```

### 2. Ingresar a la carpeta del proyecto

```bash
cd Dashboard_Plantas_Electricas
```

### 3. Crear un entorno virtual

```bash
python -m venv .venv
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Ejecutar el dashboard

```bash
streamlit run app.py
```

La aplicación se abrirá en el navegador, normalmente en:

http://localhost:8501

## Dataset

El archivo `global_power_plant_database.csv` contiene los datos utilizados por la aplicación para realizar los análisis y generar las visualizaciones.

El dataset se encuentra incluido en este repositorio para facilitar la reproducción del proyecto.

## Autor

**Juan Daniel Fory Valencia**

Universidad Nacional Abierta y a Distancia — UNAD

Curso: [Programacion para el analisis de datos]

Actividad académica: Desarrollo de dashboard interactivo

Fecha: Diciembre de 2026

## Repositorio

https://github.com/JDani4455/Dashboard_Plantas_Electricas
