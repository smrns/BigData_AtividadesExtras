nota1 = float(input('Digite a nota da primeira avaliação regular: '))
nota2 = float(input('Digite a nota da segunda avaliação regular: '))
nota_sub = float(input('Digite a nota da avaliação substitutiva (ou -1 se não realizou): '))

if nota_sub != -1:
    menor_nota = min(nota1, nota2)
    if menor_nota == nota1:
        nota1 = nota_sub
    else:
        nota2 = nota_sub


media = (nota1 + nota2) / 2


if media >= 6:
    situacao = 'Aprovado'
elif media >= 3:
    situacao = 'Em recuperação'
else:
    situacao = 'Reprovado'

print(f'\nMédia do estudante: {media:.2f}')
print(f'Situação: {situacao}')
