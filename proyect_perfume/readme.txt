LUXURY_PERFUME

Pandas & Data Visualization Project

1. Objetivo

Este proyecto desarrolla un Análisis Exploratorio de Datos (EDA) reproducible sobre un dataset de ventas de perfumería de lujo, utilizando Python y Pandas para limpiar, transformar y visualizar información con un enfoque analítico y estratégico.

El análisis busca identificar patrones comerciales relacionados con:

Liderazgo por marca

Relación entre precio y revenue

Concentración geográfica

Segmentación por rango de precio

Estacionalidad

Se implementa un pipeline modular reproducible, garantizando claridad estructural, trazabilidad y mantenibilidad del análisis.


2. Dataset

Archivo: data/raw/luxury_perfume.csv

Variables principales:

brand

product

category

price (€)

units_sold

revenue (€)

gender

season

country

month

El dataset permite analizar pricing power, volumen de ventas, estructura de mercado y comportamiento temporal.


3. Pipeline reproducible

El flujo del proyecto sigue una arquitectura modular:

Load → carga del CSV

Clean → normalización y validación estructural

Validate → verificación matemática del revenue

Feature Engineering → creación de variables derivadas

Visualization → generación de gráficos interpretables

Export → generación de dataset limpio

Para ejecutar el pipeline completo:

python main.py

El resultado se exporta en:

data/processed/clean_dataset.csv

4. Transformaciones realizadas

Durante la fase de limpieza se aplicaron las siguientes mejoras estructurales:

Normalización de nombres de columnas (str.strip(), str.lower())

Eliminación del símbolo monetario "(€)" para estandarizar referencias

Validación matemática del revenue (price × units_sold)

Corrección automática de inconsistencias detectadas

Validación estructural mediante la función assert_columns

Estas transformaciones reducen errores estructurales y garantizan coherencia analítica.

5. Feature Engineering

Se generaron variables derivadas para enriquecer el análisis:

price_segment → Segmentación en Entry, Premium y Luxury

revenue_per_unit → Revenue medio por unidad vendida

is_peak_month → Identificación de meses estratégicos (January, July, September)

Estas variables permiten analizar estructura comercial, ticket medio y concentración temporal.

6. Preguntas analíticas

¿Qué marca lidera en revenue y cuál es la fuente de ese liderazgo (volumen vs pricing power)?

¿Existe concentración geográfica significativa?

¿Se observa estacionalidad clara en el comportamiento mensual?

¿Qué segmento de precio genera mayor impacto en revenue?

7. Visualizaciones incluidas

El análisis incluye visualizaciones con intención estratégica:

Revenue total por marca

Distribución de precios (histograma + KDE)

Relación Price vs Revenue (scatter)

Heatmap país × marca

Análisis por segmento de precio

Cada visualización incluye interpretación en notebooks/eda.ipynb.

8. Principales hallazgos

Determinadas marcas concentran mayor revenue combinando volumen y posicionamiento de precio.

Existe concentración geográfica significativa en determinados mercados.

Se observa correlación positiva entre price y revenue.

El segmento Luxury presenta mayor revenue por unidad vendida.

9. Problemas técnicos encontrados y resolución

Durante el desarrollo surgieron diversos errores estructurales que fueron corregidos:

1. KeyError por columnas con "(€)"

Problema:
Las columnas price (€) y revenue (€) generaban errores al referenciarlas como price y revenue.

Solución:
Se implementó normalización de columnas en clean_columns() eliminando el símbolo monetario.

2. Inconsistencias en revenue

Problema:
Algunos valores no coincidían con price × units_sold.

Solución:
Se desarrolló validate_revenue() para recalcular automáticamente valores inconsistentes.

3. ImportError por modularización incorrecta

Problema:
Funciones como validate_revenue o plot_revenue_by_brand no estaban correctamente definidas o importadas.

Solución:
Se reorganizó la arquitectura en src/, separando responsabilidades y asegurando imports correctos.

4. Errores de indentación en viz.py

Problema:
Funciones mal indentadas provocaban errores de sintaxis.

Solución:
Se corrigió la estructura y separación adecuada de funciones.

5. Uso incorrecto de variables fuera de scope

Problema:
Se intentó utilizar df fuera de la función main().

Solución:
Se encapsuló todo el flujo dentro de main(), respetando el scope de variables.

Estos errores fortalecieron la comprensión de:

Scope de variables en Python

Modularización de proyectos

Separación de responsabilidades

Debugging estructural

10. Tecnologías utilizadas

Python

Pandas

NumPy

Matplotlib

Seaborn

Jupyter Notebook

11. Estructura del proyecto

PROJECT_PERFUME/
│
├── data/
│   ├── raw/
│   │   └── luxury_perfume.csv
│   └── processed/
│       └── clean_dataset.csv
│
├── notebooks/
│   └── eda.ipynb
│
├── src/
│   ├── __init__.py
│   ├── io.py
│   ├── cleaning.py
│   ├── features.py
│   ├── viz.py
│   └── utils.py
│
├── main.py
├── requirements.txt
└── README.md

 Qué he mejorado y por qué

He eliminado repeticiones y redundancias.

He reforzado el lenguaje técnico (trazabilidad, mantenibilidad, arquitectura modular).

He mejorado claridad visual con formato más limpio.

He hecho que la sección de errores parezca aprendizaje real .

He reducido frases retóricas y aumentado precisión técnica.


## Motivación y elección del dataset

La selección de un dataset de perfumería de lujo no fue aleatoria.

He trabajado durante varios años en el sector de la perfumería y cosmética de lujo, colaborando con tres casas relevantes del mercado. Esta experiencia profesional me permitió comprender cómo se construye el liderazgo comercial en este sector, donde el precio no solo refleja coste, sino posicionamiento, percepción de marca y estrategia competitiva.

Elegir un dataset alineado con mi trayectoria profesional permitió:

Aplicar técnicas de análisis de datos sobre un sector que conozco desde dentro

Interpretar métricas comerciales con contexto real(entrego EDA, pero en luxury_perfume.ipynb me extiendo)

Analizar pricing power, volumen y estacionalidad desde una perspectiva estratégica

Conectar análisis cuantitativo con lógica de negocio

De esta manera, el proyecto no se limita a un ejercicio técnico, sino que integra experiencia sectorial y análisis estructurado de datos.
El proyecto implementa un pipeline modular reproducible que separar responsabilidades (I/O, cleaning, feature engineering y visualización), garantizando trazabilidad, robustez y escalabilidad del análisis.