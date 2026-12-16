
AWS Lambda Reporting

1. Create Lambda Execution Role

Navigate to:

IAM → Roles → Create Role

Configuration:

Trusted entity: AWS Service

Use case: Lambda

Role name: Student-Lambda-Execution-Role

Attach managed policy:

AWSLambdaVPCAccessExecutionRole

Create an inline policy named Student-Lambda-Custom-Policy with permissions for:

secretsmanager:GetSecretValue

s3:PutObject

sns:Publish (optional)

Restrict permissions to the required Secret, S3 bucket and SNS topic ARNs.

2. Create Lambda Function

Navigate to:

AWS Lambda → Create Function

Setting

Value

Function name

Student-Daily-Report

Runtime

Python 3.12

Architecture

x86_64

Execution role

Student-Lambda-Execution-Role

Configure VPC:

VPC: Student-Management-VPC

Subnets: PRIVATE-SUBNET-1A and PRIVATE-SUBNET-1B

Security Group: Student-Lambda-SG

3. Configure RDS Access

Add an inbound rule to Student-RDS-SG:

Type

Port

Source

MySQL/Aurora

3306

Student-Lambda-SG

4. Install PyMySQL

Open AWS CloudShell and execute:

mkdir student-lambda
cd student-lambda

mkdir package

pip install PyMySQL -t package/

Create the Lambda function:

nano package/lambda_function.py

Add the Python code to retrieve database credentials, connect to RDS, fetch student records, generate a CSV report and upload it to S3.

5. Create ZIP Package

cd package
zip -r ../student-report.zip .

Upload student-report.zip to:

Lambda → Student-Daily-Report → Code → Upload from

6. Configure Environment Variables

Navigate to:

Lambda → Configuration → Environment variables

Key

Value

SECRET_ARN

Your Secrets Manager ARN

S3_BUCKET

Your S3 bucket name

SNS_TOPIC_ARN

Your SNS topic ARN (optional)

Database credentials must remain in Secrets Manager.

7. Configure Lambda Settings

Navigate to:

Configuration → General configuration → Edit

Setting

Value

Memory

256 MB

Timeout

1 minute

Ensure required VPC endpoints are configured because Lambda runs in private subnets without a NAT Gateway:

Secrets Manager

S3

CloudWatch Logs

SNS (optional)

8. Test Lambda Function

Navigate to:

Lambda → Test → Create new event

Event name: StudentReportTest

Test JSON:

{
  "source": "manual-test"
}

Click Test.

9. Verify Execution

Check:

Lambda → Monitor → View CloudWatch Logs

Expected logs:

STEP 1: Lambda started
STEP 2: Credentials retrieved
STEP 3: RDS connected
STEP 4: Retrieved student records
STEP 5: Report uploaded
STEP 6: SNS notification sent

Verify the generated CSV file in:

S3 → Your Bucket → reports/

Example:

daily-report-YYYY-MM-DD.csv

10. Final Result

Successfully configured AWS Lambda to:

Retrieve credentials from Secrets Manager.

Connect to Amazon RDS MySQL.

Fetch student records.

Generate CSV reports.

Upload reports to Amazon S3.

Send optional SNS notifications.

Technologies: AWS Lambda | Python 3.12 | PyMySQL | IAM | RDS | S3 | Secrets Manager | SNS | CloudWatch
