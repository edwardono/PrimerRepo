print("Acseder a los elementos de una lista")

marcas = ["XAwai","Apple","zara","Sansung","XAomi"]
marcas2 = ["Nike","Adidas","Puma","Reebok"]

print(f"{marcas},\n{marcas2}")

print()

marcas.extend(marcas2)
print(marcas)

print()
numero = [10,20]
numero.extend(range(30,100,10))
print(numero)
