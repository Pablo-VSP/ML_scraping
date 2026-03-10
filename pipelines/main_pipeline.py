from utils.geo_grid import generate_mexico_grid
from scrapers.google_maps_scraper import search_places, parse_results
from etl.clean_data import clean_companies
from ml.lead_classifier import score_company

from api.empresa_api import crear_empresa
from api.contacto_api import crear_contacto

from schemas.empresa_schema import empresa_payload
from schemas.contacto_schema import contacto_payload


import pandas as pd


def run_pipeline():

    grid = generate_mexico_grid()

    all_companies = []

    for lat, lon in grid:

        data = search_places(lat, lon)

        companies = parse_results(data)

        all_companies.extend(companies)

        for company in companies:

            score = score_company(company)

            if score < 0.6:
                continue

            empresa_json = empresa_payload(company)

            ids = crear_empresa(empresa_json)

            contacto_json = contacto_payload(company, ids)

            crear_contacto(contacto_json)
            
if __name__ == "__main__":
    run_pipeline()
