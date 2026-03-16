import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Cargar datos
df = pd.read_csv('cat_limpio.csv', names=['nombre', 'metodo', 'periodo', 'radio', 'masa'])

# Constantes de la Tierra en unidades SI (aproximadas para densidad)
M_tierra_kg = 5.972e24
R_tierra_m = 6.371e6

# 1. Calcular densidad (Masa / Volumen)
# Masa y Radio están en unidades terrestres en el CSV
masa_kg = df['masa'] * M_tierra_kg
radio_m = df['radio'] * R_tierra_m
volumen_m3 = (4/3) * np.pi * (radio_m**3)

# Densidad en kg/m^3 (luego convertimos a g/cm^3 dividiendo por 1000)
df['densidad'] = (masa_kg / volumen_m3) / 1000

# 2. Crear el gráfico
plt.figure(figsize=(10, 6))
scatter = plt.scatter(df['masa'], df['radio'], c=df['densidad'], 
                      cmap='viridis', alpha=0.6, edgecolors='w')

# Escalas logarítmicas
plt.xscale('log')
plt.yscale('log')

# Etiquetas y Estética
plt.colorbar(scatter, label='Densidad ($g/cm^3$)')
plt.xlabel('Masa (Masas Terrestres)')
plt.ylabel('Radio (Radios Terrestres)')
plt.title('Relación Masa-Radio de Exoplanetas')
plt.grid(True, which="both", ls="-", alpha=0.2)

# Guardar imagen
plt.savefig('masa_radio.png')
print("Gráfico generado exitosamente: masa_radio.png")
