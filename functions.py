def logarADM():
    arquivo = open("loginADM.txt", "r", encoding="utf-8")
    nomeADMlogar = input("Digite o nome do Login: ")
    sobrenomeADMlogar = input("Digite o sobrenome do Login: ")
    senhaADMlogar = int(input("Digite a senhA do Login: "))
    for linha in arquivo:
        dados = linha.strip().split()
        if not dados:
            continue
        if dados[4] == "ADM:":
            if dados[5] == nomeADMlogar:
                if dados[6] == senhaADMlogar:
                    if dados[8] == str(senhaADMlogar):
                        return "Login para ADM autorizado."
    arquivo.close()
    arquivo1 = open("bancoDeDados.txt", "a", encoding="utf-8")
    arquivo1.write(f"\nTentativa de login para ADMINISTRADOR: {nomeADMlogar} {sobrenomeADMlogar} Senha digitada: {senhaADMlogar}")
    arquivo1.close()
    return "Login para ADM não autorizado."