import json
import os
import sys
import uuid
import requests
from datetime import datetime

GATEWAY = os.environ.get("GATEWAY_URL", "http://gateway.openfaas:8080")

def handle(event, context):
    data = json.loads(event.body)

    commande = {
        "id_commande": str(uuid.uuid4()),
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "donnees": data
    }

    print("ENREGISTREMENT: " + json.dumps(commande), file=sys.stderr)

    r = requests.post(GATEWAY + "/function/notification", json=commande, timeout=10)
    return {"statusCode": r.status_code, "body": r.text}