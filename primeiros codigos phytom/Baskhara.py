A = int(input("Digite o valor de A: "))
B = int(input("Digite o valor de B: "))
C = int(input("Digite o valor de C: "))
delta = B**2 - 4*A*C
x = None
if delta < 0:
    print("A equação não possui raízes reais.")
elif delta == 0:
    x = -B / (2 * A)
    print(f"A equeção possui uma raiz real: {x}")
else:
    x1 = (-B + delta**0.5) / (2 * A)
    x2 = (-B - delta**0.5) / (2 * A)
    print(f"A equação possui duas raízes reais: {x1} e {x2}")