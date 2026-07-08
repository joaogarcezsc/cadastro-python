from cadastrado import Pessoa

cadastrados = []

encerrar = 1

def cadastrar():
    nome = input('DIGITE O NOME: \n')
    email = input('DIGITE A EMAIL: \n')
    id = len(cadastrados) 
    nova_pessoa = Pessoa(nome, id, email)
    cadastrados.append(nova_pessoa) 
    print(f'PESSOA CADASTRADA COM SUCESSO! ID: {id}')

def listar():
    if not cadastrados:
         print('NÃO HÁ NENHUM CADASTRO')
    else:
        for item in cadastrados:
            print(f'Nome: {item.nome} - Email: {item.email} - Id: {item.id}')

def pesquisar():
    id_pesquisado = int(input('DIGITE O ID QUE VOCÊ DESEJA PESQUISAR:\n'))
    cadastro_encontrado = False
    for item in cadastrados:
        if item.id == id_pesquisado:    
            print(f'Nome: {item.nome} - Email: {item.email} - Id: {item.id}')
            cadastro_encontrado = True
            break
    if not cadastro_encontrado:
        print("CADASTRO NÃO ENCONTRADO")

def remover():
    id_pesquisado = int(input('DIGITE O ID QUE VOCÊ DESEJA REMOVER:\n'))
    cadastro_encontrado = False
    for item in cadastrados:
        if item.id == id_pesquisado:    
            print(f"CADASTRO {item.id} REMOVIDO !")
            cadastro_encontrado = True
            cadastrados.pop(item.id)
            break
    if not cadastro_encontrado:
            print("CADASTRO NÃO ENCONTRADO")

while encerrar != 0:
    print('\n\n-----SEJA BEM-VINDO AO SISTEMA DE CADASTROS !\nSELECIONE UMA DAS OPÇÕES ABAIXO-----')
    opcao = int(input('\n1)CADASTRAR\n2)LISTAR CADASTROS\n3)PESQUISAR CADASTRADO\n4)REMOVER CADASTRADO\n5)ENCERRAR\n'))
    if opcao == 1:
        cadastrar()
    elif opcao == 2:
        listar()
    elif opcao == 3:  
        pesquisar()
    elif opcao == 4:
        remover()
    elif opcao == 5:
        encerrar = 0
    else:
        print('\nPOR FAVOR, SELECIONE UMA OPÇÃO VÁLIDA !\n')
            
            
    
        
                
                    

        