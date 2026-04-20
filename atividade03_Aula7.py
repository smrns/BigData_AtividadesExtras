nomes = []
notas_prova1 = []
notas_prova2 = []

for i in range(1, 16):
    print(f'\n--- Estudante {i} ---')
    nome = input('Nome do estudante: ')
    nota1 = float(input('Nota da primeira prova: '))
    nota2 = float(input('Nota da segunda prova: '))
    
    nomes.append(nome)
    notas_prova1.append(nota1)
    notas_prova2.append(nota2)


print('\n-------------------------------------')
print('RESULTADO FINAL DOS ESTUDANTES')
print('---------------------------------------')

for i in range(15):
    media = (notas_prova1[i] + notas_prova2[i]) / 2
    situacao = 'APROVADO' if media >= 7.0 else 'REPROVADO'
    
    print(f"\nEstudante: {nomes[i]}")
    print(f'Nota 1: {notas_prova1[i]:.1f} | Nota 2: {notas_prova2[i]:.1f}')
    print(f'Média: {media:.1f}')
    print(f'Situação: {situacao}')