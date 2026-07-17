from constants import NOT_FOUND, TIMEOUT, SERVER_ERROR, CONNECTION_ERROR, UNKNOWN_ERROR, REQUEST_TIMEOUT
from api import get_pokemon, get_type_info

while True:
    pokemon_name = input("Введите имя покемона: ")

    pokemon, error = get_pokemon(pokemon_name)

    if error == TIMEOUT:
        print("Ошибка, время ожидания истекло")
        continue
    elif error == SERVER_ERROR:
        print("Ошибка со стороны сервера")
        continue
    elif error == CONNECTION_ERROR:
        print("Ошибка подключения, проверьте интернет соединение")
        break
    elif error == UNKNOWN_ERROR:
        print("Неизвестная ошибка")
        break
    else:
        print("===Информация о покемоне===")
        print(f"Имя: {pokemon.name}")
        print(f"Вес: {pokemon.weight}")
        print(f"Рост: {pokemon.height}")
        print(f"Способности:\n{'\n'.join(pokemon.abilities)}")
        print("Типы: ")
        for pokemon_type in pokemon.types:
            print(f"Тип - {pokemon_type.name}")
            type_info, error = get_type_info(pokemon_type.url)
            if error == TIMEOUT:
                print("Ошибка, время ожидания истекло")
                continue
            elif error == SERVER_ERROR:
                print("Ошибка со стороны сервера")
                continue
            elif error == CONNECTION_ERROR:
                print("Ошибка подключения, проверьте интернет соединение")
                break
            elif error == UNKNOWN_ERROR:
                print("Неизвестная ошибка")
                break
            else:
                print("============================================")
                print(f"x2 Наносимый урон:\n{'\n'.join(type_info.double_damage_to)}")
                print(f"x2 Получаемый урон:\n{'\n'.join(type_info.double_damage_from)}")
                print(f"Слаб против:\n{'\n'.join(type_info.half_damage_to)}")
                print("============================================")
        break
