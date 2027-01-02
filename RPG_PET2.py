import pickle
import copy
import os
from models import Item, Hero, Monster, Character
import random
SAVE_FILE = "save.pkl"

shop_items = [Item("Зілля лікування", 20, "heal", 30),
    Item("Сталевий меч", 50, "weapon", 10),
    Item("Бойова сокира", 85, "weapon", 16)]

def save_game(hero):
    with open(SAVE_FILE, "wb") as file:
        pickle.dump(hero, file)
    print("Гру успішно збережено!")

def load_game():
    try:
        with open(SAVE_FILE, "rb") as file:
            hero = pickle.load(file)
            print(f"Збереження завантажено! Вітаємо з поверненням, {hero.name}!")
            return hero
    except FileNotFoundError:
        name = input("Введи ім'я нового героя: ").strip() or "Артур"
        return Hero(name)


def spawn_monster():
    monsters = [("Гоблін", 40, 8, 15, Item( "Мале зілля", 20, "heal", 30)), ("Скелет", 55, 11, 25), ("Орк", 80, 14, 40, Item("Зуб", 15, "trophy", 0))]
    mon = random.choice(monsters)
    return Monster(*mon)

def open_shop(hero, shop_items):
    while True:
        print(f"Твоє золото: {hero.gold}")
        print("1. Купити предмет")
        print("2. Продати предмет за пів ціни")
        print("0. Вийти")
        mode = input("Обери дію: ").strip()

        if mode == "0":
            print("Ти вийшов із крамниці.")
            break
        elif mode == "1":
            print("Товари магазина")
            for i, item in enumerate(shop_items, start=1):
                print(f"{i}.{item.name}: {item} - {item.price} золота")
            choice = input("Введи цифру предмети який ти хочеш. Щоб вийти 0").strip()
            if choice == '0':
                print("Ти вийшов до крамниці.")
                continue
            if not choice.isdigit():
                print("Введи число!")
                continue

            index = int(choice) - 1
            if 0 <= index < len(shop_items):
                choose_item = shop_items[index]
                if hero.gold >= choose_item.price:
                    hero.gold -= choose_item.price
                    hero.inventory.append(copy.copy(choose_item))
                    print(f"Ви успішно придбали предмет: {choose_item}. Ваш поточний баланс: {hero.gold}.")
                else:
                    print(f"Недостатньо золота! Треба: {choose_item.price}, а в тебе {hero.gold}.")
            else:
                print("Неправильний номер товару.")

        elif mode == "2":
            if not hero.inventory:
                print("Твій інвентар порожній — нічого продавати.")
                continue
            print("Твій інвентар:")
            for i, item in enumerate(hero.inventory, start=1):
                sell_price = item.price // 2
                print(f"{i}.{item.name}: {item} - продати за  {sell_price} золота")

            choice = input("Номер предмета для продажу: Щоб вийти 0 ").strip()
            if choice == '0':
                print("Ти вийшов до крамниці.")
                continue
            if not choice.isdigit():
                print("Введи число!")
                continue
            choice = int(choice)
            if not (1 <= choice <= len(hero.inventory)):
                print("Неправильний номер.")
                continue
            sold_item = hero.inventory.pop(choice - 1)
            if hero.equipped_weapon == sold_item:
                hero.equipped_weapon = None
                print("Ти продав свою зброю")
            sell_price = sold_item.price // 2
            hero.gold += sell_price
            print(f"Продано: {sold_item.name} за {sell_price} золота. Усього золота: {hero.gold}")
        else:
            print("Неправильна дія")
    save_game(hero)


def open_inventory(hero):
    if not hero.inventory:
        print("Рюкзак порожній")
        return
    else:
        for i, item in enumerate(hero.inventory, start=1):
            print(f"{i}. {item}")
    choice = input("Введи номер предмета із Рюкзака:").strip()
    if choice.isdigit():
        index = int(choice) - 1
        if 0 <= index < len(hero.inventory):
            choose_item = hero.inventory[index]

            if choose_item.item_type == "heal":
                hero.heal(choose_item.value)
                hero.inventory.pop(index)
                print(f"Ти випив {choose_item.name}! Поточне HP: {hero.hp}/{hero.max_hp}")

            elif choose_item.item_type == "weapon":
                hero.equipped_weapon = choose_item
                print(f"Ти додав меч у руки {choose_item.name}!")
            else:
                print(f"{choose_item.name} не можна використати — це трофей (можна продати в крамниці).")
        else:
            print("Немає предмета з таким номером.")
            return
    else:
        print("Введи число...")
        return


def arena_fight(hero):
    monster = spawn_monster()
    print(monster.name, monster.hp, monster.damage)
    while hero.is_alive() and monster.is_alive():
        print(f"поточне HP героя:{hero.hp}/{hero.max_hp} і монстра {monster.hp}")
        answer = input(f"Що робимо далі? П'ємо зілля: кнопка - 1. Бємось кнопка - 0? Втекти?! - 2")
        if answer.isdigit():

           if answer == ('1'):
                if not hero.inventory:
                    print("Рюкзак порожній")
                    continue
                else:
                    open_inventory(hero)
           elif answer == ('0'):
                hero.attack(monster)
           elif answer == ('2'):
                print("Справжні воїни не тікають")
                escaped = random.choice([True, False])
                if escaped:
                    print("Цей раз тобі повезло. Вихід з арени")
                    return
                print("Втекти не вдалося!")
        else:
            print("Введи цифру")
            continue
        if monster.is_alive():
            monster.attack(hero)

    if hero.is_alive():
        hero.gold += monster.gold_reward
        print(f"{hero.name} - поточний баланс: {hero.gold}, отримано + {monster.gold_reward} за вбивство - {monster.name}")
        if monster.loot:
            hero.inventory.append(copy.copy(monster.loot))
            print(f"Вам випав: {monster.loot.name}")
        save_game(hero)

    else:
        print(f"Герой: {hero.name} - помер бючись")
        if os.path.exists(SAVE_FILE):
            os.remove(SAVE_FILE)

def stats(hero):
    print("Стата по герою")
    weapon_name = hero.equipped_weapon.name if hero.equipped_weapon is not None else "Кулаки"
    print(f"Ім'я: {hero.name}, Здоров'я: {hero.hp}/{hero.max_hp}")
    print(f"Урон: {hero.get_total_damage()}, Золото: {hero.gold}, Зброя: {weapon_name}")

player = load_game()
while player.is_alive():
    print("Обери дію")
    print("1. Арена")
    print("2. Крамниця")
    print("3. Рюкзак")
    print("4. Статистика героя:")
    print("5. Зберегти гру")
    print("0. Вихід")

    cmd = input("Дія: ").strip()
    if cmd == "1":
        arena_fight(player)
    elif cmd == "2":
        open_shop(player, shop_items)
    elif cmd == "3":
        open_inventory(player)
    elif cmd == "4":
        stats(player)
    elif cmd == "5":
        save_game(player)
    elif cmd == "0":
        save_game(player)
        break
    else:
        print("Невірна команда!")
        continue