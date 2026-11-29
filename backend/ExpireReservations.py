
import boto3
import time
from botocore.exceptions import ClientError

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ParkingSlots')


def lambda_handler(event, context):

    current_time = int(time.time())
    expired_count = 0
    skipped_count = 0

    scan_kwargs = {
        'FilterExpression': (
            '#s = :reserved AND reservationExpiresAt <= :now'
        ),
        'ExpressionAttributeNames': {
            '#s': 'status'
        },
        'ExpressionAttributeValues': {
            ':reserved': 'Reserved',
            ':now': current_time
        }
    }

    while True:

        response = table.scan(**scan_kwargs)

        for slot in response.get('Items', []):

            try:
                table.update_item(
                    Key={'slotId': slot['slotId']},
                    UpdateExpression=(
                        'SET #s = :available '
                        'REMOVE customerName, vehicleNumber, '
                        'reservationExpiresAt'
                    ),
                    ConditionExpression=(
                        '#s = :reserved AND reservationExpiresAt <= :now'
                    ),
                    ExpressionAttributeNames={
                        '#s': 'status'
                    },
                    ExpressionAttributeValues={
                        ':available': 'Available',
                        ':reserved': 'Reserved',
                        ':now': current_time
                    }
                )

                expired_count += 1
                print(f"Released expired slot: {slot['slotId']}")

            except ClientError as error:

                error_code = error.response['Error']['Code']

                if error_code == 'ConditionalCheckFailedException':
                    skipped_count += 1
                    print(
                        f"Skipped changed slot: {slot['slotId']}"
                    )
                else:
                    raise

        last_key = response.get('LastEvaluatedKey')

        if not last_key:
            break

        scan_kwargs['ExclusiveStartKey'] = last_key

    print(f"Released: {expired_count}")
    print(f"Skipped: {skipped_count}")

    return {
        'statusCode': 200,
        'message': 'Reservation expiry check completed',
        'releasedSlots': expired_count,
        'skippedSlots': skipped_count
    }
