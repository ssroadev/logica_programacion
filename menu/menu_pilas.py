# Variables globales para controlar la pila y su tamaño máximo
pila = []
capacidad = 0

def crear_pila():
    # Inicializa una nueva pila con una capacidad máxima definida por el usuario.
    global pila, capacidad
    
    limite = int(input("Ingrese la capacidad máxima de la pila: "))
    if limite <= 0:
        print("La capacidad debe ser un número mayor a 0.")
        return
        
    capacidad = limite
    pila = []  # Reiniciamos la pila
    print(f"Pila creada exitosamente con capacidad para {capacidad} elementos.")

def imprimir_pila():
    # Muestra el contenido de la pila
    if not pila: # Valida que la pila contenga datos
        print("La pila está vacía.")
        return    
    print(f"Contenido de la pila {pila}")

def imprimir_cantidad():
    # Muestra la cantidad actual de elementos en la pila.
    print(f"Cantidad actual de elementos: {len(pila)} de {capacidad}")

def push():
    # Agrega un nuevo elemento al tope de la pila si hay espacio disponible.
    if capacidad == 0:
        print("Debe crear primero la pila (Opción 1) antes de agregar elementos.")
        return

    if len(pila) == capacidad:
        print("Error: La pila está llena.")
        return

    valor = int(input("Ingrese el número entero a apilar: "))
    pila.append(valor)
    print(f"Valor {valor} apilado correctamente.")

def pop():
    # Elimina y retorna el elemento que se encuentra en el tope de la pila.
    if not pila:
        print("Error: La pila está vacía.")
        return

    valor = pila.pop()
    print(f"Valor {valor} desapilado correctamente.")

def peek():
    # Consulta el elemento que está en el tope de la pila sin eliminarlo.
    if not pila:
        print("La pila está vacía. No hay elementos en el tope.")
        return

    valor = pila[-1]  # El índice -1 accede al último elemento insertado
    print(f"Elemento en el tope de la pila: {valor}")

def is_empty():
    # Verifica si la pila se encuentra sin elementos.
    esta_vacia = len(pila) == 0
    print(f"¿La pila está vacía?: {'Sí (True)' if esta_vacia else 'No (False)'}")

def is_full():
    # Verifica si la pila alcanzó su capacidad máxima.
    if capacidad == 0:
        print("La pila aún no ha sido creada.")
        return

    esta_llena = len(pila) == capacidad
    print(f"¿La pila está llena?: {'Sí (True)' if esta_llena else 'No (False)'}")

def mostrar_menu():
    print("\n" + "="*35)
    print("      GESTOR DE PILA")
    print("="*35)
    print("1. Crear / Reiniciar pila")
    print("2. Ver contenido de la pila")
    print("3. Apilar elemento (Push)")
    print("4. Desapilar elemento (Pop)")
    print("5. Ver elemento del tope (Peek)")
    print("6. Ver cantidad de elementos")
    print("7. Verificar si está vacía")
    print("8. Verificar si está llena")
    print("0. Salir")
    print("="*35)

def main():
    opcion = -1
    while opcion != 0:
        mostrar_menu()
        opcion = int(input("Seleccione una opción: "))
        print("-" * 35)
        if opcion == 1:
            crear_pila()
        elif opcion == 2:
            imprimir_pila()
        elif opcion == 3:
            push()
        elif opcion == 4:
            pop()
        elif opcion == 5:
            peek()
        elif opcion == 6:
            imprimir_cantidad()
        elif opcion == 7:
            is_empty()
        elif opcion == 8:
            is_full()
        elif opcion == 0:
            print("Saliendo del programa... ¡Hasta luego!")
        else:
            print("Opción no válida. Intente nuevamente.")

# Punto de entrada para ejecutar el script
main()