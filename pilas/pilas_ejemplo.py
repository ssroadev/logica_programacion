from collections import deque
import random

class Jugador:
    # Guarda nombre y vidas 
    def __init__(self, nombre, vidas=3):
        self.nombre = nombre
        self.vidas = vidas

class Juego:
    def __init__(self):
        self.turnos = deque()

    # Agrega un jugador nuevo a la cola de turnos
    def add_player(self, jugador):
        self.turnos.append(jugador)

    # Simula una sola ronda en el juego:
    # Saca el siguiente jugador de la cola, tira el dado y evalúa su estado
    def play_turn(self):
        if not self.turnos:
            print("No quedan jugadores.")
            return

        jugador = self.turnos.popleft()
        result = random.randint(1, 6)
        print(f"Turno de {jugador.nombre}: tira un {result}")

        if result == 1:
            jugador.vidas -= 1
            print(f"-> Pierde una vida. Le quedan {jugador.vidas}")

        if jugador.vidas > 0:
            self.turnos.append(jugador)
        else:
            print(f"-> {jugador.nombre} queda eliminado")
        
    def exist_winner(self):
        return len(self.turnos) = 1


# Instanciación correcta de la clase Juego (con mayúscula)
juego = Juego()
juego.add_player(Jugador("Lisa"))
juego.add_player(Jugador("Bart"))
juego.add_player(Jugador("Marge"))

ronda = 1
while not juego.exist_winner():
    print(f"\n--- Ronda {ronda} ---")
    juego.play_turn()
    ronda += 1

if juego.turnos:
    print(f"\n¡Ganador: {juego.turnos[0].nombre}!")
else:
    print("\nNo hubo ganadores.")