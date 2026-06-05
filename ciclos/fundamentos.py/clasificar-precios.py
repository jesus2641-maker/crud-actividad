precios = [2500, 1500, 3000, 5000]

for precio in precios:
    if precio < 2000:
        print("barato: ", precio)
    elif precio <= 4000:
        print("medio: ", precio)
    