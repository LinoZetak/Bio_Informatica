import matplotlib.pyplot as plt
import seaborn as sns

# Datos obtenidos
codones = ['TAA', 'TAG', 'TGA']
conteos = [68858, 27254, 83532]

# Configuración de estilo
plt.figure(figsize=(10, 6))
sns.set_theme(style="whitegrid")

# Crear gráfico de barras
ax = sns.barplot(x=codones, y=conteos, palette="viridis")

# Añadir etiquetas y título
plt.title('Distribución de Tripletas de Terminación en E. coli K-12', fontsize=15)
plt.xlabel('Codón', fontsize=12)
plt.ylabel('Frecuencia Total en el Genoma', fontsize=12)

# Añadir los valores encima de las barras
for p in ax.patches:
    ax.annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2., p.get_height()),
                ha = 'center', va = 'center', xytext = (0, 9), textcoords = 'offset points')

# Guardar el gráfico
plt.savefig('distribucion_codones.png')
print("¡Éxito! El gráfico ha sido guardado como 'distribucion_codones.png'")
