from Bio import SeqIO
import pandas as pd

record = SeqIO.read("ecoli_genoma.gb", "genbank")
secuencia = str(record.seq).upper()

# Definir los codones de terminación
stop_codons = ["TAA", "TAG", "TGA"]
resultados = {}

print("--- ANÁLISIS DE CODONES DE TERMINACIÓN ---")
for codon in stop_codons:
    conteo = secuencia.count(codon)
    resultados[codon] = conteo
    print(f"Codón {codon}: {conteo}")

# Calcular proporciones relativas
total_stops = sum(resultados.values())
print(f"\nTotal de tripletas de terminación: {total_stops}")

for codon, conteo in resultados.items():
    porcentaje = (conteo / total_stops) * 100
    print(f"Proporción de {codon}: {porcentaje:.2f}%")

# Tip científico para tu discusión:
# En E. coli, TAA es el codón de terminación más frecuente en genes altamente expresados.
