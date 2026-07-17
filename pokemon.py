from dataclasses import dataclass
from pokemon_type import PokemonType
@dataclass
class Pokemon:
    name: str
    height: int
    weight: int
    types: list[PokemonType]
    abilities: list[str]

    @classmethod
    def from_dict(cls, pokemon_info):
        name = pokemon_info["name"]
        height = pokemon_info["height"]
        weight = pokemon_info["weight"]
        types = []
        for type_info in pokemon_info["types"]:
            types.append(PokemonType.from_dict(type_info))
        abilities = []
        for ability_info in pokemon_info["abilities"]:
            abilities.append(ability_info["ability"]["name"])
        return cls(name, height, weight, types, abilities)
