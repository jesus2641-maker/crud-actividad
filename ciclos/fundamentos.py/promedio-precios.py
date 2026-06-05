precios = [2500, 1500, 3000, 5000]

suma = 0
for precio in precios:
    suma += precio
promedio = suma / len(precios)
print("promedio de precios: ", promedio)