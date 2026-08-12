# 1. PLANTILLA DE LA CANCIÓN
class Cancion:
    def __init__(self, titulo):
        self.titulo = titulo
        self.siguiente = None
        self.anterior = None

# 2. CREAMOS LAS CANCIONES
c1 = Cancion("God is a woman")
c2 = Cancion("Hotel California")
c3 = Cancion("Billie Jean")

# 3. ENLAZAMOS LAS CANCIONES
c1.siguiente = c2
c2.anterior = c1

c2.siguiente = c3
c3.anterior = c2


# 4. PROBAMOS LA NAVEGACIÓN
actual = c1
print(f"Sonando: {actual.titulo}")

# Avanzar
actual = actual.siguiente
print(f"Sonando: {actual.titulo}")

# Retroceder
actual = actual.anterior
print(f"Sonando: {actual.titulo}")