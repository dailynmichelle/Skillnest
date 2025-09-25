#Actualizacion de datos

#ranking de puntajes de un torneo de eSports
puntajes = [[1000, 1500, 2000], [300, 700, 1400]]

#lista de creadores de contenido
streamers = [
    {"nombre": "GameNinjaPro", "seguidores": 250000},
    {"nombre": "PixelWarrior", "seguidores": 180000}
]

# Eventos en distintas ciudades del mundo
eventos = {
    "Estados Unidos": ["Los Ángeles", "Nueva York", "Las Vegas"],
    "España": ["Madrid", "Barcelona", "Valencia"]
}

# Coordenadas de la sede del torneo
ubicacion = [
    {"latitud": 34.052235, "longitud": -118.243683}
]

# --- Modificaciones requeridas ---
puntajes[1][0] = 600  # Cambiar 300 por 600
streamers[0]["nombre"] = "EliteGamerX"  # Cambiar nombre
eventos["Estados Unidos"][2] = "San Francisco"  # Cambiar ciudad
ubicacion[0]["latitud"] = 40.712776  # Cambiar latitud


# FUNCIONES
# Función 1: Iterar y mostrar clave - valor en una línea
def iterar_diccionario(lista):
    for item in lista:
        salida = ", ".join(f"{clave} - {valor}" for clave, valor in item.items())
        print(salida)

# Función 2: Obtener valores de una clave específica
def obtener_valores(clave, lista):
    for item in lista:
        if clave in item:
            print(item[clave])

# Función 3: Mostrar información de diccionario con listas
def mostrar_informacion(diccionario):
    for clave, lista in diccionario.items():
        print(f"{len(lista)} {clave.upper()}")
        for elemento in lista:
            print(elemento)
        print()

# PRUEBAS / DEMOSTRACIÓN
print("=== Iterar Diccionario ===")
iterar_diccionario(streamers)

print("\n=== Obtener Valores: 'nombre' ===")
obtener_valores("nombre", streamers)

print("\n=== Obtener Valores: 'seguidores' ===")
obtener_valores("seguidores", streamers)

print("\n=== Mostrar Información de Eventos ===")
mostrar_informacion(eventos)

# Ejemplo adicional con otra estructura
categorias = {
    "juegos_populares": ["Fortnite", "Minecraft", "Valorant", "GTA V"],
    "ciudades_eventos": ["Nueva York", "Madrid", "Tokio"]
}

print("\n=== Mostrar Información de Categorías ===")
mostrar_informacion(categorias)
