# Cloud Computing Lab 5: AWS RDS Integration

This repository contains the configuration and deployment instructions for integrating an AWS RDS PostgreSQL database with a Django (Wagtail) application hosted on an EC2 instance.

## Database Deployment Steps (AWS RDS)
1. Navigated to the AWS RDS Console and selected **Create database**.
2. Selected **PostgreSQL** as the engine.
3. Selected the **Free Tier** template (`db.t3.micro`).
4. Configured the master username and password.
5. **Security Configuration:** Attached the EC2 instance's Security Group to the RDS instance. Modified the RDS inbound rules to explicitly allow PostgreSQL traffic (Port 5432) *only* from the EC2 Security Group ID, blocking `0.0.0.0/0` public access.
6. Created a least-privilege application user (`bakeryuser`) via `psql`.
7. Migrated local data to RDS using `pg_dump` and `psql` import commands.

## Application Connection Steps
1. SSH into the EC2 instance.
2. Navigate to the application root directory.
3. Edit the hidden environment file (`nano .env`).
4. Update the `DATABASE_URL` variable to point to the new AWS RDS endpoint:
   `DATABASE_URL='postgres://<db-user>:<db-password>@<rds-endpoint-url>:5432/<db-name>'`
5. Restart the application daemon to apply the new connection string:
   `sudo systemctl restart bakerydemo.service`

## Assignment 2: DynamoDB Integration (NoSQL)
A lightweight Flask API (`dynamo_app.py`) was deployed alongside the main application on Port 5000 to fulfill the NoSQL requirement. 
* **Database:** AWS DynamoDB (Table: `CloudStudents`)
* **Security:** Access is strictly controlled via an EC2 IAM Role (`AmazonDynamoDBFullAccess`). No AWS credentials are hardcoded.
* **Datatypes:** The API schema implements 5 DynamoDB attribute types: String, Number, Boolean, List, and Map.
