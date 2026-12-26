from functions import *
while True:
    print("Seja bem vindo a página de login.")
    print("Digite 1. Para logar como Estudante. \nDigite 2. Para logar como Professor. \nDigite 3. Para logar como Administrador. \nDigite 4. para Encerrar programa.")
    respostaLogin = int(input("Insira o Código desejado: "))
    if respostaLogin < 1 or respostaLogin > 4:
        print("\nCódigo de operação inválido!\n")
        continue
    else:
        if respostaLogin == 1:
            resultado = usuarioLogar(respostaLogin)
            if resultado == "Login para ESTUDANTE autorizado.":
                print("Login estudante feito com sucesso.")
                print("Escolha a opção que voce deseje acessar: \nDigite 1 para consultar seus dados. \nDigite 2 para visualizar suas notas. \nDigite 3 para visualizar suas faltas. \nDigite 4 para encerrar.")
                respostaMenu = int(input("Digite a opção que você deseje acessar: "))
                print()            
                gerenciarMenu(respostaLogin, respostaMenu)
                print()
            else:
                print("deu errado")
        
        
        elif respostaLogin == 2:
            resultado = usuarioLogar(respostaLogin)
            if resultado == "Login para PROFESSOR autorizado.":
                print("login professor foi feito")
            else:
                print("deu errado")
        elif respostaLogin == 3:
            resultado = usuarioLogar(respostaLogin)
            if resultado == "Login para ADM autorizado.":
                print("Olá, seja bem vindo ao menu para Administradores.")
                print("\nFunções para os ADM\n")
            else:
                print("deu errado")
        elif respostaLogin == 4:
            break