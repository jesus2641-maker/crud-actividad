precios = [2500, 1500, 3000, 5000]

precios_con_iva = []
for precio in precios:
    precio_con_iva = precio * 1.19
    precios_con_iva.append(precio_con_iva)
print("precios con IVA: ", precios_con_iva)