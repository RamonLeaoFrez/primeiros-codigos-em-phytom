def pedir_senha(mensagem):
    while True:
        senha = input(mensagem)
        if senha.isdigit() and len(senha) == 4:
            return senha
        print("A senha deve conter exatamente 4 dígitos numéricos.")

print("Escolha uma senha de 4 dígitos:")
senha = pedir_senha("Digite a senha: ")
senha2 = pedir_senha("Digite a senha novamente: ")
if senha == senha2:
    print("Senha definida com sucesso!")
else:
    print("As senhas não coincidem. Tente novamente.")
    senha2 = pedir_senha("Digite a senha novamente: ")
    if senha == senha2:
        print("Senha definida com sucesso!")
    else:
        print("As senhas ainda não coincidem. Por favor, reinicie o processo.")

print("Agora, digite a senha para acessar o sistema:")
senha_digitada = pedir_senha("Digite a senha: ")
if senha_digitada == senha:
    print("Acesso concedido!")
else:
    print("Senha incorreta. Acesso negado.")
    senha_digitada = pedir_senha("Digite a senha: ")
    if senha_digitada == senha:
        print("Acesso concedido!")
    else:
        print("Senha incorreta novamente. Acesso negado.")
        print("Por favor, reinicie o processo.")
print("Obrigado por usar o sistema!")
