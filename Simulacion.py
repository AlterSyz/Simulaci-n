# Autoría de: AlterSyz
import random
tiempos_espera = []
tiempos_compra = []

personas = int(input("Elije la cantidad de personas en la fila: "))

tiempos_espera.append(int(random.random() * 10))

for i in range(personas):
    tiempos_compra.append(int(random.random() * 15) + 15)
    if i > 0:
        espera = tiempos_espera[i - 1] + tiempos_compra[i - 1]
        tiempos_espera.append(espera)

# Ciclo para imprimir los datos
for c in range(personas):
    print(f"Tiempo de espera para la persona {c + 1}: {tiempos_espera[c]} segundos")
    print(f"Tiempo de compra para la persona {c + 1}: {tiempos_compra[c]} segundos")
    print("------------------------------")

    
