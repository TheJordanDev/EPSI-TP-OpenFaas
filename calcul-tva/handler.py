import json
import os
import requests

GATEWAY = os.environ.get("GATEWAY_URL", "http://gateway.openfaas:8080")
TVA = float(os.environ.get("TVA_RATE", "0.20"))

def handle(event, context):
    data = json.loads(event.body)

    total_ht = data["quantite"] * data["prix_unitaire"]
    tva = round(total_ht * TVA, 2)
    total_ttc = round(total_ht + tva, 2)

    enrichi = {
        "client": data["client"],
        "produit": data["produit"],
        "quantite": data["quantite"],
        "prix_unitaire": data["prix_unitaire"],
        "total_ht": round(total_ht, 2),
        "taux_tva": TVA,
        "tva": tva,
        "total_ttc": total_ttc
    }

    r = requests.post(GATEWAY + "/function/enregistrement-cmd", json=enrichi, timeout=10)
    return {"statusCode": r.status_code, "body": r.text}