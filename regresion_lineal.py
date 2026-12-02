import numpy as np
import matplotlib.pyplot as plt

# 1. Definición de las matrices del modelo
# Matriz X: Primera columna de 1s para el intercepto (b), segunda columna con temperaturas en Celsius
X = np.array([
    [1, 35],
    [1, 40],
    [1, 45],
    [1, 50],
    [1, 55],
    [1, 60]
])

# Matriz Y: Horas de vida útil restantes
Y = np.array([1200, 1050, 900, 750, 600, 450])

# 2. Ajuste del modelo mediante Álgebra Lineal (Ecuación Normal)
# beta = (X^T * X)^(-1) * X^T * Y
Xt_X = np.dot(X.T, X)
Xt_Y = np.dot(X.T, Y)
beta = np.dot(np.linalg.inv(Xt_X), Xt_Y)

b = beta[0]  # Intercepto (b)
a = beta[1]  # Pendiente (a)

print("=== Resultados del Modelo ===")
print(f"Coeficiente b (Intercepto): {b:.4f}")
print(f"Coeficiente a (Pendiente): {a:.4f}")
print(f"Ecuación obtenida: Y = {b:.2f} + ({a:.2f}) * x\n")

# 3. Interacción con el usuario (Predicción)
try:
    temp_usuario = float(input("Ingrese la temperatura en grados Celsius para estimar las horas restantes: "))
    horas_estimadas = b + a * temp_usuario
    print(f"\nPara una temperatura de {temp_usuario:.1f}°C, las horas restantes estimadas son: {horas_estimadas:.2f} horas.\n")
except ValueError:
    print("Por favor, ingrese un número válido.")
    temp_usuario = None

# 4. Graficar los datos y la recta ajustada
plt.figure(figsize=(8, 5))
plt.scatter(X[:, 1], Y, color='red', label='Datos hipotéticos', zorder=5)

# Línea de regresión
x_vals = np.linspace(30, 65, 100)
y_vals = b + a * x_vals
plt.plot(x_vals, y_vals, color='blue', label=f'Recta ajustada: Y = {b:.1f} + ({a:.1f})*X')

# Si el usuario ingresó un valor, lo destacamos en la gráfica
if temp_usuario is not None:
    plt.scatter(temp_usuario, horas_estimadas, color='green', marker='x', s=150, linewidths=3, label=f'Predicción ({temp_usuario}°C)', zorder=6)

plt.title('Regresión Lineal Simple: Temperatura vs Horas Restantes')
plt.xlabel('Temperatura (°C)')
plt.ylabel('Horas Restantes')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()
