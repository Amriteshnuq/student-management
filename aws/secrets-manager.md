# AWS Secrets Manager Configuration

## Purpose
AWS Secrets Manager securely stores Amazon RDS database credentials.

## Configuration
- **Secret Name:** student-management-db-secret
- **Database:** Amazon RDS MySQL
- **Username:** Stored securely
- **Password:** Stored securely

## Working
1. Store RDS credentials in Secrets Manager.
2. Lambda retrieves credentials using the secret ARN.
3. Lambda connects to Amazon RDS.
4. Student records are retrieved securely.

## Environment Variable
- `SECRET_ARN` – Stores the Secrets Manager secret ARN.

## IAM Permission
Lambda requires `secretsmanager:GetSecretValue` permission.

## Security
- No hardcoded database passwords.
- IAM-based access control.
- Credentials are encrypted.



## Key/value pairs.
Chose plaintext.
JSON CODE
{
  "host": "database-1.cjiayus2qm1i.ap-south-1.rds.amazonaws.com",
  "username": "admin",
  "password": "XXXXXXXXXXXXX",
  "dbname": "studentdb",
  "port": 3306
}

