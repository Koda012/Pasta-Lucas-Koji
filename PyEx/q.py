#1#################

kill = 2.3;
live = 5**0;

path = live + kill

print("1 soma de variaveis:" ,path)

#2##################

path = (9**4 + 2)*(6-1);

print("2 calculo usando elevação:",path)

#3##################

kill = 1;
live = 4;

print ("3 soma de variaveis:",kill+live);

#4##################

kill = 1500;
live = 20

print ("4 porcentagem:",kill + (kill * live/100))

#5##################

kill = 20
live = 5
path = live*kill

print("5 multiplicação de variaveis:",path)

#6###################

kill = 1
live = 1
path = 1
ress = kill+live+path

print ("6 soma de três variaveis:",ress)

#7###################

kill = 750
live = 15

print ("7 porcentagem:", kill + (kill * live/100))

#8###################

kill = 2
live = 5

print("8 divisão com divisor menor que dividendo:", kill/live)

#9###################

kill = 10
live = 3

print("9 Resto da divisão por numero inteiro:", kill%live)

#10##################

kill = 1_0_0
live = 1_980.10


print("10 uso de diferentes pontuações para numeros:",kill,"||||||", live)

#11##################

kill = 10220
live = 1800

if kill>live : print ("11 if and else:","kill é maior que live")
else : print ("11 if and else:","live é maior que kill")

#12##################

nota1 =0
nota2 = 0
nota3 = 0

#nota1 = float(input("digite a primeira nota "))
#nota2 = float(input("digite a segunda nota "))
#nota3 = float(input("digite a terceira nota "))

soma = (nota1+nota2+nota3)/3

if soma >= 7 :print("aprovado")
elif soma >= 4 :print("reprovado de recuperação")
else: print("12 programade calculo de nota:","reprovado")

#13##################

salario = 0

#salario = float(input("informe seu salario "))

if salario >= 1800.00 :print("paga imposto vagabunda")
else :print("13 sistema que vê se deve pagar: pobre não paga imposto")

#14##################

kill = "custon"

print ("14 uso de array e pegundo letras dele",kill[0], kill[1])

#15##################

kill = "12345"

kill = kill + "6" * 6

print("15 somando numero a uma array:",kill)

#16##################

kill = ["vinte e seis","e nove"]

print("16 pegando itens de uma array numerada:", kill[0] , kill[1] )

#17##################

live = 0
kill = "lucas"
#kill = str(input("insira seu nome:"))
#live = str(input("insira sua idade:"))

path = "17 criando uma string com duas: Meu nome é %s e tenho %s anos" % (kill, live)
print(path)

#18##################

nome = "carlos"
idade = 22
grana = 51

tudo = "18 usando .format: {2} tem {0} e tem R${1} no bolso esquerdo" .format(nome, idade, grana)
print (tudo)

#19##################

live = "ABCDEFG"

print ("19 o uso de : para iniciar no B e parar no B sem iniciar C:", live[1:2])

#20##################

live = "ABCDEFG"

print ("20 o uso de : para iniciar no B e parar no e não parar:", live[1:])

#21##################

live = "ABCDEFG"

print ("21 o uso de : para iniciar no A e parar no F:", live[0:-1])

#22##################

#nome = int(input("digite seu nome"))
print(f"22 input e print de maneira diferente: seu nome é {nome}")

#23##################

#idade = int(input("digite sua idade:"))
ano = 2024
anoNasc = ano - idade
print("23 calcular idade: você nasceu no ano de" ,anoNasc)

#24##################

num1 = 1
num2 = 2
#num1 = int(input ("digite o primeiro numero:"))
#num2 = int(input ("digite o segundo numero:"))
num1 = num1 + num2
print("24 calculando com imput: o valor da soma dos numeros é:",num1)

#25##################
metros =0
#metros = int(input("informe a quantidade de metros: "))
metro = metros * 1000
print(f"25 calculando o valor de {metros} m da {metro} mm")

#26##################

lado1= 1
lado2= 3
lado3= 3
#lado1 = input("lado numero 1: ")
#lado2 = input("lado numero 2: ")
#lado3 = input("lado numero 3: ")
if lado1 == lado2 == lado3: print(f"26 triangulo equilatero")
elif lado1 == lado2 > lado3 or lado1 == lado3 > lado2 or lado2 == lado3 > lado1: print(f"26 triangulo isosceles")
else :print(f"26 triangulo escaleno")

#27##################

velocidade = 0
#velocidade = float(input("informe a velocidade: "))
multa = velocidade - 80
valor = multa * 5
if velocidade > 80 :print(f"você foi multado você pagara R${valor}")
else :print("27 calcular multa e velocidade: você está na lei")
 
#28##################

salario = 1000
#salario = float(input("valor do salario para pagar imposto: "))
imposto = 0
if salario > 3000:
    imposto = salario * 0.3
    print(f"Paga imposto com o valor de R${imposto}")
elif  1800 < salario < 2999 :
    imposto = salario * 0.2
    print(f"paga imposto com o valor de R${imposto}")
else :print("28 calculadora de imposto: não paga imposto")

#29##################

num1 = 1
num2 = 1000
num3 = 5

menor = min(num1, num2, num3)
maior = max(num1, num2,num3)

print(f"29 mostra o maior numero: o menor numero é {menor} e o maior numero é {maior}")

#30##################

salario=0
#salario = float(input("Informe o valor do salário para aumento: "))

if salario >= 1250:
    salario += (salario * 0.15)  
    print(f"30 Você recebeu um aumento para: {salario:.2f}")
else:
    salario += (salario * 0.20) 
    print(f"30 Você recebeu um aumento para: {salario:.2f}")

#31##################

idade = 3
#idade = int(input("informe a idade do seu carro: "))

if idade <= 3:
    print(f"31 uso de if else: seu carro de {idade} anos de idade é novo")
else:
    print(f"31 uso de if else: seu carro de {idade} anos de idade é velho")

#32#################

km = 200
#km = int(input("deseja andar quantos km? "))

if km < 200:
    valor = 0.5
    valor = km * valor
    print(f"o valor da sua viagem de {km} é de {valor} R$")
else:
    valor = 0.45
    km * valor
    valor = km * valor
    print(f"32 exercicio if else: o valor da sua viagem de {km} é de {valor} R$")

#33#################

minutos = 100
#minutos = float(input("vc usou quantos minutos:"))

if 400 > minutos >= 200:
    valor = 0.18
    valor = valor * minutos
    print(f"o valor a pagar é {valor}")
if minutos > 400:
    valor = 0.15
    valor = valor * minutos
    print(f"o valor a pagar é {valor}")
if minutos < 200:
    valor = 0.2
    valor = valor * minutos
    print(f"33 exercicio livro sem alse: o valor a pagar é {valor}")

#34#################

minutos = 100
#minutos = float(input("informe o tempo de uso: "))

if minutos > 400:
         valor = 0.2
         valor = valor * minutos
else:
        if minutos > 200:
            valor = 0.18
            valor = valor * minutos
        else:
            valor = 0.15
            valor = valor * minutos

print(f"34 a identação para poder colocar else dentro de if: {valor}")

#35#################

x = 1
nome = "35 uso de do while"
#nome = str(input("lucas?"))
if nome == "sim":
    while  x <= 3:
        print("Hello World")
        x= x + 1
else:
    print(nome)
    
#36#################
numero = int(input("informe o numero que deseja ver a tabuada"))
vezes = int(input("informe a quantidade de vezes que deseja mutiplicar"))

contador = 1
while contador <= vezes:
        multiplicação = numero * contador
        print(multiplicação)
        contador = contador + 1
        
        





































































