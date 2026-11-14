#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Grupo: LLT
Integrantes: Luciano Maresca, Tiago Martín Davidovitch y Lautaro Stude	
Descripción: Código del TP-02 de Laboratorio de Datos (2do cuatrimestre 2026).
    Clasificación de dibujos del dataset Quick, Draw! (imágenes de 28x28 píxeles,
    10 clases). Contiene:
      - Ejercicio 1: análisis exploratorio (mapas de calor, imágenes de ejemplo,
        cantidad de imágenes por clase).
      - Ejercicio 2: clasificación binaria cuadrado (2) vs casa (9) con KNN,
        variando subconjuntos de atributos (píxeles) y cantidad de vecinos k.
      - Ejercicio 3: clasificación multiclase con árboles de decisión,
        selección de hiperparámetros (profundidad) con k-fold sobre
        el conjunto dev, evaluación en held-out y predicción del conjunto de
        evaluación de la cátedra.
    Los gráficos se guardan en la carpeta Imagenes/ y las tablas de resultados
    y las predicciones en la carpeta desde donde se ejecuta el código.
    Los datos (clases.csv, imagenes.csv y evaluacion.csv) deben estar en la carpeta Archivos/.
"""
# %%
import pandas as pd
import duckdb as dd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split, KFold
from sklearn import tree
from os import makedirs

#%%
semilla = 42
#%%

#%%
carpeta1 = "Archivos/"
imagenes = pd.read_csv(carpeta1 + "imagenes.csv")
df_evaluacion = pd.read_csv(carpeta1 + "evaluacion.csv")
clases = pd.read_csv(carpeta1 + "clases.csv")
#%%
# Creamos una carpeta para guardar imagenes que luego usamos para el análisis expiatorio
carpeta2 = "Imagenes/"
# Si no existe, la creo
makedirs(carpeta2, exist_ok=True)

#%%

# Calculamos la cantidad de imagenes de cada clase
query = """
            SELECT label, COUNT(*) AS cantidad 
            FROM imagenes 
            GROUP BY label
        """
imagenes_cantidades = dd.sql(query).df()

#%%
# Crear mapa de calor para cada label

imagenes_por_label = {}

for i in range(10):
    query = f"""
                SELECT * 
                FROM imagenes 
                WHERE label =  {i}
            """

    imagenes_por_label[i] = dd.sql(query).df()

    nombre_i = clases[clases["label"] == i]["nombre"].iloc[0]

    pixeles_label_i = imagenes_por_label[i].iloc[:, 1:]
    suma_label_i = pixeles_label_i.sum(axis=0).values
    matriz_suma_label_i = np.array(suma_label_i).reshape((28, 28))
    plt.figure(figsize=(6, 5))
    plt.imshow(matriz_suma_label_i, cmap='viridis') 
    plt.colorbar(label='Suma total del trazo')
    plt.title(f'Label {i}: {nombre_i}')
    plt.axis('off')
    plt.savefig(carpeta2+f"mapa_calor_{nombre_i}.png")
    plt.close()
    
#%%%

# Mapa de calor de todas las imágenes

pixeles= imagenes.iloc[:, 1:]
suma = pixeles.sum(axis=0).values
matriz_suma = np.array(suma).reshape((28, 28))
plt.figure(figsize=(6, 5))
plt.imshow(matriz_suma, cmap='viridis') 
plt.colorbar(label='Suma total del trazo')
plt.title('Mapa de Calor: Suma de todos los dibujos')
plt.axis('off')
plt.savefig(carpeta2+"mapa_calor_todas.png")
plt.close()

# Cargar imagenes de casa

imagenes_casa = imagenes_por_label[9]
"""
for i in range(30):
    img_casa = np.array(imagenes_casa.iloc[i, 1:]).reshape((28, 28))
    plt.imshow(img_casa, cmap='gray')
    plt.show()
"""

#%%%
#Cargar imagenes de estrellas

imagenes_estrella = imagenes_por_label[6]
#imagen 3 con forma de estrella
"""
for i in range(30):
    img_estrella = np.array(imagenes_estrella.iloc[i, 1:]).reshape((28, 28))
    plt.imshow(img_estrella, cmap='gray')
    plt.show()
