contatos = []

for i in range(1, 6):
    print(f'\n--- Cadastro do {i}º contato ---')
    nome = input('Nome completo: ')
    telefone = input('Telefone: ')
    email = input('E-mail: ')
    
    contato = {
        'nome': nome,
        'telefone': telefone,
        'email': email
    }
    contatos.append(contato)


print('\n-----------------------------------------')
print('LISTA DE CONTATOS CADASTRADOS')
print('-------------------------------------------')

for idx, contato in enumerate(contatos, start=1):
    print(f'\nContato {idx}:')
    print(f'Nome: {contato['nome']}')
    print(f'Telefone: {contato['telefone']}')
    print(f'E-mail: {contato['email']}')