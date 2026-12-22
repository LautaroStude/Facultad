TP-02 - Laboratorio de Datos - 2do cuatrimestre 2026
Grupo LLT: Luciano Maresca, Tiago Martín Davidovitch y Lautaro Stude

ARCHIVOS ENTREGADOS
- TP-02-LLT.py: código principal (análisis exploratorio, KNN y árboles de decisión).
- TP-02-Informe-LLT.pdf: informe.
- TP-02-0.7700-LLT.csv: predicciones del inciso 3.e (columnas id y label).

REQUERIMIENTOS
- pandas
- numpy
- matplotlib
- duckdb
- scikit-learn
- seaborn



QUÉ HACE EL CÓDIGO
El código está ordenado en: encabezado, imports, semilla, carga de datos y bloques de código separados con #%%.
- Semilla: semilla = 42, usada en todas las separaciones de datos, en KFold y
  en los árboles, por lo que al volver a correrlo se obtienen los mismos
  resultados que en el informe.
- Ejercicio 1: genera los gráficos del análisis exploratorio (mapas de calor
  por clase, imágenes de ejemplo, cantidad de imágenes por clase).
- Ejercicio 2: arma el subconjunto cuadrado (2) / casa (9), lo separa en train
  y test (80/20) y entrena KNN con distintos subconjuntos de píxeles y valores
  de k entre 5 y 15. Guarda los resultados en ejercicios_2d_y_2e.csv.
- Ejercicio 3: separa dev y held-out (90/10, estratificado), compara árboles
  de decisión (profundidad 1 a 10) con 5-fold sobre
  dev usando accuracy y F1 score, entrena el
  mejor árbol con todo dev, lo evalúa en held-out y predice el conjunto de
  evaluación de la cátedra. El nombre del csv de predicciones se arma con la
  accuracy estimada (la de held-out) redondeada a 4 decimales.

SALIDAS
- Carpeta Imagenes/: todos los gráficos (se crea automáticamente).
- ejercicios_2d_y_2e.csv: tabla de resultados de los modelos de clasificacion binaria.
- TP-02-0.7700-LLT.csv: predicciones para la cátedra.
