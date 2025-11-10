def banco():
    menu = """ 
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [a] Sair 
    => """

    Saldo = 1000
    limite = 500
    extrato = ""
    numero_saques = 0
    LIMITE_SAQUES = 3

    while True: 

        opcao = input(menu)

        if opcao == "d":
            valor = float(input('insira o valor do deposito:'))

            if valor > 0:
                Saldo += valor
                extrato += f"Deposito no valor de {valor}"

            else:
                print("valor invalido, tente novamente")

        elif opcao == "s":
            numero_psaques = LIMITE_SAQUES - numero_saques
            sacar = float(input(f'''
            valor disponivel para saque é de {Saldo} 
            numero de tentativas de saque disponiveis: {numero_psaques}
            insira o valor que deseja sacar:'''))
            
            excedeu_oSaque = sacar > Saldo

            excedeu_oLimite = sacar > limite

            excedeu_Saques = numero_saques > LIMITE_SAQUES

            if excedeu_oSaque:
                print(input("o valor do saque excede o valor possuido na conta!"))
            
            elif excedeu_oLimite:
                print(input("valor sacado excede o maximo permitido!"))
            
            elif excedeu_Saques:
                print(input("Quantidades de saques diarios excedidos!"))

            elif sacar > 0:
                Saldo =  Saldo - sacar
                extrato += f"saque: r$:{sacar}"
                numero_saques += 1
            
            else: 
                print(input("O valor invalido"))
        
        elif opcao == "e":
            print("===================================================") 
            print("            Extrato bancario") 
            print(            f"{extrato}  ")
        
        elif opcao == "a":
            print("saindo")
            break

        else:
            (print("Invalido, tente novamente"))