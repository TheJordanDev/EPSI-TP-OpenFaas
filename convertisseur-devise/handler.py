import json
import requests

def handle(event, context):
    try:
        data = json.loads(event.body)
        montant = float(data.get("montant", 1))
        source = data.get("source", "EUR").upper()
        cible = data.get("cible", "USD").upper()
    except Exception:
        return {
            "statusCode": 400,
            "body": json.dumps({"erreur": "JSON invalide. Attendu: {montant, source, cible}"})
        }

    url = "https://api.frankfurter.dev/v1/latest?base=" + source + "&symbols=" + cible
    r = requests.get(url, timeout=5)

    if r.status_code != 200:
        return {
            "statusCode": 502,
            "body": json.dumps({"erreur": "Echec appel API externe", "detail": r.text})
        }

    taux = r.json()["rates"][cible]
    resultat = round(montant * taux, 2)

    return {
        "statusCode": 200,
        "body": json.dumps({
            "montant": montant,
            "source": source,
            "cible": cible,
            "taux": taux,
            "resultat": resultat
        })
    }