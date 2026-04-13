print('\n')
valor_venda = float(input('Informe o valor do produto: '))

print('''
ESCOLHA A FORMA DE PAGAMENTO
1 - PIX (12% DE DESCONTO)
2 - DÉBITO (8% DE DESCONTO)
3 - CRÉDITO (5% DE DESCONTO)
4 - DINHEIRO (15% DE DESCONTO)
''')

opcao = int(input('Escolha a forma de pagamento: '))
desconto = 0
match opcao:
    case 1:
        desconto = valor_venda * 0.12
        print('\n---PAGAMENTO NO PIX---')

    case 2:
        desconto = valor_venda * 0.08
        print('\n---PAGAMENTO NO DÉBITO---')

    case 3:
        desconto = valor_venda * 0.05
        print('\n---PAGAMENTO NO CRÉDITO---')

    case 4: 
        desconto = valor_venda * 0.15
        print('\n---PAGAMENTO NO DINHEIRO---')

    case _:
        print('Opção inválida!!!')

if desconto != 0:
    valor_final = valor_venda - desconto
    print(f'Preço do produto SEM desconto: R$ {valor_venda}')
    print(f'Preço do produto COM desconto: R$ {valor_final}')
    print(f'Valor do desconto: R$ {desconto}')
else:
    print('Por favor, escolha uma das opções acima.')