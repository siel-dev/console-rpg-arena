import random
ITEM_TYPES = {
    "weapon": "Зброя",
    "heal": "Зілля",
    "armor": "Броня"}

class Item:
    def __init__(self, name, price, item_type, value):
        self.name = name
        self.price = price
        self.item_type = item_type
        self.value  = value

    def __str__ (self):
        return f"[{ITEM_TYPES.get(self.item_type,self.item_type)}] {self.name} — сила: {self.value}, ціна: {self.price}"

class Character:
    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp <= 0:
            self.hp = 0

    def get_total_damage(self):
        return self.damage

    def attack(self, target):
        total_dmg = self.get_total_damage()
        dmg = max(1, random.randint(total_dmg - 2, total_dmg + 2))
        target.take_damage(dmg)
        print(f"{self.name} завдає {dmg} шкоди {target.name}! Залишилось HP: {target.hp}")



class Hero(Character):
    def __init__(self, name):
        self.name = name
        self.max_hp = 100
        self.hp = 100
        self.damage = 10
        self.gold = 50
        self.inventory = []
        self.equipped_weapon = None

    def get_total_damage(self):
        if self.equipped_weapon:
            return self.damage + self.equipped_weapon.value
        return self.damage

    def heal(self, amount):
        if not self.is_alive():
            return
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp

class Monster(Character):
    def __init__(self, name, hp, damage, gold_reward, loot = None):
        self.name = name
        self.hp = hp
        self.damage = damage
        self.gold_reward = gold_reward
        self.loot = loot

