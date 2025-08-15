import random

def jogar():
    opcoes = ['cara', 'coroa']
    print("Bem-vindo ao cara ou coroa!")
    while True:
        jogador = input("Escolha entre cara ou coroa (ou 'sair' para encerrar):").lower()
        if jogador == 'sair':
            print("Obrigado por jogar")
            break
        if jogador not in opcoes:
            print("Opção inválida. Tente novamente.")
            continue
        computador = random.choice(opcoes)
        print(f"você escolheu: {jogador}")
        print(f"o computador escolheu: {computador}")
        if jogador == computador:
            print("você ganhou!!!!")
        else:
         print("você perdeu!!!!")

if __name__ == "__main__":
    jogar()