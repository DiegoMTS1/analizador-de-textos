STOP_WORDS = {"el", "la", "los", "las", "un", "una", "de", "del", "a", "al", "en", "y", "o", "que", "es", "se", "por", "para", "con", "no", "su"}
PUNTUACION = '.,;:!?¿¡()""'

def leer_texto():
    print("Pega tu texto (escribe 'FIN' en una línea nueva para terminar):")
    lineas = []
    while True:
        linea = input()
        if linea.strip().upper() == "FIN":
            break
        lineas.append(linea)
    return "\n".join(lineas)

def limpiar_texto(texto):
    texto = texto.lower()
    for signo in PUNTUACION:
        texto = texto.replace(signo, " ")
    return texto.strip()

def analizar_texto(texto_original):
    palabras = limpiar_texto(texto_original).split()
    total = len(palabras)
    if total == 0:
        return None  
    oraciones = sum(texto_original.count(s) for s in ".!?") or 1
    promedio = sum(len(p) for p in palabras) / total

    frec_general = {}
    frec_relevante = {}
    for p in palabras:
        frec_general[p] = frec_general.get(p, 0) + 1
        if p not in STOP_WORDS:
            frec_relevante[p] = frec_relevante.get(p, 0) + 1

    return {
        "chars_con": len(texto_original),
        "chars_sin": len("".join(texto_original.split())),
        "total": total,
        "oraciones": oraciones,
        "promedio": promedio,
        "frec_general": frec_general,
        "top_general": sorted(frec_general.items(), key=lambda x: x[1], reverse=True)[:5],
        "top_relevante": sorted(frec_relevante.items(), key=lambda x: x[1], reverse=True)[:5]
    }

def buscar(palabra, frec, total):
    limpia = limpiar_texto(palabra).split()
    if not limpia or total == 0:
        return 0, 0.0
    cantidad = frec.get(limpia[0], 0)
    return cantidad, (cantidad / total) * 100

def main():
    texto = leer_texto()
    datos = analizar_texto(texto)
    if not datos:
        print("No se encontraron palabras válidas.")
        return

    print(f"\nCaracteres: {datos['chars_con']} (con espacios) | {datos['chars_sin']} (sin espacios)")
    print(f"Palabras: {datos['total']} | Oraciones: {datos['oraciones']} | Promedio: {datos['promedio']:.2f} letras")
    print("Top 5 general:", datos["top_general"])
    print("Top 5 relevante:", datos["top_relevante"])

    while (consulta := input("\nBuscar palabra (Enter para salir): ").strip()):
        cant, pct = buscar(consulta, datos["frec_general"], datos["total"])
        print(f"Aparece {cant} veces ({pct:.2f}%).")

if __name__ == "__main__":
    main()