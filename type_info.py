from dataclasses import dataclass

@dataclass
class TypeInfo:
    double_damage_to: list[str]
    double_damage_from: list[str]
    half_damage_to: list[str]

    @classmethod
    def from_dict(cls, types_info):
        double_damage_to = []
        double_damage_from = []
        half_damage_to = []
        for pokemon_type in types_info["damage_relations"]["double_damage_to"]:
            double_damage_to.append(pokemon_type['name'])
        for pokemon_type in types_info["damage_relations"]["double_damage_from"]:
            double_damage_from.append(pokemon_type['name'])
        for pokemon_type in types_info["damage_relations"]["half_damage_to"]:
            half_damage_to.append(pokemon_type['name'])
        return cls(double_damage_to, double_damage_from, half_damage_to)
