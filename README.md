
<div align="center">

# 🎮 GAMESCOPE

### Steam Market Analytics

*Explora · Analiza · Descubre*

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Apache Spark](https://img.shields.io/badge/Apache_Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF69B4?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-8B008B?style=for-the-badge&logo=plotly&logoColor=white)
![Parquet](https://img.shields.io/badge/Parquet-FF1493?style=for-the-badge)

**Proyecto de Programación para Big Data | UNII 2026**

</div>

---

## ♡ Acerca del proyecto

GameScope es una plataforma de inteligencia de mercado enfocada en el análisis de videojuegos disponibles en Steam.

Nuestro objetivo es transformar grandes cantidades de datos en información útil para comprender el comportamiento del mercado, identificar tendencias y facilitar la toma de decisiones mediante herramientas de Big Data.

## Resultados del proyecto

| Indicador | Resultado |
|---|---:|
| Registros originales | 125,855 |
| Registros procesados | 125,854 |
| Columnas finales | 39 |
| Reseñas analizadas | 148,894,107 |
| Productos con precio registrado de cero | 26,660 |
| Aceptación promedio | 75.83% |
| IDs duplicados en la base final | 0 |
| Fuentes de información | 2 |

## Fuentes de información

- **Kaggle:** conjunto de datos histórico de productos de Steam.
- **Steam API:** información complementaria de una muestra de 20 videojuegos.

## Arquitectura de datos

Implementamos una arquitectura Medallion para organizar las diferentes etapas del procesamiento.

```mermaid
flowchart TD
    A[Kaggle CSV] --> C[Bronze]
    B[Steam API JSON] --> C
    C --> D[Silver]
    D --> E[Gold]
    E --> F[GameScope Dashboard]

    style C fill:#925C38,color:#fff
    style D fill:#A5A5A5,color:#111
    style E fill:#D4AF37,color:#111
    style F fill:#C71585,color:#fff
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
- ¿Qué diferencias existen entre los productos gratuitos y de pago según el precio registrado?
- ¿Cómo han evolucionado los lanzamientos?
- ¿Cuáles son los géneros mejor valorados?
- ¿Qué plataformas tienen mayor compatibilidad?
- ¿Existe una relación entre el precio y la aceptación?
- ¿Cuáles son los desarrolladores con más videojuegos?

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

## Calidad y almacenamiento

- Validación de identificadores.
- Detección de registros duplicados.
- Tratamiento de valores nulos.
- Estandarización de encabezados.
- Validación de precios, descuentos y reseñas.
- Integración mediante identificadores de Steam.
- Almacenamiento en Parquet con compresión Snappy.

## Tecnologías utilizadas

- Python
- Apache Spark / PySpark
- Spark SQL
- Pandas
- Apache Parquet
- Streamlit
- Plotly
- Matplotlib
- Google Colab

## Estado del proyecto

- [x] Planeación del proyecto.
- [x] Obtención de fuentes de información.
- [x] Perfil de calidad.
- [x] Limpieza y transformación.
- [x] Integración de datos.
- [x] Arquitectura Medallion.
- [x] Análisis de preguntas de negocio.
- [x] Prototipo funcional del dashboard.
- [ ] Organización final del repositorio.
- [ ] Documentación y entrega final.

## Integrantes

- Bibiana Arleth Feria Valadez
- Veronica Susana Valadez

**Universidad UNII**

Ingeniería en Datos e Inteligencia Artificial

Programación para Big Data · 2026

---

<div align="center">

**GAMESCOPE**

Transformando datos en conocimiento.

♡ Made with data and passion ♡

</div>
