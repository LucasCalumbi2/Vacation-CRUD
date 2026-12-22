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
                print("login estudante foi feito")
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