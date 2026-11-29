
import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ParkingSlots')

def lambda_handler(event, context):
    try:
        response = table.scan()
        slots = response['Items']

        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'message': 'Parking data retrieved successfully',
                'totalSlots': len(slots),
                'parkingSlots': slots
            }, default=str)
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({'error': str(e)})
        }
