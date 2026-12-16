# AWS Security Groups – Network Access Configuration

## 1. Overview

AWS Security Groups act as virtual firewalls that control inbound and outbound traffic for AWS resources.

In this project, security groups control communication between:

- EC2 instance hosting the Spring Boot application.
- Amazon RDS MySQL database.
- AWS Lambda reporting function.
- VPC interface endpoints.

## 2. Security Groups Created

Navigate to:

`AWS Console → EC2 → Network & Security → Security Groups`

Create the following security groups inside `Student-Management-VPC`.

| Security Group | Purpose |
|---|---|
| Student-EC2-SG | Controls EC2 application traffic |
| Student-RDS-SG | Controls MySQL database access |
| Student-Lambda-SG | Controls Lambda network traffic |
| Student-Endpoint-SG | Controls access to interface endpoints |

## 3. EC2 Security Group

Name: `Student-EC2-SG`

Inbound rules:

| Type | Port | Source |
|---|---:|---|
| SSH | 22 | My IP |
| HTTP | 80 | 0.0.0.0/0 |

If directly accessing the Spring Boot application, temporarily allow port 8080 from your IP for testing.

Outbound: Allow required application traffic.

## 4. RDS Security Group

Name: `Student-RDS-SG`

Inbound rules:

| Type | Port | Source |
|---|---:|---|
| MySQL/Aurora | 3306 | Student-EC2-SG |
| MySQL/Aurora | 3306 | Student-Lambda-SG |

This allows only authorized EC2 and Lambda resources to connect to the MySQL database.

## 5. Lambda Security Group

Name: `Student-Lambda-SG`

Inbound rules:

No inbound rules are required for this Lambda function.

Outbound rules:

Allow required traffic to:
- RDS MySQL (TCP 3306).
- VPC interface endpoints (TCP 443).

## 6. VPC Endpoint Security Group

Name: `Student-Endpoint-SG`

Inbound rule:

| Type | Port | Source |
|---|---:|---|
| HTTPS | 443 | Student-Lambda-SG |

This allows Lambda to communicate with interface VPC endpoints such as Secrets Manager, CloudWatch Logs and SNS.

## 7. Security Group Communication

```text
        Internet
           |
        Port 80
           |
          EC2
     Student-EC2-SG
           |
       Port 3306
           |
          RDS
      Student-RDS-SG
           ^
           |
       Port 3306
           |
        Lambda
     Student-Lambda-SG
           |
        Port 443
           |
     VPC Endpoints
    Student-Endpoint-SG
```

## 8. Verification

Navigate to:

`EC2 → Security Groups`

Verify:
- Correct VPC is selected.
- Inbound rules use the correct security group sources.
- RDS port 3306 is not publicly accessible.
- Lambda has no unnecessary inbound rules.
- Endpoint security group allows HTTPS from Lambda.

## 9. Expected Result

Successfully configured security groups to provide controlled communication between EC2, RDS, Lambda and VPC endpoints.

**AWS Services:** Amazon EC2 | Amazon RDS | AWS Lambda | Amazon VPC | Security Groups
