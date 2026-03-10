import requests
from config.settings import API_SER_CONTACTS


def crear_contacto(data):

    r = requests.post(
        API_SER_CONTACTS,
        json=data
    )

    r.raise_for_status()

    return r.json()