
# EJEMPLO DE SPLIT
def convertir_texto_a_lista():
    texto= "Vamos a convertir este texto en una lista. cada palabra sera un elemento"
    lista = texto.split(" ")
    print(lista)

# EJEMPLO REVERSO
def organizar_desc():
    edades = [1, 4, 5, 6, 8, 12, 14, 22, 34, 67]
    print(edades)
    # volteamos la lista para que aparezcan en orden descentente
    edades.reverse()
    print(f"La lista en orden descendente es: {edades}");

# EJEMPLO DE get()
def get_names():
    usuarios = [{"name":"Laura", "apellido":"Tejada", "edad":17, "curso":"1102"}, 
                {"name":"Santiago", "apellido":"Tejada", "edad":13, "curso":"702"},
                {"name":"Camilo", "apellido":"Tejada", "edad":26, "curso":"N/A"}]
    names = []
    for usuario in usuarios:
        names.append(usuario.get("name"))

    print(f"Los nombres de los usuarios son: {names}")

# EJEMPLO CON MAX
def obtener_la_edad_nayor():
    edades = [1, 4, 5, 6, 8, 12, 14, 22, 34, 67]
    print(edades)
    print(f"La edad mayor es: {max(edades)}")

#EJEMPLO COM stript()
def limpiar_texto(texto):
    print(f"Texto original {texto}")
    txtLimpio = texto.strip()
    print(f"Texto limpio: {txtLimpio}")

#EJEMPLO CON LEN
def get_longitud_palabras():
    palabras=input("Ingrese 3 palabras separadas por coma: ")
    listaP = palabras.split(",")
    for palabra in listaP:
        print(f"La longitud de la palabra {palabra} es : {len(palabra)}")

convertir_texto_a_lista()
organizar_desc()
get_names()
obtener_la_edad_nayor()
limpiar_texto("     prueba del uso de strip             ")
get_longitud_palabras()