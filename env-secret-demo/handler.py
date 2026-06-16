import os

def handle(event, context):
    app_env = os.environ.get("APP_ENV", "non defini")

    try:
        with open("/var/openfaas/secrets/api-key", "r") as f:
            api_key = f.read().strip()
    except FileNotFoundError:
        api_key = "non disponible"

    return {
        "statusCode": 200,
        "body": "APP_ENV=" + app_env + " | api-key=" + api_key
    }