import vertexai
from vertexai.generative_models import GenerativeModel
from config.settings import VERTEX_PROJECT_ID, VERTEX_LOCATION


vertexai.init(
    project=VERTEX_PROJECT_ID,
    location=VERTEX_LOCATION
)

model = GenerativeModel("gemini-1.5-flash")


def score_company(company):

    prompt = f"""
Empresa: {company['name']}
Industria: {company.get('industry')}
Empleados: {company.get('employees')}

¿Esta empresa probablemente necesita mobiliario de oficina?
Responde solo con un número entre 0 y 1.
"""

    response = model.generate_content(prompt)

    score = float(response.text.strip())

    return score