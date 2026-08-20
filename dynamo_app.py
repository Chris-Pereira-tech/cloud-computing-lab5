from flask import Flask, request, jsonify
import boto3
from botocore.exceptions import ClientError

app = Flask(__name__)

# Boto3 automatically uses the IAM Role attached to the EC2 instance!
dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('CloudStudents')

@app.route('/api/students', methods=['POST'])
def create_student():
    """ 
    CREATE (C) - Includes 5 Mandatory Datatypes:
    1. String (S), 2. Number (N), 3. Boolean (BOOL), 4. List (L), 5. Map (M)
    """
    data = request.json
    try:
        table.put_item(
            Item={
                'student_id': data['student_id'],            # 1. String (S)
                'age': data['age'],                          # 2. Number (N)
                'is_enrolled': data['is_enrolled'],          # 3. Boolean (BOOL)
                'courses': data['courses'],                  # 4. List (L)
                'address': data['address']                   # 5. Map (M)
            }
        )
        return jsonify({"message": "Student created in DynamoDB!"}), 201
    except ClientError as e:
        return jsonify({"error": e.response['Error']['Message']}), 500

@app.route('/api/students/<student_id>', methods=['GET'])
def read_student(student_id):
    """ READ (R) """
    response = table.get_item(Key={'student_id': student_id})
    if 'Item' in response:
        return jsonify(response['Item']), 200
    return jsonify({"error": "Student not found"}), 404

@app.route('/api/students/<student_id>', methods=['PUT'])
def update_student(student_id):
    """ UPDATE (U) """
    data = request.json
    table.update_item(
        Key={'student_id': student_id},
        UpdateExpression="SET age = :a, is_enrolled = :e",
        ExpressionAttributeValues={
            ':a': data['age'],
            ':e': data['is_enrolled']
        }
    )
    return jsonify({"message": "Student updated successfully!"}), 200

@app.route('/api/students/<student_id>', methods=['DELETE'])
def delete_student(student_id):
    """ DELETE (D) """
    table.delete_item(Key={'student_id': student_id})
    return jsonify({"message": "Student deleted!"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
