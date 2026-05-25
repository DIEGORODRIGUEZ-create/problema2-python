menu = [
    ["Hamburguesa", "Comida rápida", 25000],
    ["Pizza", "Comida rápida", 30000],
    ["Ensalada", "Saludable", 18000],
    ["Jugo natural", "Bebida", 12000],
    ["Pasta", "Italiana", 28000],
    ["Helado", "Postre", 10000]
]

def calcular_precio_final(categoria, precio):
    if categoria == "Comida rápida" and precio > 20000:
        descuento = precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio

    return precio_final

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]

    precio_final = calcular_precio_final(categoria, precio)

    print("Producto:", nombre)
    print("Precio base:", precio)
    print("Precio final:", precio_final)
    print("-------------------")
