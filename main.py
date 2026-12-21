from functions import *
while True:
    print("Seja bem vindo a página de login.")
    print("Digite 1. Para logar como Estudante. \nDigite 2. Para logar como Professor. \nDigite 3. Para logar como Administrador.")
    respostaLogin = int(input("Insira o Código desejado: "))
    if respostaLogin < 1 or respostaLogin > 3:
        print("Código de operação inválido!")
        continue
    else:
        if respostaLogin == 3:
            resultado = logarADM()
            if resultado == "Login para ADM autorizado.":
                print("coxinha")
