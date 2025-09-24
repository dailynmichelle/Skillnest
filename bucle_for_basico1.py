#Generador de niveles
print("Generador de niveles (0 al 100):")
for nivel in range(101):
    print(nivel)
print("=" * 40)

#Potenciadores de energía
print("Potenciadores de energía (múltiplos de 2 del 2 al 500):")
for posicion in range(2, 501, 2):
    print(posicion)
print("=" * 40)

#Trampa de emojis
print("Trampas de emojis:")
for punto in range(1, 101):
    if punto % 10 == 0:
        print(f"{punto}: 💥")  # Emoji de explosión por múltiplos de 10
    elif punto % 5 == 0:
        print(f"{punto}: ⚠️")  # Emoji de advertencia por múltiplos de 5
print("=" * 40)

#Suma colosal
print("Suma colosal (sumando bonus en segundos pares hasta 500000):")
suma_bonus = 0
for segundo in range(0, 500001, 2):  # Solo segundos pares
    suma_bonus += segundo
print(f"Total de bonus acumulado: {suma_bonus}")
print("=" * 40)

#Retroceso temporal
print("Retroceso temporal (desde 2024 hasta el 0 o menos, de 3 en 3):")
for año in range(2024, -1, -3):
    print(año)
print("=" * 40)

#Contador dinámico
print("Contador dinámico con múltiplos de 'salto':")
inicio = 3
fin = 10
salto = 2
for nivel in range(inicio, fin + 1):
    if nivel % salto == 0:
        print(nivel)
print("=" * 40)
