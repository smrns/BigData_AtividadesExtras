print('--- Verificação de Benefício Especial ---\n')

tempo_filiacao = int(input('Informe o tempo de filiação (em anos): '))
valor_movimentado = float(input('Informe o valor movimentado nos últimos 6 meses (R$): '))

if tempo_filiacao > 3 or valor_movimentado > 5000:
    print('\n✅ O cooperado/a tem direito ao benefício especial.')
else:
    print('\n❌ O cooperado/a ainda não atende aos critérios para o benefício.')