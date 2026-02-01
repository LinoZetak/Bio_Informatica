import json
import pandas as pd
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

# Cargar datos (reutilizando la lógica que ya validamos)
record = SeqIO.read("ecoli_genoma.gb", "genbank")
secuencia = str(record.seq).upper()

# Consolidar estadísticas
stats = {
    "organismo": record.annotations.get("source", "Desconocido"),
    "longitud_bp": len(secuencia),
    "contenido_gc": round(gc_fraction(secuencia) * 100, 2),
    "total_genes": len([f for f in record.features if f.type.lower() == "gene"]),
    "total_cds": len([f for f in record.features if f.type.upper() == "CDS"]),
    "conteo_atg": secuencia.count("ATG"),
    "stop_codons": {
        "TAA": secuencia.count("TAA"),
        "TAG": secuencia.count("TAG"),
        "TGA": secuencia.count("TGA")
    }
}

# 1. Exportar a JSON (Ideal para aplicaciones web/IA)
with open("resultados_finales.json", "w") as jf:
    json.dump(stats, jf, indent=4)

# 2. Exportar a CSV (Ideal para Excel/Estadística)
df = pd.DataFrame([stats])
df.to_csv("resultados_finales.csv", index=False)

print("¡Archivos generados con éxito: resultados_finales.json y resultados_finales.csv!")
