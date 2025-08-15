print("Vamos cadastrar um novo usuário>")
nome_do_usuario = input("Digite o seu nome de usuário:")
senha_do_usuario = input("Digite a sua senha:")
senha_de_confirmacao = input("confirme a sua senha:")
while len(senha_do_usuario) < 8:
    print("A senha deve ter no mínimo 8 caracteres.")
    senha_do_usuario = input("Digite a sua senha:")
    senha_de_confirmacao = input("confirme a sua senha:")
if senha_do_usuario == senha_de_confirmacao:
    print(f"Usuário {nome_do_usuario} cadastrado com sucesso!")
else:
    print("As senhas não são iguais. Tente novamente.")
print("Para acessar o sistema, digite seu nome de usário e senha:")
nome_de_acesso = input("Nome de usuário:")
senha_de_acesso = input("Senha:")
if nome_de_acesso == nome_do_usuario and senha_de_acesso == senha_do_usuario:
    print("Acesso concedido!")
else:
    while nome_de_acesso != nome_do_usuario or senha_de_acesso != senha_do_usuario:
        print("Nome de usuário ou senha incorretos. Tente novamente.")
        nome_de_acesso = input("Nome de usuário:")
        senha_de_acesso = input("Senha:")
        nome_de_acesso = nome_do_usuario
        senha_de_acesso = senha_do_usuario
    print("Acesso concedido!")
print("Obrigado por usar o sistema!")