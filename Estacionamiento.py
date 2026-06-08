import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

# Calcula el valor a pagar
def calcular():
    try:
        horas = float(entry.get())

        # Validar entrada
        if horas < 0:
            raise ValueError

        # Tarifa base
        tarifa = horas * 2

        # Aplicar descuentos
        if horas > 10:
            tarifa *= 0.80
        elif horas > 5:
            tarifa *= 0.90

        resultado.config(text=f"Total a pagar: ${tarifa:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Ingrese un número válido")

# Muestra una gráfica de ejemplo
def mostrar_grafica():

    horas = list(range(1, 13))
    tarifas = []

    for h in horas:

        total = h * 2

        if h > 10:
            total *= 0.80
        elif h > 5:
            total *= 0.90

        tarifas.append(total)

    # Crear gráfica
    plt.plot(horas, tarifas, marker="o")
    plt.title("Tarifa según horas estacionadas")
    plt.xlabel("Horas")
    plt.ylabel("Costo ($)")
    plt.grid(True)
    plt.show()

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Sistema de Estacionamiento")
ventana.geometry("300x200")

# Etiqueta y entrada de datos
tk.Label(ventana, text="Horas estacionadas:").pack(pady=5)

entry = tk.Entry(ventana)
entry.pack()

# Botón para calcular
tk.Button(
    ventana,
    text="Calcular",
    command=calcular
).pack(pady=5)

# Botón para mostrar gráfica
tk.Button(
    ventana,
    text="Ver gráfica",
    command=mostrar_grafica
).pack(pady=5)

# Mostrar resultado
resultado = tk.Label(ventana, text="")
resultado.pack(pady=10)

# Ejecutar ventana
ventana.mainloop()
