#Bibliotecas
from time import sleep

#Cores
azul = "\033[0;34m"
vermelho = "\033[0;31m"
verde = "\033[0;32m"
limpa = "\033[0m"

#Banco de Dados em Memória
usuarios = ['1234']
senhas = ['1234']

#Painel Tela 1
while True:
    logado = False
    usuario_atual = ''

    print(f'{azul}======================================{limpa}')
    print(f'{azul}       🔒 Painel de Login 🔒{limpa}')
    print(f'{azul}======================================{limpa}')
    print('')
    print(f'{vermelho}[{limpa}1{vermelho}]{limpa} Acessar Conta')
    print(f'{vermelho}[{limpa}2{vermelho}]{limpa} Criar Conta')
    print(f'{vermelho}[{limpa}3{vermelho}]{limpa} Sobre o Painel')
    print(f'{vermelho}[{limpa}0{vermelho}]{limpa} Sair')
    escolha_valida = ['1', '2', '3', '0']
    print('')
    escolha = input(f'{vermelho}->{limpa} ').strip()
    while escolha not in escolha_valida:
        print(f'{vermelho}Escolha Inválida!{limpa}')
        escolha = input(f'{vermelho}->{limpa} ').strip()

    #Back End Tela 1 - LOGIN
    if escolha == '1':
        tentativas = 3
        while True:
            print('')
            print(f'{azul}======================================{limpa}')
            print('')
            conta1 = input(f'{vermelho}[{limpa}👤{vermelho}]{limpa} Usuário: ').strip().upper()
            senha1 = input(f'{vermelho}[{limpa}🔒{vermelho}]{limpa} Senha: ').strip().upper()
            if conta1 in usuarios and senhas[usuarios.index(conta1)] == senha1:
                logado = True
                usuario_atual = conta1
                print(f'{verde}Processando...{limpa}')
                sleep(2)
                print(f'{verde}Acesso liberado!{limpa}')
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
                    if conta1 not in usuarios:
                        print(f'{vermelho}Usuário não encontrado! {tentativas} Tentativas restantes!{limpa}')
                    else:
                        print(f'{vermelho}Senha incorreta! {tentativas} Tentativas restantes!{limpa}')

    #Back End Tela 1 - CRIAR CONTA
    elif escolha == '2':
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
        print('')
        print(f'{verde}Conta criada com sucesso!{limpa}')
        sleep(1.5)
        print('')

    #Back End Tela 1 - SOBRE
    elif escolha == '3':
        print('')
        print(f'{azul}======================================{limpa}')
        print(f'{azul}          ℹ️  Sobre o Painel ℹ️{limpa}')
        print(f'{azul}======================================{limpa}')
        print('')
        print(f'Desenvolvedor: {verde}Arthur{limpa}')
        print(f'Versão: {verde}1.0 Final{limpa}')
        print(f'Contas registradas: {verde}{len(usuarios)}{limpa}')
        print('')
        input(f'{vermelho}Pressione ENTER para voltar...{limpa}')
        print('')

    #Back End Tela 1 - SAIR
    elif escolha == '0':
        print('')
        print(f'{vermelho}Encerrando o sistema...{limpa}')
        sleep(1)
        break

    #Painel Tela 2 (Área Logada)
    if logado:
        while True:
            print(f'{verde}======================================{limpa}')
            print(f'{verde}    ✅ Bem-vindo, {usuario_atual}! ✅{limpa}')
            print(f'{verde}======================================{limpa}')
            print('')
            print(f'{vermelho}[{limpa}1{vermelho}]{limpa} Ver Minha Conta')
            print(f'{vermelho}[{limpa}2{vermelho}]{limpa} Listar Usuários Cadastrados')
            print(f'{vermelho}[{limpa}0{vermelho}]{limpa} Deslogar')
            escolha_tela2 = ['1', '2', '0']
            print('')
            op2 = input(f'{vermelho}->{limpa} ').strip()
            while op2 not in escolha_tela2:
                print(f'{vermelho}Escolha Inválida!{limpa}')
                op2 = input(f'{vermelho}->{limpa} ').strip()

            if op2 == '1':
                print('')
                print(f'Usuário ativo: {verde}{usuario_atual}{limpa}')
                print(f'Status: {verde}Autenticado{limpa}')
                print('')
                input(f'{vermelho}Pressione ENTER para continuar...{limpa}')
                print('')
            elif op2 == '2':
                print('')
                print(f'{azul}Usuários registrados no sistema:{limpa}')
                for u in usuarios:
                    print(f' - {u}')
                print('')
                input(f'{vermelho}Pressione ENTER para continuar...{limpa}')
                print('')
            elif op2 == '0':
                print('')
                print(f'{vermelho}Deslogando...{limpa}')
                sleep(1)
                print('')
                break
