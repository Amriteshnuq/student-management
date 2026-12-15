IAM helps control who can access AWS resources and what actions they are allowed to perform.

1. IAM Policies Used in the Project

This folder contains IAM policy documents used to define permissions for AWS services.

File Name

Purpose

lambda-policy.json

Defines permissions for AWS Lambda

README.md

Documents IAM roles and policies

2. Lambda Execution Role

The AWS Lambda function named Student-Daily-Report uses an IAM execution role to access required AWS services.

The role provides the following permissions:

AWS Secrets Manager: Retrieves database credentials securely.

Amazon S3: Uploads generated student CSV reports.

Amazon CloudWatch: Stores Lambda execution logs.

Amazon VPC: Allows Lambda to connect to resources inside the VPC.

3. Lambda IAM Permissions

The Lambda IAM policy defines the following permissions:

Permission

Purpose

secretsmanager:GetSecretValue

Retrieve database credentials

s3:PutObject

Upload CSV reports to S3

logs:CreateLogStream

Create CloudWatch log streams

logs:PutLogEvents

Publish execution logs

logs:CreateLogGroup

Create CloudWatch log groups

The AWS managed policy AWSLambdaVPCAccessExecutionRole is also attached to support VPC networking.
