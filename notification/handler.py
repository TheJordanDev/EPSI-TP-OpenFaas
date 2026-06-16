import json
import sys

def handle(event, context):
    data = json.loads(event.body)

    try:
        with open("/var/openfaas/secrets/api-key", "r") as f:
            api_key = f.read().strip()
    except FileNotFoundError:
        api_key = "non disponible"

    message = (
        "Bonjour " + data["donnees"]["client"] + ", "
        "votre commande " + data["id_commande"] + " "
        "(produit: " + data["donnees"]["produit"] + ", "
        "total TTC: " + str(data["donnees"]["total_ttc"]) + " EUR) "
        "a bien ete enregistree."
    )

    print("NOTIFICATION envoyee (api-key=" + api_key[:4] + "...): " + message, file=sys.stderr)

    return {
        "statusCode": 200,
        "body": json.dumps({
            "statut": "commande_confirmee",
            "id_commande": data["id_commande"],
            "message": message,
            "commande": data["donnees"]
        })
    }