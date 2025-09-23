import requests
from app.config import config


def lambda_handler(event, context):
    # API call
    res = requests.get(
        config["API_TEST_URI"], 
        headers={"x-api-key": config['API_TEST_KEY']}
        )
    quote = res.json()

    return {
        'statusCode': 200,
        'body': quote
    }