def usuarioLogar(respostaLogin):
    if respostaLogin == 1:
        arquivo = open("loginUSUARIO.txt", "r", encoding="utf-8")
        nomeESTUDANTElogar = input("Digite o nome do Login: ")
        senhaESTUDANTElogar = int(input("Digite a senha para efetuar o Login: "))
        for linha in arquivo:
            dados = linha.strip().split()
            if not dados:
                continue
            if dados[2] == "ESTUDANTE:":
                if dados[4] == nomeESTUDANTElogar:
                    if dados[10] == str(senhaESTUDANTElogar):
                        arquivo1 = open("bancoDeDados.txt", "a", encoding="utf-8")
                        arquivo1.write(f"\nLogin feito com êxito para ESTUDANTE: {nomeESTUDANTElogar} Senha: {senhaESTUDANTElogar}")
                        arquivo1.close()
                        return "Login para ESTUDANTE autorizado."
        arquivo.close()
        arquivo1 = open("bancoDeDados.txt", "a", encoding="utf-8")
        arquivo1.write(f"\nTentativa de login para ESTUDANTE: {nomeESTUDANTElogar} Senha digitada: {senhaESTUDANTElogar}")
        arquivo1.close()
        return "Login para ESTUDANTE não autorizado."
    elif respostaLogin == 2:
        arquivo = open("loginUSUARIO.txt", "r", encoding="utf-8")
        nomePROFESSORlogar = input("Digite o nome do Login: ")
        senhaPROFESSORlogar = int(input("Digite a senha para efetuar o Login: "))
        for linha in arquivo:
            dados = linha.strip().split()
            if not dados:
                continue
            if dados[2] == "PROFESSOR:":
                if dados[4] == nomePROFESSORlogar:
                    if dados[10] == str(senhaPROFESSORlogar):
                        arquivo1 = open("bancoDeDados.txt", "a", encoding="utf-8")
                        arquivo1.write(f"\nLogin feito com êxito para ESTUDANTE: {nomePROFESSORlogar} Senha: {senhaPROFESSORlogar}")
                        arquivo1.close()
                        return "Login para PROFESSOR autorizado."
        arquivo.close()
        arquivo1 = open("bancoDeDados.txt", "a", encoding="utf-8")
        arquivo1.write(f"\nTentativa de login para ESTUDANTE: {nomePROFESSORlogar} Senha digitada: {senhaPROFESSORlogar}")
        arquivo1.close()
        return "Login para PROFESSOR não autorizado."
    elif respostaLogin == 3:
        arquivo = open("loginADM.txt", "r", encoding="utf-8")
        nomeADMlogar = input("Digite o nome do Login: ")
        sobrenomeADMlogar = input("Digite o sobrenome do Login: ")
        senhaADMlogar = int(input("Digite a senha para efetuar o Login: "))
        for linha in arquivo:
            dados = linha.strip().split()
            if not dados:
                continue
            if dados[2] == "ADM:":
                if dados[6] == nomeADMlogar:
                    if dados[7] == sobrenomeADMlogar:
                        if dados[10] == str(senhaADMlogar):
                            arquivo1 = open("bancoDeDados.txt", "a", encoding="utf-8")
                            arquivo1.write(f"\nLogin feito com êxito para ADMINISTRADOR: {nomeADMlogar} {sobrenomeADMlogar} Senha: {senhaADMlogar}")
                            arquivo1.close()
                            return "Login para ADM autorizado."
        arquivo.close()
        arquivo1 = open("bancoDeDados.txt", "a", encoding="utf-8")
        arquivo1.write(f"\nTentativa de login para ADMINISTRADOR: {nomeADMlogar} {sobrenomeADMlogar} Senha digitada: {senhaADMlogar}")
        arquivo1.close()
        return "Login para ADM não autorizado."

def gerenciarMenu(respostaLogin, respostaMenu):
    if respostaLogin == 1:
        if respostaMenu == 1:
            print("mostrar matricula")
            return        
        elif respostaMenu == 2:
            print("mostrar notas")
            return
        elif respostaMenu == 3:
            print("mostrar faltas")
            return
        elif respostaMenu == 4:
            print("encerrar")
            return    
    elif respostaLogin == 2:
        if respostaMenu == 1:
            print("mostrar matricula ocultada do aluno")
            return
        elif respostaMenu == 2:
            print("inserir notas do aluno")
            return
        elif respostaMenu == 3:
            print("inserir faltas do aluno")
            return
        elif respostaMenu == 4:
            print("encerrar")  
            return
    elif respostaLogin == 3:
        print("muitas opcoes de adm")
        return