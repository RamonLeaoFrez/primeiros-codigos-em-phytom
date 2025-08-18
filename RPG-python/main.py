import random

class Character:
    def __init__(self, name, hp, attack, defense):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.defense = defense

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0

    def attack_target(self, target):
        damage = max(0, self.attack - target.defense + random.randint(-2, 2))
        target.take_damage(damage)
        print(f"{self.name} attacks {target.name} for {damage} damage!")

def player_turn(player, enemy):
    print(f"\nSua vez! {player.name}: {player.hp} HP | {enemy.name}: {enemy.hp} HP")
    action = input("Escolha uma ação (atacar/curar): ").strip().lower()
    if action == "atacar":
        player.attack_target(enemy)
    elif action == "curar":
        heal = random.randint(5, 15)
        player.hp += heal
        print(f"{player.name} cura {heal} HP!")
    else:
        print("Ação inválida! Você perde o turno.")

def enemy_turn(enemy, player):
    if enemy.hp < 10 and random.random() < 0.5:
        heal = random.randint(3, 10)
        enemy.hp += heal
        print(f"{enemy.name} cura {heal} HP!")
    else:
        enemy.attack_target(player)

def main():
    player = Character("Herói", 50, 12, 5)
    enemy = Character("Monstro", 40, 10, 3)

    print("Bem-vindo ao RPG de turnos!")
    while player.is_alive() and enemy.is_alive():
        player_turn(player, enemy)
        if enemy.is_alive():
            enemy_turn(enemy, player)

    if player.is_alive():
        print("\nVocê venceu!")
    else:
        print("\nVocê foi derrotado!")

if __name__ == "__main__":
    main()