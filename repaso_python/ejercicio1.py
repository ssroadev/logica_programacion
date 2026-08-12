def count_words(cadena):
    palabras = cadena.split(" ")
    print(palabras)
    frecuencias = {}
    for palabra in palabras:
        if palabra in frecuencias:
            frecuencias[palabra] += 1
        else:
            frecuencias[palabra] = 1
    return frecuencias

def more_frecuency(frecuencias):
    if not frecuencias:
        return None, 0 
        
    palabra_max = None
    frecuencia_max = -1
    
    for palabra, frecuencia in frecuencias.items():
        if frecuencia > frecuencia_max:
            frecuencia_max = frecuencia
            palabra_max = palabra
            
    return (palabra_max, frecuencia_max)

cadena = input("Ingrese un texto:")
diccionario_frecuencias = count_words(cadena)

resultado = more_frecuency(diccionario_frecuencias)
print(resultado)
