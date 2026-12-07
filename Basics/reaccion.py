import random
import time

def medir(intentos=10):
    tiempos = []
    for i in range(1, intentos + 1):
        input(f"Intento {i}: presiona Enter y prepárate...")
        time.sleep(random.uniform(1, 4)) 
        inicio = time.perf_counter()
        input("¡YA! ")
        t = time.perf_counter() - inicio
        if t < 0.10:
            print("Te adelantaste, no cuenta.")
        else:
            print(f"{t:.3f} s")
            tiempos.append(round(t, 3))
    return tiempos

mano = input("¿Qué mano usas (derecha/izquierda)? ")
tiempos = medir()
print(f"\nMano {mano}: {tiempos}")
if tiempos:
    print("Más rápido:", min(tiempos), "| Más lento:", max(tiempos))
    print("Promedio:", round(sum(tiempos) / len(tiempos), 3))