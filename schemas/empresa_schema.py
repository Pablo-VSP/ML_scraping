def empresa_payload(company):

    return {
        "nombre": company["name"],
        "rfc": company.get("rfc",""),
        "no_empleados": company.get("employees",0)
    }