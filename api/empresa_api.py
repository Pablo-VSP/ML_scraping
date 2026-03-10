import requests
from config.settings import API_SER_EMPRESA


def crear_empresa(data):

    r = requests.post(
        API_SER_EMPRESA,
        json=data
    )

    r.raise_for_status()

    return r.json()