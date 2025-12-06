import random

def get_hero(*heroes):
    if not heroes:
        return "Неизвестный герой"
    return random.choice(heroes)


def get_item(*items):
    valid_items = [item for item in items if isinstance(item, str) and item.strip()]
    if not valid_items:
        return "ничего"
    return random.choice(valid_items)


def get_location(**locations):
    if not locations:
        print("Локации: отсутствуют")
        return "неизвестное место"

    for loc in sorted(locations.keys()):
        print(f"{loc}: {locations[loc]}")

    return random.choice(list(locations.keys()))


def get_enemy(*enemies):
    if not enemies:
        return "неизвестный противник"
    return random.choice(enemies)


def make_story(hero, item, location, enemy):
    print(f"\nГерой {hero} отправляется в {location}, держа при себе {item}.")
    print(f"Там его ожидает {enemy}.")
    print("Интересно, чем всё закончится?")


def main():
    heroes = ["Артур", "Гвиневра", "Ланселот", "Мерлин", "Гавейн", "Персиваль"]
    items = ["меч Экскалибур", "щит дракона", "волшебный посох", "золотое кольцо", "зелье силы", "карта сокровищ",
             "лук и стрелы", "", "   "]
    enemies = ["огромный дракон", "злой волшебник", "орды гоблинов", "призрак короля", "темный рыцарь", "великан"]

    endings = {
        "победная": [
            "После долгого боя герой одержал победу и вернулся домой с сокровищами!",
            "Используя свою мудрость, герой нашёл способ победить врага без боя!",
            "Враг был повержен, и королевство обрело мир на долгие годы!"
        ],
        "нейтральная": [
            "Герою удалось сбежать, но враг всё ещё угрожает королевству...",
            "Сражение закончилось ничьей, обе стороны отступили для перегруппировки.",
            "Герой и враг заключили временное перемирие."
        ],
        "трагическая": [
            "Герой пал в бою, но его подвиг навсегда останется в легендах...",
            "Враг оказался слишком силён, и герой был вынужден бесславно отступить.",
            "В битве был уничтожен ценный артефакт, что привело к катастрофе."
        ]
    }

    item_strength = {
        "меч Экскалибур": 10,
        "щит дракона": 8,
        "волшебный посох": 9,
        "золотое кольцо": 5,
        "зелье силы": 7,
        "карта сокровищ": 3,
        "лук и стрелы": 6,
        "ничего": 1
    }

    enemy_strength = {
        "огромный дракон": 10,
        "злой волшебник": 9,
        "орды гоблинов": 7,
        "призрак короля": 8,
        "темный рыцарь": 8,
        "великан": 9,
        "неизвестный противник": 5
    }

    while True:
        print("\n" + "=" * 50)
        print("ГЕНЕРАТОР ПРИКЛЮЧЕНИЙ 'ТАИНСТВЕННЫЙ ЗАМОК'")
        print("=" * 50)

        hero = get_hero(*heroes)
        item = get_item(*items)

        print("\nДоступные локации:")
        location = get_location(
            замок="Древняя крепость с высокими башнями",
            лес="Тёмный заколдованный лес",
            пещера="Глубокие подземные туннели",
            деревня="Тихая деревушка у реки",
            болото="Топкое гиблое место"
        )

        enemy = get_enemy(*enemies)

        make_story(hero, item, location, enemy)

        strength_diff = item_strength.get(item, 1) - enemy_strength.get(enemy, 5)

        if strength_diff >= 3:
            ending_type = "победная"
        elif strength_diff <= -3:
            ending_type = "трагическая"
        else:
            ending_type = "нейтральная"

        print(f"\nКОНЦОВКА ({ending_type.upper()}):")
        print(random.choice(endings[ending_type]))

        answer = input("\nСоздать ещё историю? (да/нет): ").strip().lower()
        if answer != 'да':
            print("\nСпасибо за игру! До новых встреч в Таинственном замке!")
            break


if __name__ == "__main__":
    main()