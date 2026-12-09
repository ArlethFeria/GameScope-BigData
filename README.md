
<div align="center">

# 🎮 GAMESCOPE

### Steam Market Analytics

*Explora · Analiza · Descubre*

![Python](https://img.shields.io/badge/PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Spark](https://img.shields.io/badge/APACHE_SPARK-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![Streamlit](https://img.shields.io/badge/STREAMLIT-FF69B4?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/PLOTLY-800080?style=for-the-badge&logo=plotly&logoColor=white)
![Parquet](https://img.shields.io/badge/PARQUET-FF1493?style=for-the-badge)

Proyecto final de Programación para Big Data

**Arleth & Verónica | UNII 2026**

[![GameScope](https://img.shields.io/badge/EXPLORA_NUESTRA_APP-FF69B4?style=for-the-badge&logo=streamlit&logoColor=white)](https://gamescope-bigdata.streamlit.app)

</div>

---

## ♡ ¿Cómo nació GameScope?

¡Hola! Somos Arleth y Verónica, estudiantes de Ingeniería en Datos e Inteligencia Artificial.

Para nuestro proyecto final de Big Data decidimos trabajar con videojuegos, específicamente con información de Steam, porque nos pareció interesante conocer qué hay detrás de una plataforma con tantos juegos, usuarios y reseñas.

Nos preguntamos qué géneros predominan, qué tan importante es el precio de un videojuego y si realmente existe alguna diferencia entre la aceptación de los juegos gratuitos y los de pago.

Así nació GameScope.

Nuestra idea no era solamente entregar un notebook con gráficas, sino crear algo que pudiéramos utilizar, explorar y compartir con otras personas.

## ♡ Nuestro proyecto en números

| Indicador | Resultado |
|---|---:|
| Registros originales | 154,221 |
| Registros después de la limpieza | 154,219 |
| Reseñas analizadas | 148,775,050 |
| Productos con precio de cero | 29,831 |
| Productos de pago | 124,388 |
| Aceptación promedio | 75.87% |
| IDs duplicados en la base final | 0 |
| Fuentes de información | 2 |
| Productos consultados mediante API | 20 |

## ¿De dónde obtuvimos los datos?

Trabajamos con dos fuentes de información:

- **Kaggle:** nuestro conjunto de datos principal, que contiene información histórica de productos de Steam en formato CSV.
- **Steam API:** la utilizamos para obtener información complementaria de una muestra de 20 videojuegos en formato JSON.

Para relacionar ambas fuentes utilizamos el AppID, que es el identificador de cada producto dentro de Steam.

## ¿Qué queríamos descubrir?

Durante el desarrollo del proyecto planteamos las siguientes preguntas:

- ¿Cuáles son los géneros con mayor presencia en Steam?
- ¿Cuáles son los videojuegos con más reseñas?
- ¿Qué diferencias existen entre los productos gratuitos y los de pago?
- ¿Cómo han cambiado los lanzamientos con el paso de los años?
- ¿Cuáles son los géneros mejor valorados?
- ¿Qué plataformas tienen mayor compatibilidad?
- ¿Existe alguna relación entre el precio y la aceptación?
- ¿Cuáles son los desarrolladores con más videojuegos?

Estas preguntas fueron nuestra guía para decidir qué información necesitábamos conservar y qué análisis realizar.

## Nuestra arquitectura de datos

Para organizar el procesamiento utilizamos una arquitectura Medallion.

Esto nos permitió separar los datos originales de los datos limpios y de los resultados que finalmente utilizamos en nuestra aplicación.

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

| Capa | ¿Qué hicimos? |
|---|---|
| Bronze | Conservamos la información original. |
| Silver | Limpiamos, validamos y transformamos los datos. |
| Gold | Integramos la información y generamos los indicadores. |
| Dashboard | Presentamos los resultados en nuestra aplicación. |

## Limpieza de nuestros datos

Antes de comenzar con las gráficas, necesitábamos asegurarnos de que la información fuera adecuada para realizar los análisis.

Revisamos los identificadores, registros duplicados, valores nulos, precios, descuentos y reseñas.

Documentamos 12 controles de calidad durante este proceso.

Encontramos dos registros sin nombre, los cuales decidimos eliminar. También encontramos descuentos faltantes o no numéricos, que conservamos como valores nulos para evitar introducir información incorrecta.

Pasamos de 154,221 a 154,219 registros.

## Trabajando con Apache Spark

Una parte importante de nuestro proyecto fue utilizar PySpark para procesar la información y aplicar los conocimientos de la materia.

Realizamos pruebas de agregación y ordenamiento con diferentes cantidades de registros, utilizando cuatro particiones y tres repeticiones por operación.

| Registros | Agregación | Ordenamiento |
|---:|---:|---:|
| 15,421 | 0.062 s | 0.318 s |
| 77,109 | 0.065 s | 0.783 s |
| 154,219 | 0.105 s | 1.701 s |

Algo que pudimos observar es que el ordenamiento requiere más tiempo conforme aumenta la cantidad de datos.

Los tiempos pueden variar dependiendo del equipo y los recursos disponibles durante la ejecución.

## ¿Por qué utilizamos Parquet?

Además del procesamiento, queríamos conocer qué formato nos convenía más para almacenar nuestra información.

Por eso realizamos una comparación entre CSV y Parquet con compresión Snappy.

| Característica | CSV | Parquet |
|---|---:|---:|
| Tamaño | 3.62 MB | 1.03 MB |
| Tiempo de lectura | 0.908 s | 0.376 s |

Con Parquet conseguimos:

- Reducir el espacio de almacenamiento en un 71.48%.
- Obtener una lectura aproximadamente 2.42 veces más rápida.

Por estos resultados decidimos utilizar Parquet para alimentar nuestra aplicación.

También realizamos una estimación de almacenamiento en la nube durante tres años, obteniendo un costo aproximado de 2.90 USD bajo los supuestos de nuestro notebook.

Este costo solamente contempla almacenamiento, no procesamiento, transferencias ni otros servicios.

## ♡ Lo que descubrimos

### Los juegos Indie tienen una gran presencia

Encontramos 103,665 productos asociados al género Indie, convirtiéndolo en el género con mayor presencia dentro de nuestro conjunto de datos.

### ¿Gratis o de pago?

El 80.66% de los productos analizados tiene un precio mayor a cero.

Sin embargo, al comparar su aceptación promedio encontramos resultados bastante similares:

| Tipo de producto | Aceptación promedio |
|---|---:|
| De pago | 75.92% |
| Gratuito | 75.51% |

### Un juego más caro no necesariamente es mejor valorado

Obtuvimos una correlación de 0.0433 entre el precio y la aceptación en la muestra analizada.

Esto nos indica que prácticamente no existe una relación lineal entre ambas variables.

Estos resultados corresponden a los datos que utilizamos y no necesariamente representan todo el mercado actual de Steam.

## ♡ Conoce nuestra aplicación

Una de las partes que más nos interesaba del proyecto era poder mostrar nuestros resultados de una manera interactiva.

Por eso desarrollamos GameScope utilizando Streamlit.

Nuestra aplicación cuenta con seis apartados:

| Apartado | ¿Qué puedes encontrar? |
|---|---|
| Overview | Un resumen general del mercado. |
| Game Explorer | Un buscador para explorar videojuegos. |
| Market Analytics | Las gráficas y preguntas de nuestro análisis. |
| Game Details | Información individual de cada producto. |
| Data Quality | Los resultados de calidad de nuestros datos. |
| Data Architecture | El proceso que seguimos para construir GameScope. |

**Puedes explorar nuestra aplicación aquí:**

https://gamescope-bigdata.streamlit.app

La aplicación está publicada mediante Streamlit Community Cloud.

## Herramientas que utilizamos

| Herramienta | Uso dentro del proyecto |
|---|---|
| Python | Desarrollo y procesamiento. |
| PySpark | Procesamiento distribuido. |
| Spark SQL | Consultas y transformaciones. |
| Pandas | Manipulación y análisis de datos. |
| NumPy | Operaciones numéricas. |
| Parquet | Almacenamiento optimizado. |
| PyArrow | Lectura de archivos Parquet. |
| Matplotlib | Gráficas del notebook. |
| Plotly | Gráficas interactivas. |
| Streamlit | Desarrollo de nuestra aplicación. |
| Google Colab | Desarrollo del notebook. |
| GitHub | Organización del proyecto. |

## Organización de nuestro repositorio

```text
GameScope-BigData/
│
├── .streamlit/
│   └── config.toml
├── datos/
│   └── videojuegos.parquet/
├── GameScope.ipynb
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

En `GameScope.ipynb` se encuentra el desarrollo del proyecto, desde la obtención de los datos hasta los análisis y las pruebas realizadas.

El archivo `app.py` contiene nuestra aplicación y la carpeta `datos` contiene los archivos que utiliza para mostrar los resultados.

## ¿Quieres probar GameScope en tu computadora?

Primero necesitas tener Python instalado.

Clona nuestro repositorio:

```bash
git clone https://github.com/ArlethFeria/GameScope-BigData.git
cd GameScope-BigData
```

Instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

Ejecuta la aplicación:

```bash
python -m streamlit run app.py
```

También puedes abrir directamente nuestra versión publicada sin instalar nada.

## Reproducir nuestro procesamiento

Para revisar el proceso completo puedes abrir `GameScope.ipynb` en Google Colab.

El notebook contiene las instrucciones, transformaciones, consultas, gráficas y pruebas que realizamos durante el proyecto.

Es necesario preparar las fuentes de información y ejecutar las celdas en orden. La disponibilidad de los datos externos puede afectar la reproducción del procesamiento.

## ¿Qué aprendimos?

Este proyecto nos permitió conectar diferentes temas que vimos durante el cuatrimestre.

Aprendimos que trabajar con datos no consiste únicamente en crear gráficas. Antes de llegar a los resultados es necesario revisar la información, limpiarla, organizarla y decidir cómo almacenarla.

También pudimos experimentar con el procesamiento distribuido y conocer las diferencias entre distintos formatos de almacenamiento.

Finalmente, logramos llevar nuestro análisis de un notebook a una aplicación que otras personas pueden utilizar.

## ¿Qué nos gustaría agregar después?

Aunque GameScope ya es funcional, todavía tenemos algunas ideas para seguir mejorándolo:

- Actualizar los datos de manera automática.
- Obtener más información mediante la API.
- Implementar cargas incrementales.
- Investigar el uso de inteligencia artificial generativa en los videojuegos.
- Realizar pruebas con conjuntos de datos más grandes.

## Consideraciones del proyecto

GameScope fue desarrollado con fines académicos utilizando información de productos y estadísticas agregadas.

Sabemos que la cantidad de reseñas no representa directamente las ventas de un videojuego y que nuestros resultados dependen de la información disponible en las fuentes.

Durante el desarrollo utilizamos herramientas de IA generativa como apoyo para resolver dudas técnicas, revisar código y documentación.

## Nuestro progreso

- [x] Planeación del proyecto.
- [x] Obtención de los datos.
- [x] Limpieza y validación.
- [x] Integración de fuentes.
- [x] Arquitectura Medallion.
- [x] Procesamiento con PySpark.
- [x] Análisis de preguntas de negocio.
- [x] Pruebas de rendimiento.
- [x] Comparación CSV y Parquet.
- [x] Desarrollo de GameScope.
- [x] Publicación de nuestra aplicación.
- [x] Documentación del proyecto.
- [ ] Verificación integral de reproducibilidad.

---

## ♡ Sobre nosotras

**Bibiana Arleth Feria Valadez**

**Verónica Susana Valadez**

Universidad UNII

Ingeniería en Datos e Inteligencia Artificial

7.º cuatrimestre · 2026

Materia: Programación para Big Data

---

<div align="center">

### GAMESCOPE

Un proyecto que combina nuestro interés por los videojuegos y nuestra carrera.

Gracias por explorar nuestro trabajo. ♡

*Made with data, games and passion.*

**Arleth & Verónica — 2026**

</div>