"""
#%%
#Cargar imagenes de cuadrados

imagenes_cuadrado = imagenes_por_label[2]
#Imagen 3 con forma de cuadrado
"""
for i in range(30):
    img_cuadrado = np.array(imagenes_cuadrado.iloc[i, 1:]).reshape((28, 28))
    plt.imshow(img_cuadrado, cmap='gray')
    plt.show()
"""

#%%
#Cargar imagenes de peces

imagenes_peces = imagenes_por_label[3]
"""
for i in range(30):
    img_pez = np.array(imagenes_peces.iloc[i, 1:]).reshape((28, 28))
    plt.imshow(img_pez, cmap='gray')
    plt.show()
"""  

#%%

# Para cargar cualquier imagen:
#    img = np.array(imagenes.iloc[26, 1:]).reshape((28, 28))
#    plt.imshow(img, cmap='gray')
#    plt.show()

#%%
"""
2-Clasificación binaria
a) A partir del dataframe original, construir un nuevo dataframe que contenga
sólo al subconjunto de imágenes correspondientes a las clases 2 y 9. Sobre
este subconjunto de datos, analizar cuántas muestras se tienen y determinar
si está balanceado con respecto a las dos clases a predecir.
"""

pd_casa_cuadrado = pd.concat([imagenes_casa, imagenes_cuadrado])
query = """
            SELECT label, COUNT(*) AS cantidad 
            FROM pd_casa_cuadrado 
            GROUP BY label
        """
cantidad_cuadrados_casas = dd.sql(query).df()

#%%
"""
c) Separar los datos en conjuntos de train y test.
"""
X = pd_casa_cuadrado.iloc[:, 1:]
Y = pd_casa_cuadrado["label"]
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=semilla)
#%%
"""
d) Ajustar un modelo de KNN sobre los datos de entrenamiento utilizando una
cantidad reducida de atributos (por ejemplo, 3). Probar con distintos
conjuntos de atributos seleccionados a partir del análisis exploratorio -por
ejemplo, varios subconjuntos distintos de 3 atributos si se eligió ese número-
y comparar los resultados obtenidos. Repetir el análisis utilizando diferentes
cantidades de atributos. Para comparar los resultados de cada modelo usar
el conjunto de test generado en el punto anterior y las métricas elegidas en el
inciso b.
e) Comparar modelos de KNN utilizando distintos atributos y distintos valores de
k (vecinos). Para el análisis de los resultados, tener en cuenta las métricas
de evaluación utilizadas y la cantidad de atributos utilizados.
"""

# Definimos matriz_suma_cuadrado y matriz_suma_casa

pixeles_cuadrado = imagenes_cuadrado.iloc[:, 1:]
suma_cuadrado = pixeles_cuadrado.sum(axis=0).values
matriz_suma_cuadrado = np.array(suma_cuadrado).reshape((28, 28))

pixeles_casa = imagenes_casa.iloc[:, 1:]
suma_casa = pixeles_casa.sum(axis=0).values
matriz_suma_casa = np.array(suma_casa).reshape((28, 28))

# Restamos las matrices para ver los pixeles que no se cancelan y no son comunes entre ellos
# Asi podemos ver los pixeles que mas representan a un dibujo y no tanto al otro
matriz_final = matriz_suma_cuadrado - matriz_suma_casa
matriz_plana = matriz_final.reshape(1, -1)
# Vemos los pixeles con valor mas alto y mas bajo
indices_ordenados = np.argsort(matriz_plana, axis=1)
top3_max = indices_ordenados[0, -3:][::-1]
top3_min = indices_ordenados[0, :3]

# Grafico de la resta de matrices
plt.figure(figsize=(6, 5))
plt.imshow(matriz_final, cmap='viridis') 
plt.colorbar(label='Suma total del trazo')
plt.title('Resta del mapa de calor de cuadrado por el de casa')
plt.axis('off')
plt.savefig(carpeta2+"mapa_calor_cuadrado_menos_casa.png")
plt.close()

# Agregamos string pixel a los máximos y mínimos
lista_pixeles_maximos = []
lista_pixeles_minimos = []
for i in range(3):
    lista_pixeles_maximos.append(f"pixel{top3_max[i]}")
    lista_pixeles_minimos.append(f"pixel{top3_min[i]}")
maximos_minimos_juntos = lista_pixeles_maximos + lista_pixeles_minimos

# Atributos a evaluar por el modelo
# Elegimos ciertos píxeles dependiendo lo visto previamente en el análisis exploratorio
subconcjunto_pixeles = {"pixeles_techo" : ["pixel121", "pixel147", "pixel174"],
                        "pixel_lado_arriba_cuadrado": ["pixel47", "pixel48", "pixel49","pixel46", "pixel50"],
                        "vertice_izquierdo_triangulo_casa": ["pixel229", "pixel257", "pixel285", "pixel313"],
                        "pixeles_maximos": lista_pixeles_maximos,
                        "pixeles_minimos": lista_pixeles_minimos,
                        "pixeles_maximos_minimos": maximos_minimos_juntos,
                        "pixeles_vertices_triangulo": ["pixel313", "pixel326", "pixel123"]
                        }

res = []
# Variamos los vecinos para comparar las métricas (accuracy y matriz de confusion)
for k in range(5,16):
    # Iteramos sobre los conjuntos de pixeles
    for nombre, atributos in subconcjunto_pixeles.items():
        # Nos quedamos unicamente con esos que seleccionamos
        X_train_sub = X_train[atributos]
        X_test_sub = X_test[atributos]
        
        knn = KNeighborsClassifier(n_neighbors=k)
        knn.fit(X_train_sub, Y_train)
        Y_pred = knn.predict(X_test_sub)
        
        # Agregamos al DataFrame res el intento con distintos parametros
        cant_pixeles = len(atributos)
        accuracy = accuracy_score(Y_test, Y_pred)
        confusion = confusion_matrix(Y_test, Y_pred)
        res.append({"subconjunto": nombre,
                    "accuracy": accuracy,
                    "confusion": confusion,
                    "cant_pixeles": cant_pixeles,
                    "k_vecinos": k})
df = pd.DataFrame(res)
# Lo filtramos segun el accuracy
resultados = df.sort_values(by='accuracy', ascending=False)
resultados.to_csv("analisis_knn_1.csv", index=False)

# Graficamos subconjunto contra k vecinos
df['subconjunto_label'] = df['subconjunto'] + " (" + df['cant_pixeles'].astype(str) + " px)"
pivot = df.pivot(index='subconjunto_label', columns='k_vecinos', values='accuracy')
plt.figure(figsize=(12, 7))
sns.heatmap(pivot, annot=True, fmt=".3f", cmap="YlGnBu", cbar_kws={'label': 'Accuracy'})
plt.title('Accuracy de KNN en test según Subconjunto de Píxeles y cantidad de vecinos (k)')
plt.ylabel('Subconjunto de Píxeles')
plt.xlabel('k (vecinos)')
plt.tight_layout()
plt.savefig(carpeta2 + 'matriz_knn_accuracy.png')
plt.close()

query = """
        SELECT 
            subconjunto AS Subconjunto,
            cant_pixeles AS Píxeles,
            MIN(k_vecinos) FILTER (
                WHERE accuracy = (
                    SELECT MAX(r2.accuracy)
                    FROM resultados r2
                    WHERE r2.subconjunto = resultados.subconjunto
                )
            ) AS 'Mejor k',
            ROUND(MAX(accuracy), 3) AS 'Mejor Accuracy',
            CONCAT(
                ROUND(MIN(accuracy) FILTER (WHERE k_vecinos BETWEEN 5 AND 15), 3),
                ' - ',
                ROUND(MAX(accuracy) FILTER (WHERE k_vecinos BETWEEN 5 AND 15), 3)
            ) AS Rango
        FROM resultados
        GROUP BY subconjunto, cant_pixeles
        ORDER BY "Mejor Accuracy" DESC;
        """
df_res = dd.sql(query).df()
df_res.to_csv("analisis_knn_2.csv", index=False)


#%%
"""
a) Separar el conjunto de datos en desarrollo (dev) y control (held-out). 
    Para el inciso c, utilizar únicamente el conjunto de datos dev. 
    Dejar apartado el conjunto held-out en este inciso. 
