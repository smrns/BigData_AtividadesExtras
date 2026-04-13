print('--- Controle de Expedição ---\n')

qtd_estoque = int(input('Quantidade de caixas em estoque: '))
qtd_solicitada = int(input('Quantidade solicitada pelo cliente: '))
peso_total = float(input('Peso total do pedido (kg): '))


if qtd_estoque >= qtd_solicitada and peso_total <= 50:
    print('\n✅ O pedido pode ser liberado.')
else:
    print('\n❌ O pedido não pode ser enviado e é necessário revisar as condições de estoque e transporte.')