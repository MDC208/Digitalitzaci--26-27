Frase = "El gat menja el peix "
comptador = {}
for paraula in Frase.lower().split():
    comptador[paraula] = comptador.get(paraula, 0) + 1
print(comptador)

paraulaMesfrequent = ""
maxAparicions = 0
for palabra, cantidad in comptador.items():
    if cantidad > maxAparicions:
        maxAparicions = cantidad
        palabra_ganadora = palabra

print(f"La palabra más repetida es '{palabra_ganadora}' con {maxAparicions} apariciones.")