"""

X = imagenes.iloc[:, 1:]
Y = imagenes["label"]

X_dev, X_heldout, Y_dev, Y_heldout = train_test_split(
    X, Y, test_size=0.1, random_state=semilla, stratify=Y)

#%%
"""
c) Realizar un experimento para comparar y seleccionar árboles de decisión
con distintos hiperparámetros, incluyendo distintas profundidades (limitarse a
profundidades entre 1 y 10). Para esto, utilizar validación cruzada con k-fold.
¿Cuál fue el mejor modelo? Documentar cuál es la mejor configuración de
hiperparámetros, y qué desempeño tiene según las métricas elegidas en el
inciso b.
d) Entrenar el modelo elegido a partir del inciso previo en todo el conjunto de
desarrollo. Utilizarlo para predecir las clases en el conjunto held-out y
reportar el desempeño.
"""
# Posibles alturas
alturas = [1,2,3,4,5,6,7,8,9,10]

# Hacer kFold

# Decidimos realizar una partición del conjunto en 5 folds disjuntos del mismo tamaño.
# Probamos también con otros valores de k pero decidimos quedarnos con 5 pues las accuracy's obtenidas eran similares.
nsplits = 5
kf = KFold(n_splits=nsplits, random_state=semilla, shuffle=True)
resultados_accuracy = np.zeros((nsplits, len(alturas)))
# F1 por clase: una matriz (alturas x clases) para cada fold
etiquetas = np.arange(10)   # las clases: 0, 1, ..., 9
resultados_f1_clase = np.zeros((nsplits, len(alturas), len(etiquetas)))

# Entrenar sobre los distintos splits y distintas alturas
for i, (train_index, test_index) in enumerate(kf.split(X_dev)):

    kf_X_train, kf_X_test = X_dev.iloc[train_index], X_dev.iloc[test_index]
    kf_y_train, kf_y_test = Y_dev.iloc[train_index], Y_dev.iloc[test_index]
    
    for j, hmax in enumerate(alturas):
        
        arbol = tree.DecisionTreeClassifier(max_depth = hmax, random_state=semilla)
        arbol.fit(kf_X_train, kf_y_train)
        pred = arbol.predict(kf_X_test)
        
        resultados_accuracy[i, j] = accuracy_score(kf_y_test,pred)
        # average=None devuelve un F1 para cada clase, en el orden de 'labels'
        resultados_f1_clase[i, j, :] = f1_score(kf_y_test, pred, labels=etiquetas,
                                                average=None, zero_division=0)
        
scores_promedio = resultados_accuracy.mean(axis = 0)
# Promediamos sobre los folds: fila k = altura, columna c = clase
matriz_f1 = resultados_f1_clase.mean(axis=0)

for i,e in enumerate(alturas):
    print(f'Score promedio del modelo con hmax = {e}: {scores_promedio[i]:.4f}')
    
mejor_indice = np.argmax(scores_promedio)
mejor_hmax = alturas[mejor_indice]
print(f"Mejor Altura del árbol: {mejor_hmax}")
    
# Entrenar sobre el dev total y predecir el heldout
arbol_elegido = tree.DecisionTreeClassifier(max_depth = mejor_hmax, random_state=semilla)
arbol_elegido.fit(X_dev, Y_dev)
y_pred = arbol_elegido.predict(X_heldout)


score_arbol_elegido_heldout_accuracy = accuracy_score(Y_heldout, y_pred)
score_arbol_elegido_heldout_f1_score = f1_score(Y_heldout, y_pred,labels=etiquetas,
                                                average=None, zero_division=0)

res_f1_heldout = {}
for i in range(len(score_arbol_elegido_heldout_f1_score)):
    nombre_i = clases[clases["label"] == i]["nombre"].iloc[0]
    res_f1_heldout[nombre_i] = float(score_arbol_elegido_heldout_f1_score[i])


print(f"Accuracy en el Held out: {score_arbol_elegido_heldout_accuracy}")
print(f"F1 Score por clase en el held out: {res_f1_heldout}")



# Graficamos la accuracy según la altura de los árboles
accuracy_promedio = resultados_accuracy.mean(axis=0)   # una accuracy por altura
accuracy_desvio = resultados_accuracy.std(axis=0)

plt.figure(figsize=(8, 5))
plt.plot(alturas, accuracy_promedio, marker='o')
plt.fill_between(alturas, accuracy_promedio - accuracy_desvio,
                 accuracy_promedio + accuracy_desvio, alpha=0.2)
plt.xticks(alturas)
plt.xlabel("Profundidad máxima del árbol")
plt.ylabel("Accuracy promedio (5 folds)")
plt.title("Accuracy según la profundidad del árbol")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(carpeta2 + "accuracy_vs_profundidad.png", dpi=150)
plt.close()

# Graficamos la matriz de confusion
nombres_clases = clases.sort_values('label')['nombre'].tolist()
cm = confusion_matrix(Y_heldout, y_pred)
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=nombres_clases, yticklabels=nombres_clases)
plt.xlabel('Clase Predicha')
plt.ylabel('Clase Real')
plt.title('Matriz de Confusión en Held-out')
plt.tight_layout()
plt.savefig(carpeta2 + "matriz_confusion_heldout.png")
plt.close()


# Graficamos los resultados de f1_score por clase y por altura del arbol
df_f1 = pd.DataFrame(matriz_f1, index=alturas, columns=clases)
df_f1.index.name = "altura"
df_f1.columns.name = "clase"

fig, ax = plt.subplots(figsize=(10, 6))
im = ax.imshow(matriz_f1, cmap="viridis", vmin=0, vmax=1, aspect="auto")
ax.set_xticks(range(len(clases)))
ax.set_xticklabels([f"{c}\n{nombres_clases[c]}" for c in etiquetas], fontsize=9)
ax.set_yticks(range(len(alturas)))
ax.set_yticklabels(alturas)
ax.set_xlabel("Clase")
ax.set_ylabel("Altura máxima del árbol")
ax.set_title("F1 score por clase según la altura del árbol (promedio de 5 folds)")
for k in range(len(alturas)):
    for c in range(len(clases)):
        v = matriz_f1[k, c]
        ax.text(c, k, f"{v:.2f}", ha="center", va="center", fontsize=8,
                color="black" if v > 0.6 else "white")
fig.colorbar(im, ax=ax, label="F1 score")
plt.tight_layout()
plt.savefig(carpeta2 + "f1_por_clase_y_altura.png", dpi=150)
plt.close()
#%%
"""
e. (Estimación del desempeño) Utilizar el modelo del inciso anterior para
predecir la clase de cada una de las imágenes del conjunto de evaluación de
la cátedra, y entregar esas predicciones (ver "Acerca de la entrega"). La
cátedra tiene las clases verdaderas de estas imágenes y va a calcular la
accuracy real de su modelo sobre ellas (en este inciso se usa la accuracy,
independientemente de las métricas elegidas en el inciso b). Antes de
conocer ese resultado, ustedes deben responder: ¿Qué accuracy esperan
que tenga su modelo sobre el conjunto de evaluación de la cátedra? Reportar
un único valor y justificar cómo lo obtuvieron: ¿Sobre qué datos lo
calcularon? ¿Por qué creen que ese valor representa bien lo que va a pasar
con imágenes que el modelo nunca vió? ¿Esperan que la accuracy real sea
mayor, menor o parecida a la que obtuvieron durante la selección del modelo
(inciso c)? ¿Por qué?
"""
ids = df_evaluacion.iloc[:, 0]
X_evaluacion = df_evaluacion.iloc[:, 1:]
predicciones_finales = arbol_elegido.predict(X_evaluacion)
df_entrega = pd.DataFrame({
    'id': ids,
    'label': predicciones_finales
})
df_entrega.to_csv("TP-02-0.7717-LLT.csv", index=False)