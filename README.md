# Dashboard interactivo de plantas eléctricas

## Descripción del proyecto

Este proyecto consiste en el desarrollo de un dashboard interactivo orientado al análisis y visualización de datos de plantas eléctricas. La aplicación permite explorar información del conjunto de datos mediante filtros y representaciones gráficas, facilitando la identificación de patrones y la interpretación de características relevantes de las plantas de generación eléctrica.

El dashboard fue desarrollado como parte de un ejercicio académico de análisis de datos.

## Objetivos

- Explorar y visualizar información de plantas eléctricas.
- Facilitar el análisis de variables relacionadas con la generación y capacidad instalada.
- Permitir la consulta dinámica de información mediante filtros interactivos.
- Comunicar los principales hallazgos a través de visualizaciones y una narrativa analítica.

## Funcionalidades

- Filtros interactivos por país y fuente de energía.
- Visualizaciones dinámicas que responden a los filtros seleccionados.
- Gráficos para facilitar la exploración de los datos.
- Sección de narrativa analítica con interpretación de resultados.
- Presentación de información orientada a usuarios técnicos y no técnicos.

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

### 4. Activar el entorno virtual en Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 6. Ejecutar el dashboard

```bash
streamlit run app.py
```

La aplicación se abrirá en el navegador, normalmente en:

http://localhost:8501

## Dataset

El proyecto utiliza el archivo `global_power_plant_database.csv`, incluido en este repositorio.

Este archivo contiene los datos empleados por la aplicación para realizar los análisis y generar las visualizaciones.

## Autor

Proyecto académico desarrollado por **JDani4455**.

Repositorio: https://github.com/JDani4455/Dashboard_Plantas_Electricas
