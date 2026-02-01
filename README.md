# Análisis Genómico de E. coli K-12 MG1655 en AWS

Este proyecto realiza un análisis bioinformático completo del genoma de *Escherichia coli* utilizando Python y BioPython sobre una infraestructura de Amazon Web Services (EC2).

## 🚀 Características
- **Descarga Automatizada:** Conexión vía Entrez API al NCBI.
- **Análisis de Codones:** Identificación de codones de inicio (ATG) y terminación (TAA, TAG, TGA).
- **Validación Genómica:** Cálculo de contenido GC y densidad génica.
- **Exportación Profesional:** Generación de reportes en formatos JSON y CSV.

## 📊 Resultados Obtenidos
- **Longitud del Genoma:** 4.64 Mbp.
- **Contenido GC:** 50.79% (Validado contra estándar de 50.8%).
- **Total de Genes:** 4,651.
- **Total de CDS:** 4,318.

## 🛠️ Instalación y Uso
1. Clonar el repositorio.
2. Crear entorno virtual: `python3 -m venv venv`.
3. Instalar dependencias: `pip install biopython pandas matplotlib`.
4. Ejecutar `python descarga_genoma.py` y luego los scripts de análisis.

## 🧠 Validación Crítica (IA)
Se compararon los resultados con modelos de lenguaje para discutir la discrepancia entre el número de codones ATG (76,282) y los genes funcionales (4,651), concluyendo la importancia de los marcos de lectura (ORF) y secuencias promotoras.

