import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# DEFINICIÓN DE PARÁMETROS LÍMITE DE OPERACIÓN CORREGIDOS
TEMP_MINIMA = -15.0
TEMP_MAXIMA = 75.0

# =====================================================================
# 1. GENERACIÓN DE LOS 1000 DATOS SINTÉTICOS DINÁMICOS
# =====================================================================
# Generamos los 1000 datos de forma aleatoria en el nuevo rango de -15 a 75
n_muestras = 1000
temperaturas = np.random.uniform(TEMP_MINIMA, TEMP_MAXIMA, n_muestras)

# Relación lineal de base para mantener consistencia: Y = 2250 - 30 * Temp
ruido = 0  # Sin ruido para mantener el ajuste perfecto del modelo matemático
horas_vida = 2250 - 30 * temperaturas + ruido

# Matriz X: Primera columna de 1s para el intercepto (b), segunda columna con temperaturas
X = np.column_stack((np.ones(n_muestras), temperaturas))

# Matriz Y: Horas de vida útil restantes
Y = horas_vida

# =====================================================================
# 2. AJUSTE DEL MODELO MEDIANTE ÁLGEBRA LINEAL (ECUACIÓN NORMAL)
# =====================================================================
Xt_X = np.dot(X.T, X)
Xt_Y = np.dot(X.T, Y)
beta = np.dot(np.linalg.inv(Xt_X), Xt_Y)

b = beta[0]  # Intercepto (b)
a = beta[1]  # Pendiente (a)

print("=== Resultados del Modelo (1000 datos dinámicos) ===")
print(f"Coeficiente b (Intercepto): {b:.4f}")
print(f"Coeficiente a (Pendiente): {a:.4f}")
print(f"Ecuación obtenida: Y = {b:.2f} + ({a:.2f}) * x\n")

# =====================================================================
# 3. INTERACCIÓN CON EL USUARIO (PREDICCIÓN CON NUEVOS LÍMITES)
# =====================================================================
temp_usuario = None
try:
    temp_usuario = float(input(f"Ingrese la temperatura en grados Celsius (Rango permitido [{TEMP_MINIMA} - {TEMP_MAXIMA}]): "))
    if temp_usuario < TEMP_MINIMA:
        print("\nError: La temperatura mínima estándar que soporta un motor eléctrico industrial es de -15°C\n")
        temp_usuario = None
    elif temp_usuario > TEMP_MAXIMA:
        print(f"\n[ERROR]: La temperatura máxima permitida es de {TEMP_MAXIMA}°C. Rango permitido: [{TEMP_MINIMA}°C - {TEMP_MAXIMA}°C].\n")
        temp_usuario = None
    else:
        horas_estimadas = b + a * temp_usuario
        print(f"\nPara una temperatura de {temp_usuario:.2f}°C, las horas restantes estimadas son: {horas_estimadas:.2f} horas.\n")
except ValueError:
    print("Por favor, ingrese un número válido.")
    temp_usuario = None

# =====================================================================
# 4. GRAFICAR LOS DATOS Y LA RECTA AJUSTADA EXTENDIDA
# =====================================================================
plt.figure(figsize=(10, 6))
# Graficar los 1000 datos sintéticos generados de forma aleatoria
plt.scatter(temperaturas, horas_vida, color='lightcoral', alpha=0.5, label='Datos sintéticos (n=1000)', zorder=4)

# Determinamos el rango del eje X para que la línea se dibuje hasta interceptar el valor del usuario
if temp_usuario is not None:
    min_x_grafica = min(TEMP_MINIMA, temp_usuario - 5)
    max_x_grafica = max(TEMP_MAXIMA, temp_usuario + 5)
else:
    min_x_grafica = TEMP_MINIMA
    max_x_grafica = TEMP_MAXIMA

x_vals = np.linspace(min_x_grafica, max_x_grafica, 100)
y_vals = b + a * x_vals
plt.plot(x_vals, y_vals, color='blue', linewidth=2.5, label=f'Recta ajustada: Y = {b:.2f} + ({a:.2f})*X')

# Resaltar la predicción del usuario si es válida
if temp_usuario is not None:
    plt.scatter(temp_usuario, horas_estimadas, color='green', marker='x', s=150, linewidths=3, label=f'Predicción ({temp_usuario:.2f}°C)', zorder=6)
    # Dibujar líneas de proyección discontinuas hacia los ejes
    plt.axvline(x=temp_usuario, color='green', linestyle=':', alpha=0.7)
    plt.axhline(y=horas_estimadas, color='green', linestyle=':', alpha=0.7)

plt.title('Regresión Lineal Simple: Temperatura vs Horas Restantes (1000 Datos Sintéticos)')
plt.xlabel('Temperatura (°C)')
plt.ylabel('Horas Restantes')
plt.xlim(min_x_grafica, max_x_grafica)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()

# =====================================================================
# 5. GENERACIÓN DEL SET DE DATOS DE PRUEBA SINTÉTICO (15 REGISTROS)
# =====================================================================
n_pruebas = 15
# Generar temperaturas aleatorias dentro de los nuevos límites de operación (-15°C a 75°C)
temps_prueba = np.round(np.random.uniform(TEMP_MINIMA, TEMP_MAXIMA, n_pruebas), 2)

# Calcular horas usando la misma relación matemática exacta
horas_estimadas_prueba = np.round(b + a * temps_prueba, 2)

# Crear el DataFrame únicamente con las columnas de temperatura y horas
df_pruebas = pd.DataFrame({
    'Temperatura_C': temps_prueba,
    'Horas_Vida_Estimadas': horas_estimadas_prueba
})

# Guardar a un archivo CSV de prueba
file_path = '/content/datos_prueba_sinteticos.csv'
df_pruebas.to_csv(file_path, index=False)

print("\n=== Generación de Archivo de Pruebas ===")
print(f"¡Se han generado exitosamente {n_pruebas} nuevos registros de prueba aleatorios con los nuevos límites de temperatura!")
print(f"Archivo guardado con éxito en: {file_path}\n")
print("Vista previa de los 15 registros de prueba (dinámicos y exactos con el modelo):")
display(df_pruebas)
