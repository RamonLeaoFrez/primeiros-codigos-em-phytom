def adicao(x, y):
    return x + y

def subtracao(x, y):
    return x - y

def multiplicacao(x, y):
    return x * y

def divisao(x, y):
    return x / y if y != 0 else "Erro: Divisão por zero"

def potencia(x, y):
    return x ** y

def raiz_quadrada(x):
    return x ** 0,5 if x >= 0 else "Erro: Raiz quadrada de número negativo"

print("calculadora.py carregada com sucesso!")
x = int(input("Digite o primeiro número:"))
y = int(input("Digite o segundo número:"))
print("Escolha a operação:")
print(1, "adicao")
print(2, "subtracao")
print(3, "multiplicacao")
print(4, "divisao")
print(5, "potencia")
print(6, "raiz_quadrada")
operacao = int(input("Digite o numero da operaçao:"))
if operacao == 1:
    print("Resultado:", adicao(x, y))
    exit()
elif operacao == 2:
    print("Resultado:", subtracao(x, y))
    exit()
elif operacao == 3:
    print("Resultado:", multiplicacao(x, y))
    exit()
elif operacao == 4:
    print("resultado", divisao(x,y))
    exit()
elif operacao == 5:
    print("Resultado:", potencia(x, y))
    exit()
elif operacao == 6:
    print("Resultado:", raiz_quadrada(x))
    exit()
else:
    print("Operação inválida!")
    exit()
# Fim do código
