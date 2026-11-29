
import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ParkingSlots')

def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body', '{}'))

        slot_id = body.get('slot_id')
        status = body.get('status')

        valid_statuses = ['Available', 'Occupied', 'Reserved']
        valid_slots = ['P1', 'P2', 'P3', 'P4']

        if slot_id not in valid_slots:
            return {
                'statusCode': 400,
                'body': json.dumps({'message': 'Invalid parking slot'})
            }

        if status not in valid_statuses:
            return {
                'statusCode': 400,
                'body': json.dumps({'message': 'Invalid parking status'})
            }

        table.update_item(
            Key={'slotId': slot_id},
            UpdateExpression='SET #s = :status',
            ExpressionAttributeNames={'#s': 'status'},
            ExpressionAttributeValues={':status': status}
        )

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'Parking slot updated successfully',
                'slot_id': slot_id,
                'status': status
            })
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
