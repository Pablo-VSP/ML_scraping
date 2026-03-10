def contacto_payload(company, ids):

    return {
        "nombre": company.get("contact_name","N/A"),
        "medio_contacto_id": 1,
        "empresa_id": ids["empresa_id"],
        "area": company.get("area","General"),
        "puesto": company.get("position","N/A"),
        "telefono": company.get("phone",""),
        "email": company.get("email",""),
        "direccion": company.get("address",""),
        "municipio_id": ids["municipio_id"],
        "ciudad_id": ids["ciudad_id"],
        "sector_id": ids["sector_id"],
        "es_principal": ids["esprincipal_id"]
    }