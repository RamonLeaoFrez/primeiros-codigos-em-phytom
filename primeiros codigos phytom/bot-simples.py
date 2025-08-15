print("Hello! What your name?")
name = input("Enter your name: ")
print("Hello, " + name + "!")
print("How old are you," + name + "?")
age = input("enter your age:")
bot_age = 1
difference_age = int(age) - bot_age
print(f"Você é {difference_age} anos mais velho que eu. Eu tenho apenas {bot_age} anos.")
print("What's your favorite collor, " + name + "?")
favorite_collor = input("Enter your favorite color:")
print("Legal a sua cor favorita é " + favorite_collor + ", a minha é branco!")
print("Qual a sua comida favorita,?")
favorite_food = input("digite sua comida favorita:")
print(f"{favorite_food} "",também é a minha comida favorita" + "!")
print("Qual o seu país de residencia?")
pais = input("Digite o nome do país:")
print(f"Você mora no {pais},que legal, eu fui criado no Brasil!")
print("Você possui quantos filhos?")
children = input("Digite a quantidade de filhos:")
if int(children) > 0:
	print(f"Você tem {children} filhos, que legal!")
else:
	print("Você não tem filhos, tudo bem!")
print("você gosta de animais?")
animal = input("Digite o nome do animal:")
if animal != "nao":
   print(f"Você gosta do {animal}, que legal!")
else:
	print("Você nâo gosta de animais, tudo bem!")
