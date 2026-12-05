#Bibliotecas
from time import sleep

#Cores
azul = "\033[0;34m"
vermelho = "\033[0;31m"
verde = "\033[0;32m"
limpa = "\033[0m"

#Painel Tela 1
usuarios = ['1234']
senhas = ['1234']
logado = False
while True:
    print(f'{azul}======================================{limpa}')
    print(f'{azul}       🔒 Painel de Login 🔒{limpa}')
    print(f'{azul}======================================{limpa}')
    print('')
    print(f'{vermelho}[{limpa}1{vermelho}]{limpa} Acessar Conta')
    print(f'{vermelho}[{limpa}2{vermelho}]{limpa} Criar Conta')
    print(f'{vermelho}[{limpa}3{vermelho}]{limpa} Sobre o Painel')
    escolha_valida = [1, 2, 3]
    print('')
    escolha = int(input(f'{vermelho}->{limpa} ').strip())
    while escolha not in escolha_valida:
        print(f'{vermelho}Escolha Inválida!{limpa}')
        escolha = int(input(f'{vermelho}->{limpa} ').strip())
    #Back End Tela 1
    if escolha == 1:
        tentativas = 3
        while True:
            print('')
            print(f'{azul}======================================{limpa}')
            print('')
            conta1 = input(f'{vermelho}[{limpa}👤{vermelho}]{limpa} Usuário: ').strip().upper()
            senha1 = input(f'{vermelho}[{limpa}🔒{vermelho}]{limpa} Senha: ').strip().upper()
            if conta1 in usuarios and senhas[usuarios.index(conta1)] == senha1:
                logado = True
                print(f'{verde}Processando...{limpa}')
                sleep(2)
                print(f'{verde}Acesso liberado{limpa}')
                sleep(1)
                print('')
                break
            else:
                tentativas -= 1
                if tentativas == 0:
                    print(f'{vermelho}Acesso Bloqueado!{limpa}')
                    print('')
                    sleep(2)
                    break
                else:
                    print(f'{vermelho}Usuário ou Senha incorretos, {tentativas} Tentativas restantes!{limpa}')
    elif escolha == 2:
        print(f'{azul}======================================{limpa}')
        print('')
        novouser = input(f'{vermelho}[{limpa}👤{vermelho}]{limpa} Escolha um nome de usuário: ').strip().upper()
        while novouser == '' or novouser in usuarios:
            if novouser == '':
                print('')
                print(f'{vermelho}O campo do Usuário não pode ficar vazio!{limpa}')
                print('')
                novouser = input(f'{vermelho}[{limpa}👤{vermelho}]{limpa} Escolha um nome de usuário: ').strip().upper()
            else:
                print('')
                print(f'{vermelho}Já existe uma conta com esse nome de Usuário!{limpa}')
                print('')
                novouser = input(f'{vermelho}[{limpa}👤{vermelho}]{limpa} Escolha um nome de usuário: ').strip().upper()

        novasenha = input(f'{vermelho}[{limpa}🔒{vermelho}]{limpa} Escolha uma senha: ').strip().upper()
        while novasenha == '':
            if novasenha == '':
                print('')
                print(f'{vermelho}O campo de Senha não pode ficar vazio!{limpa}')
                print('')
                novasenha = input(f'{vermelho}[{limpa}🔒{vermelho}]{limpa} Escolha uma senha: ').strip().upper()
        
        confirmasenha = input(f'{vermelho}[{limpa}🔒{vermelho}]{limpa} Confirme a senha: ').strip().upper()
        while confirmasenha == '' or confirmasenha != novasenha:
            if confirmasenha == '':
                print('')
                print(f'{vermelho}O campo de Senha não pode ficar vazio!{limpa}')
                print('')
                confirmasenha = input(f'{vermelho}[{limpa}🔒{vermelho}]{limpa} Confirme a senha: ').strip().upper()
            else:
                print('')
                print(f'{vermelho}As senhas não coincidem!{limpa}')
                print('')
                confirmasenha = input(f'{vermelho}[{limpa}🔒{vermelho}]{limpa} Confirme a senha: ').strip().upper()

        usuarios.append(novouser)
        senhas.append(novasenha)
