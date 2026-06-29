class Hero:
    def __init__(self, name, health, damage):
        self.name = name
        self.__health = health
        self.damage = damage

    def get_health(self):
        return self.__health

    def alive(self):
        return self.__health > 0

    def take_damage(self, damage):
        self.__health -= damage

        if self.__health < 0:
            self.__health = 0

    def attack(self, enemy):
        enemy.take_damage(self.damage)
        print(f'{self.name} атакует {enemy.name} и наносит {self.damage} урона')

    def info(self):
        print(f'{self.name}: здоровье {self.__health}')


class Warrior(Hero):
    def strong_attack(self, enemy):
        hit = self.damage * 2
        enemy.take_damage(hit)

        print(f'{self.name} делает сильную атаку ({hit} урона)')


class Mage(Hero):
    def magic(self, enemy):
        hit = self.damage * 3
        enemy.take_damage(hit)

        print(f'{self.name} использует магию ({hit} урона)')

    def heal(self):
        self._Hero__health += 15
        print(f'{self.name} лечит себя на 15 здоровья')


class Archer(Hero):
    def double_shot(self, enemy):
        hit = self.damage * 2
        enemy.take_damage(hit)

        print(f'{self.name} делает двойной выстрел ({hit} урона)')


class Game:
    def start(self, player, enemy):
        print("----БОЙ----")

        player.attack(enemy)

        if enemy.alive():
            enemy.magic(player)

        if enemy.alive():
            enemy.heal()

        if player.alive():
            player.strong_attack(enemy)

        print("\n----РЕЗУЛЬТАТ----")

        player.info()
        enemy.info()


player = Warrior('Воин Драко', 100, 15)
enemy = Mage('Маг Орно', 90, 10)

game = Game()
game.start(player, enemy)