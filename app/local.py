from __init__ import lambda_handler

if __name__ == "__main__":
    event = {}  # Simulate event data
    context = None  # Context is optional for local testing
    result = lambda_handler(event, context)
    print(result)