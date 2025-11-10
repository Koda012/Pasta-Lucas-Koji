def plano_telefonico():
    minutosf = 0
    plano = input("qual seu plano?")

    if plano == "plano1":
        valor = 50
        extra = 0.2
        tempo = 100
    if plano == "plano2":
        valor = 100
        extra =0.15
        tempo = 500
    if plano != "plano1" and plano != "plano2":print("plano inexistente") 

    if plano == "plano1" or "plano2":
        minutosf = int(input("consumiu quantos minutos? "))

    if tempo < minutosf:
        valor = valor + (extra *(tempo - minutosf))
        print(f"o valor a pagar é {valor}")
    else:
        print(valor)




    valido = "a"
    plano = str(input("qual plano deseja? "))

    if plano == "plano1":
        minutos = 100
        valor = 50
        extra = 0.5
    elif plano == "plano2":
        minutos = 400
        valor = 100
        extra = 0.1
    else:
        print("plano invalido")
        valido = "1"
        
    if valido == "a":
        minutos_usados = float(input("informe a quantidade de minutos usados: "))
        if minutos_usados > minutos:
                minutos_usados = minutos_usados - minutos 
                valor = valor + (minutos_usados * extra)
                print(f"{valor}")
        else:
            print(f"{valor}")




    final = int(input("informe o ultimo numero: "))
    x = 1
    while x <= final:
        if x % 2 != 0:
            print(x)
        x = x + 1

if __name__ == "__main__":
    plano_telefonico()


















    
