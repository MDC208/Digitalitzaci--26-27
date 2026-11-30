Paraula = input("Introdueix una paraula: ")
comptador = {}
for lletra in Paraula:
    comptador[lletra] = comptador.get(lletra, 0) + 1
print(comptador)