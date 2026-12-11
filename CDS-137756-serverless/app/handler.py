import os


def hello(event, context):
    return {
        "statusCode": 200,
        "body": f"msg={os.environ.get('MSG')} run={os.environ.get('RUN_SEQ')}",
    }
