# Amazon RDS – MySQL Database Configuration

## 1. Overview

Amazon RDS provides a managed MySQL database for the Student Management Application.

The Spring Boot application and AWS Lambda reporting function connect to this database to store and retrieve student information.

## 2. Create RDS Instance

Navigate to:

`AWS Console → RDS → Create Database`

Configuration:

| Setting | Value |
|---|---|
| Engine | MySQL |
| DB Identifier | student-management-db |
| Instance Class | db.t4g.micro |
| Region | ap-south-1 |
| Availability Zone | ap-south-1a |
| Database Name | studentdb |
| Master Username | admin |
| Port | 3306 |
| Public Access | No |

## 3. Configure Connectivity

- Select `Student-Management-VPC`.
- Select the appropriate DB subnet group.
- Attach `Student-RDS-SG`.
- Keep public access disabled.

## 4. Configure Security Group

Add inbound rules:

| Type | Port | Source |
|---|---|---|
| MySQL/Aurora | 3306 | Student-EC2-SG |
| MySQL/Aurora | 3306 | Student-Lambda-SG |

This allows EC2 and Lambda to access the MySQL database.

## 5. Connect to RDS from EC2

Connect to your EC2 instance and execute:

```bash
mysql -h YOUR_RDS_ENDPOINT \
-u admin -p
```

Enter your database password.

## 6. Verify Database

Execute these SQL commands:

```sql
SHOW DATABASES;

USE studentdb;

SHOW TABLES;

SELECT * FROM students;
```

## 7. Expected Result

The RDS MySQL database successfully stores student records and provides database connectivity to the EC2-hosted application and Lambda reporting function.

**AWS Services:** Amazon RDS | MySQL | EC2 | Security Groups
