import json
import boto3
def lambda_handler(event, context):
    return { 'statusCode': 200, 'body': json.dumps([{'StudentId': '24360001', 'Nama': 'Muhammad Sechan Auriel'}]) }
