import os
from Bio import Entrez, SeqIO

Entrez.email = "tu_correo@ejemplo.com" 
ID_ACCESO = "NC_000913.3"
ARCHIVO_SALIDA = "ecoli_genoma.gb"

def descargar_genoma():
    print(f"Descargando genoma completo (incluyendo secuencia)...")
    try:
        # Usamos gbwithparts para obtener TODO el genoma
        handle = Entrez.efetch(
            db="nucleotide", 
            id=ID_ACCESO, 
            rettype="gbwithparts", 
            retmode="text"
        )
        with open(ARCHIVO_SALIDA, "w") as f:
            f.write(handle.read())
        handle.close()
        
        # Verificación inmediata del contenido
        record = SeqIO.read(ARCHIVO_SALIDA, "genbank")
        if len(record.seq) > 0:
            print(f"¡Éxito! Secuencia cargada: {len(record.seq)} pb.")
        else:
            print("ADVERTENCIA: La secuencia sigue apareciendo vacía.")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    descargar_genoma()
