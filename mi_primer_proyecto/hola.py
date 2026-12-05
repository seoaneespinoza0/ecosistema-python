import pandas as pd
import matplotlib.pyplot as plt

# Datos de ejemplo empresarial
datos = {
    "Mes": ["Enero", "Febrero", "Marzo", "Abril", "Mayo"],
    "Ingresos": [15000, 18000, 16500, 22000, 25000],
    "Gastos": [9000, 10000, 9500, 12000, 13000]
}

# Crear tabla de datos
df = pd.DataFrame(datos)

# Calcular utilidad
df["Utilidad"] = df["Ingresos"] - df["Gastos"]

print("\nREPORTE FINANCIERO")
print(df)

# Crear gráfico
df.plot(x="Mes", y=["Ingresos", "Gastos", "Utilidad"],

       kind="bar", figsize=(10, 5))

plt.title("Análisis financiero mensual")
plt.ylabel("Importe")
plt.tight_layout()
plt.show()