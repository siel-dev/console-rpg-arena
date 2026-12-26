from models import Item, Hero, Monster
player = Hero("Твоє_імя")
goblin = Monster("Гоблін", 40, 8, 15)

def open_inventory(hero):
    if not hero.inventory:
        print("Рюкзак порожній")
        return
    else:
        for i, item in enumerate(hero.inventory, start=1):
            print(f"{i}. {item}")
    choice = input("Введи номер предмета із Рюкзака").strip()
    if choice.isdigit():
        index = int(choice) - 1
        if 0 <= index < len(hero.inventory):
            choose_item = hero.inventory[index]

            if choose_item.item_type == "potion":
                hero.heal(choose_item.value)
                hero.inventory.pop(index)
                print(f"Ти випив {choose_item.name}! Поточне HP: {hero.hp}/{hero.max_hp}")

            elif choose_item.item_type == "weapon":
                hero.equipped_weapon = choose_item
                print(f"Ти додав меч у руки {choose_item.name}!")

        else:
            print("Немає предмета з таким номером.")
            return
    else:
        print("Введи число.")
        return
















while player.is_alive() and goblin.is_alive():
    player.attack(goblin)
    if goblin.is_alive():
        goblin.attack(player)


