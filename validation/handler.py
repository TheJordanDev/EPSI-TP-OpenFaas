import json
import os
import requests

GATEWAY = os.environ.get("GATEWAY_URL", "http://gateway.openfaas:8080")

def handle(event, context):
    try:
        data = json.loads(event.body)
    except Exception:
        return {"statusCode": 400, "body": json.dumps({"erreur": "JSON invalide"})}

    requis = ["produit", "quantite", "prix_unitaire"]
    manquants = [c for c in requis if c not in data]
    if manquants:
        return {
            "statusCode": 400,
            "body": json.dumps({"erreur": "Champs manquants", "champs": manquants})
        }

    if not isinstance(data["quantite"], int) or data["quantite"] <= 0:
        return {"statusCode": 400, "body": json.dumps({"erreur": "quantite doit etre un entier positif"})}

    if not isinstance(data["prix_unitaire"], (int, float)) or data["prix_unitaire"] <= 0:
        return {"statusCode": 400, "body": json.dumps({"erreur": "prix_unitaire doit etre un nombre positif"})}

    r = requests.post(GATEWAY + "/function/transformation", json=data, timeout=10)
    return {"statusCode": r.status_code, "body": r.text}