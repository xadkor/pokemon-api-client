from dataclasses import dataclass

@dataclass
class PokemonType:
    name: str
    url: str

    @classmethod
    def from_dict(cls, type_info):
        return cls(
            name=type_info["type"]["name"],
            url=type_info["type"]["url"]
        )