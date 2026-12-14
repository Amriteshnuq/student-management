
import json
import os
import csv
import io
import boto3
import pymysql
from datetime import datetime, timezone

secrets_client = boto3.client("secretsmanager")
s3_client = boto3.client("s3")
sns_client = boto3.client("sns")

def lambda_handler(event, context):

    connection = None

    try:
        print("STEP 1: Lambda started")

        # Retrieve database credentials
        secret_response = secrets_client.get_secret_value(
            SecretId=os.environ["SECRET_ARN"]
        )

        db_config = json.loads(
            secret_response["SecretString"]
        )

        print("STEP 2: Credentials retrieved")

        # Connect to RDS MySQL
        connection = pymysql.connect(
            host=db_config["host"],
            user=db_config["username"],
            password=db_config["password"],
            database=db_config["dbname"],
            port=int(db_config.get("port", 3306)),
            connect_timeout=10,
            read_timeout=20,
            write_timeout=20 
        )

        print("STEP 3: RDS connected")

        # Fetch student records
        with connection.cursor() as cursor:

            cursor.execute("""
                SELECT id, name, email, age, course
                FROM students
                ORDER BY id
            """)

            records = cursor.fetchall()

        print(f"STEP 4: Retrieved {len(records)} students")

        # Generate CSV
        output = io.StringIO()

        writer = csv.writer(output)

        writer.writerow([
            "student_id",
            "student_name",
            "email",
            "age",
            "course"
        ])

        for record in records:
            writer.writerow(record)

        csv_data = output.getvalue()

        # Create S3 object key
        report_date = datetime.now(
            timezone.utc
        ).strftime("%Y-%m-%d")

        bucket = os.environ["S3_BUCKET"]

        s3_key = f"reports/daily-report-{report_date}.csv"

        # Upload CSV to S3
        s3_client.put_object(
            Bucket=bucket,
            Key=s3_key,
            Body=csv_data.encode("utf-8"),
            ContentType="text/csv"
        )

        print(f"STEP 5: Report uploaded: {s3_key}")

        # Send notification if configured
        topic_arn = os.environ.get("SNS_TOPIC_ARN")

        if topic_arn:
            sns_client.publish(
                TopicArn=topic_arn,
                Subject="Daily Student Report Generated",
                Message=(
                    f"Student report generated successfully.\n"
                    f"Records: {len(records)}\n"
                    f"S3 location: s3://{bucket}/{s3_key}"
                )
            )

            print("STEP 6: SNS notification sent")

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Student report generated",
                "records": len(records),
                "s3_key": s3_key
            })
        }

    except Exception as error:

        print(f"ERROR: {str(error)}")

        raise

    finally:
        if connection:
            connection.close()
            print("Database connection closed")
