# EJEMPLO CON UNA BUSQUEDA DEL TESORO:

class Pista:
    def __init__(self, ubicacion, mensaje):
        self.ubicacion = ubicacion,
        self.mensaje = mensaje
        self.siguiente = None

class BusquedaTesoro():
    def __init__(self):
        self.primera_pista = None;
    def agregar_pista(self, ubicacion, mensaje):
        nueva_pista = Pista(ubicacion, mensaje)

        if self.primera_pista is None:
            self.primera_pista = nueva_pista;
            return;

        actual = self.primera_pista
        while actual.siguiente is not None:
            actual = actual.siguiente;
        actual.siguiente = nueva_pista;

    def iniciar_juego(self):
        print("Comienza la busqueda del tesoro!")
        actual = self.primera_pista;
        paso = 1;
        while actual is not None:
                    print(f"Paso {paso}: Buscando en => [{actual.ubicacion}]")
                    print(f"Pista encontrada: {actual.mensaje}")
                    
                    if actual.siguiente is not None:
                        print(f"Siguiente destino indicado: {actual.siguiente.ubicacion}\n")
                    else:
                        print("No hay más enlaces. ¡HAS LLEGADO AL FINAL!")
                    
                    actual = actual.siguiente
                    paso += 1

if __name__ == "__main__":
    juego = BusquedaTesoro()

    juego.agregar_pista("Casa Vieja", "Busca debajo del gran árbol del parque.")
    juego.agregar_pista("Gran Árbol", "Camina hacia la estatua de la plaza.")
    juego.agregar_pista("Estatua de la Plaza", "Entra a la biblioteca y busca en el libro rojo.")
    juego.agregar_pista("Biblioteca (Libro Rojo)", "¡FELICIDADES! Encontraste el cofre con el tesoro.")

    juego.iniciar_juego()