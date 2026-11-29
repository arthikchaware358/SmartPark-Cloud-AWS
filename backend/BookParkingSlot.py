
import json
import boto3
import time
from botocore.exceptions import ClientError

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ParkingSlots')

def response(status, data):
    return {
        'statusCode': status,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps(data)
    }

def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body') or '{}')

        slot_id = body.get('slot_id')
        name = body.get('name')
        vehicle_number = body.get('vehicle_number')

        if not all([slot_id, name, vehicle_number]):
            return response(400, {
                'message': 'Slot ID, name and vehicle number are required'
            })

        slot_id = slot_id.strip().upper()
        name = name.strip()
        vehicle_number = vehicle_number.strip().upper()

        if slot_id not in ['P1', 'P2', 'P3', 'P4']:
            return response(400, {'message': 'Invalid parking slot'})

        if not name or not vehicle_number:
            return response(400, {
                'message': 'Name and vehicle number cannot be empty'
            })

        current_time = int(time.time())
        expiry_time = current_time + (20 * 60)

        table.update_item(
            Key={'slotId': slot_id},
            UpdateExpression='SET #s = :reserved, customerName = :name, vehicleNumber = :vehicle, reservationExpiresAt = :expiry',
            ConditionExpression='#s = :available',
            ExpressionAttributeNames={'#s': 'status'},
            ExpressionAttributeValues={
                ':reserved': 'Reserved',
                ':available': 'Available',
                ':name': name,
                ':vehicle': vehicle_number,
                ':expiry': expiry_time
            }
        )

        return response(200, {
            'message': 'Parking slot booked successfully',
            'slot_id': slot_id,
            'reservation_minutes': 20,
            'expires_at': expiry_time
        })

    except ClientError as error:
        if error.response['Error']['Code'] == 'ConditionalCheckFailedException':
            return response(409, {
                'message': 'This parking slot is not available'
            })
        return response(500, {'error': str(error)})

    except Exception as error:
        return response(500, {'error': str(error)})
