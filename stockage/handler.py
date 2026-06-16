import json
import sys
from datetime import datetime

def handle(event, context):
    data = json.loads(event.body)

    enregistrement = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "commande": data
    }

    print("STOCKAGE: " + json.dumps(enregistrement), file=sys.stderr)

    return {
        "statusCode": 201,
        "body": json.dumps({"statut": "enregistre", "donnees": enregistrement})
    }