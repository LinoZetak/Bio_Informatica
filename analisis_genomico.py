from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

record = SeqIO.read("ecoli_genoma.gb", "genbank")
secuencia = record.seq

# 1. GC sigue igual (esto funcionó perfecto)
porcentaje_gc = gc_fraction(secuencia) * 100

# 2. Análisis de CDS (Mejorado para detectar 'CDS' o 'cds')
cds_features = [f for f in record.features if f.type.upper() == "CDS"]
num_cds = len(cds_features)

# 3. Análisis de Genes (etiqueta 'gene')
gene_features = [f for f in record.features if f.type.lower() == "gene"]
num_genes = len(gene_features)

# 4. Calcular tamaños
tamanos_cds = [len(f.location) for f in cds_features]
promedio_tamano = sum(tamanos_cds) / num_cds if num_cds > 0 else 0

print("--- VALIDACIÓN GENÓMICA CORREGIDA ---")
print(f"Contenido GC total: {porcentaje_gc:.2f}%")
print(f"Total Genes anotados: {num_genes}")
print(f"Total CDS (Proteínas): {num_cds}")
print(f"Tamaño promedio de CDS: {promedio_tamano:.2f} pb")

print("\n--- COMPARACIÓN CON ESTÁNDARES ---")
print(f"¿GC cercano a 50.8%?: {'SÍ' if 50.5 <= porcentaje_gc <= 51.1 else 'NO'}")
print(f"¿Genes cercanos a 4300?: {'SÍ' if 4000 <= num_genes <= 4700 else 'NO'}")
