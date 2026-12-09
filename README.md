
<div align="center">

# 🎮 GAMESCOPE

### Steam Market Analytics

*Explora · Analiza · Descubre*

![Python](https://img.shields.io/badge/PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Spark](https://img.shields.io/badge/APACHE_SPARK-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![Streamlit](https://img.shields.io/badge/STREAMLIT-FF69B4?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/PLOTLY-800080?style=for-the-badge&logo=plotly&logoColor=white)
![Parquet](https://img.shields.io/badge/PARQUET-FF1493?style=for-the-badge)

**Proyecto de Programación para Big Data | UNII 2026**

[![Aplicación](https://img.shields.io/badge/EXPLORAR_GAMESCOPE-FF69B4?style=for-the-badge&logo=streamlit&logoColor=white)](https://gamescope-bigdata.streamlit.app)

</div>

---

## ♡ Acerca del proyecto

GameScope es una plataforma de inteligencia de mercado enfocada en el análisis de videojuegos y otros productos disponibles en Steam.

Nuestro objetivo es transformar grandes cantidades de datos en información útil para comprender el comportamiento del mercado, identificar tendencias y facilitar la toma de decisiones mediante herramientas de Big Data.

El proyecto integra captura de información, procesamiento distribuido, controles de calidad, almacenamiento optimizado y visualización interactiva.

## Resultados del proyecto

| Indicador | Resultado |
|---|---:|
| Registros originales | 154,221 |
| Registros procesados | 154,219 |
| Reseñas analizadas | 148,775,050 |
| Productos con precio registrado de cero | 29,831 |
| Productos de pago | 124,388 |
| Aceptación promedio | 75.87% |
| IDs duplicados en la base final | 0 |
| Fuentes de información | 2 |
| Productos consultados mediante API | 20 |
| Controles de calidad documentados | 12 |
| Módulos interactivos | 6 |

## Fuentes de información

- **Kaggle:** conjunto de datos histórico de productos de Steam en formato CSV.
- **Steam API:** información complementaria en formato JSON de una muestra de 20 videojuegos.

La integración se realiza mediante los identificadores de los productos de Steam (AppID).

## Arquitectura de datos

Implementamos una arquitectura Medallion para organizar las diferentes etapas del procesamiento.

```mermaid
flowchart TD
    A[Kaggle CSV] --> C[Bronze]
    B[Steam API JSON] --> C
    C --> D[Silver]
    D --> E[Gold]
    E --> F[GameScope Dashboard]

    style C fill:#955B35,color:#fff
    style D fill:#A6A6A6,color:#111
    style E fill:#D4AF37,color:#111
    style F fill:#D41485,color:#fff
```

| Capa | Función |
|---|---|
| Bronze | Almacenamiento de datos originales. |
| Silver | Limpieza, validación y transformación. |
| Gold | Integración de fuentes e indicadores de negocio. |
| Dashboard | Visualización interactiva de resultados. |

## Preguntas de negocio

- ¿Cuáles son los géneros con mayor presencia?
- ¿Cuáles son los videojuegos más populares según sus reseñas?
- ¿Qué diferencias existen entre los productos gratuitos y de pago?
- ¿Cómo han evolucionado los lanzamientos?
- ¿Cuáles son los géneros mejor valorados?
- ¿Qué plataformas tienen mayor compatibilidad?
- ¿Existe una relación entre el precio y la aceptación?
- ¿Cuáles son los desarrolladores con más videojuegos?

## Principales hallazgos

- El 80.66% de los productos analizados corresponde a productos de pago.
- Indie es el género con mayor presencia, con 103,665 registros asociados.
- La aceptación promedio de los productos de pago es de 75.92%, frente al 75.51% de los gratuitos.
- La correlación entre precio y aceptación es de 0.0433 en la muestra analizada, lo que indica una relación lineal prácticamente nula.

Estos resultados corresponden al conjunto de datos analizado y no representan necesariamente el comportamiento actual de todo el mercado.

## Procesamiento distribuido

Utilizamos Apache Spark y PySpark para realizar operaciones de limpieza, transformación, integración, agregación y ordenamiento.

Se realizaron pruebas con tres tamaños de datos, cuatro particiones y tres repeticiones por operación.

| Registros | Agregación | Ordenamiento |
|---:|---:|---:|
| 15,421 | 0.062 s | 0.318 s |
| 77,109 | 0.065 s | 0.783 s |
| 154,219 | 0.105 s | 1.701 s |

Los tiempos corresponden al entorno experimental utilizado y pueden variar según los recursos disponibles.

## Calidad de datos

- Validación de identificadores.
- Detección de registros duplicados.
- Tratamiento de valores nulos.
- Estandarización de encabezados.
- Validación de precios, descuentos y reseñas.
- Integración mediante identificadores de Steam.
- Documentación de 12 controles de calidad.

Durante la limpieza se excluyeron dos registros sin nombre. Los descuentos faltantes o no numéricos se conservaron como valores nulos.

## Almacenamiento optimizado

Utilizamos Apache Parquet con compresión Snappy.

| Indicador | CSV | Parquet |
|---|---:|---:|
| Tamaño | 3.62 MB | 1.03 MB |
| Tiempo de lectura | 0.908 s | 0.376 s |

Resultados de la comparación experimental:

- **71.48% de reducción de almacenamiento.**
- **Lectura aproximadamente 2.42 veces más rápida.**

También se desarrolló una estimación de costos de almacenamiento en la nube a 36 meses, con un costo acumulado aproximado de 2.90 USD bajo los supuestos definidos en el notebook.

Esta estimación no incluye procesamiento, transferencias, operaciones ni impuestos.

## Dashboard interactivo

Nuestra aplicación cuenta con seis módulos:

| Módulo | Descripción |
|---|---|
| Overview | Indicadores generales del mercado. |
| Game Explorer | Buscador y filtros de videojuegos. |
| Market Analytics | Análisis de preguntas de negocio. |
| Game Details | Información individual de videojuegos. |
| Data Quality | Indicadores de calidad de datos. |
| Data Architecture | Arquitectura y tecnologías utilizadas. |

### Aplicación disponible en línea

https://gamescope-bigdata.streamlit.app

La aplicación se encuentra publicada mediante Streamlit Community Cloud.

## Tecnologías utilizadas

- Python
- Apache Spark / PySpark
- Spark SQL
- Pandas
- NumPy
- Apache Parquet
- PyArrow
- Streamlit
- Plotly
- Matplotlib
- Google Colab
- GitHub
- Streamlit Community Cloud

## Estructura del repositorio

```text
GameScope-BigData/
│
├── .streamlit/
│   └── config.toml
│
├── datos/
│   └── videojuegos.parquet/
│
├── GameScope.ipynb
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Instalación y ejecución local

### 1. Clonar el repositorio

```bash
git clone https://github.com/ArlethFeria/GameScope-BigData.git
cd GameScope-BigData
```

### 2. Instalar dependencias

```bash
python -m pip install -r requirements.txt
```

### 3. Ejecutar la aplicación

```bash
python -m streamlit run app.py
```

La aplicación estará disponible normalmente en:

```text
http://localhost:8501
```

## Reproducción del procesamiento

El archivo `GameScope.ipynb` contiene las etapas de captura, limpieza, transformación, análisis y generación de evidencias.

Para reproducir el procesamiento:

1. Abrir el notebook en Google Colab.
2. Preparar las dependencias y las fuentes de información indicadas.
3. Ejecutar las celdas en orden.
4. Revisar los resultados de calidad y procesamiento.
5. Generar los archivos Parquet y las evidencias.

La disponibilidad de las fuentes externas puede afectar la reproducción completa del pipeline.

## Limitaciones y mejoras futuras

- Ampliar la muestra de productos consultados mediante API.
- Automatizar las actualizaciones del conjunto de datos.
- Implementar procesos de carga incremental.
- Analizar el uso de inteligencia artificial generativa en videojuegos mediante los campos disponibles en las fuentes originales.
- Ampliar las pruebas de escalabilidad.

## Consideraciones éticas

El proyecto utiliza información de productos y estadísticas agregadas con fines académicos.

Los resultados no deben interpretarse como predicciones de ventas ni como recomendaciones financieras. La cantidad de reseñas no equivale directamente al número de ventas.

Se utilizó inteligencia artificial generativa como herramienta de apoyo para la programación, documentación y resolución de errores durante el desarrollo del proyecto.

## Estado del proyecto

- [x] Planeación del proyecto.
- [x] Obtención de fuentes de información.
- [x] Perfil de calidad.
- [x] Limpieza y transformación.
- [x] Integración de datos.
- [x] Arquitectura Medallion.
- [x] Análisis de preguntas de negocio.
- [x] Pruebas de rendimiento.
- [x] Comparación CSV y Parquet.
- [x] Desarrollo del dashboard.
- [x] Publicación de la aplicación.
- [x] Elaboración del reporte técnico.
- [ ] Verificación integral de reproducibilidad.
- [ ] Entrega académica final.

## Integrantes

- **Bibiana Arleth Feria Valadez**
- **Verónica Susana Valadez**

**Universidad UNII**

Ingeniería en Datos e Inteligencia Artificial

Programación para Big Data · 2026

---

<div align="center">

### GAMESCOPE

uwu

♡ ♡

</div>
