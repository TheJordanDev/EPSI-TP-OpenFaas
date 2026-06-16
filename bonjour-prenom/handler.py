def handle(event, context):
    prenom = event.body.decode("utf-8").strip()
    return {
        "statusCode": 200,
        "body": "Bonjour " + prenom
    }