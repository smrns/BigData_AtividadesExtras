pares = []
impares = []

for i in range(1, 11):
    numero = int(input(f'Digite o {i}º número: '))
    
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

# Exibe os resultados
print('\n--- Resultados ---')
print(f'Números pares: {pares}')
print(f'Números ímpares: {impares}')