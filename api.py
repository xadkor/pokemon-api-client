from pokemon import Pokemon
from type_info import TypeInfo
import requests
from constants import NOT_FOUND, TIMEOUT, SERVER_ERROR, CONNECTION_ERROR, UNKNOWN_ERROR, REQUEST_TIMEOUT

def get_pokemon(pokemon_name):
    try:
        response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}", timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        data = response.json()
        pokemon = Pokemon.from_dict(data)
        return pokemon, None

    except requests.exceptions.Timeout:   
        return None, TIMEOUT

    except requests.exceptions.HTTPError:
        if response.status_code == 404:
            return None, NOT_FOUND
        if response.status_code == 500:
            return None, SERVER_ERROR
        else:
            return None, UNKNOWN_ERROR

    except requests.exceptions.ConnectionError:
        return None, CONNECTION_ERROR

    except requests.exceptions.RequestException:
        return None, UNKNOWN_ERROR

def get_type_info(url):
        try:
            type_response = requests.get(url, timeout=REQUEST_TIMEOUT)
            type_response.raise_for_status()
            data = type_response.json()
            type_data = TypeInfo.from_dict(data)
            return type_data, None
        except requests.exceptions.Timeout:
            return None, TIMEOUT
        except requests.exceptions.ConnectionError:
            return None, CONNECTION_ERROR
        except requests.exceptions.RequestException:
            return None, UNKNOWN_ERROR
            