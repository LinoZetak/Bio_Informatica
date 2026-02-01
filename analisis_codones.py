from Bio import SeqIO

record = SeqIO.read("ecoli_genoma.gb", "genbank")
# Convertimos el objeto Seq a string de Python para el conteo
secuencia = str(record.seq).upper() 

total_atg = secuencia.count("ATG")
longitud_kb = len(secuencia) / 1000
densidad_atg = total_atg / longitud_kb

# Contar genes
genes_anotados = [f for f in record.features if f.type == "gene"]

print(f"Total ATG: {total_atg}")
print(f"Densidad: {densidad_atg:.2f} ATG/kb")
print(f"Genes oficiales: {len(genes_anotados)}")
