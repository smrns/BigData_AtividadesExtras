candidatos = []

print('--- PROCESSO SELETIVO - CADASTRO DE CANDIDATOS ---\n')

while len(candidatos) < 5:
    print(f'Cadastrando candidato {len(candidatos) + 1} de 5:')
    
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    
    if idade < 18:
        print('Candidato menor de idade. Não pode se candidatar. Tente novamente.\n')
        continue  
    
    telefone = input('Telefone: ')
    email = input('E-mail: ')
    formacao = input('Formação acadêmica: ')
    
    candidato = {
        'nome': nome,
        'idade': idade,
        'telefone': telefone,
        'email': email,
        'formacao': formacao
    }
    candidatos.append(candidato)
    print('Cadastro realizado com sucesso!\n')


print('-----------------------------------------')
print("LISTA DE CANDIDATOS CADASTRADOS")
print('-----------------------------------------')

for i, cand in enumerate(candidatos, start=1):
    print(f'\n--- Candidato {i} ---')
    print(f'Nome: {cand['nome']}')
    print(f'Idade: {cand['idade']}')
    print(f'Telefone: {cand['telefone']}')
    print(f'E-mail: {cand['email']}')
    print(f'Formação: {cand['formacao']}')