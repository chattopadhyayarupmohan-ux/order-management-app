import boto3
import json

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Orders')

def lambda_handler(event, context):

    orderId = event['pathParameters']['orderId']

    response = table.get_item(Key={'orderId': orderId})

    if 'Item' not in response:
        return {
            'statusCode': 404,
            'body': json.dumps("Order not found")
        }

    return {
        'statusCode': 200,
        'body': json.dumps(response['Item'])
    }
