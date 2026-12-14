# Student Management System with Automated Database Reporting

## Project Overview

A cloud-based Student Management System developed using Java Spring Boot and deployed on AWS.

The application provides CRUD operations for student records and stores information in Amazon RDS MySQL.

An automated reporting solution uses AWS Lambda and Amazon EventBridge to generate daily CSV reports and store them in Amazon S3. Amazon SNS provides email notifications for successful report generation.

## Technologies Used

**Application Development**
- Java 21
- Spring Boot
- Spring Data JPA
- Thymeleaf
- HTML, CSS
- MySQL

**AWS Services**
- Amazon VPC
- Amazon EC2
- Amazon RDS MySQL
- Amazon S3
- AWS Lambda
- AWS IAM
- AWS Secrets Manager
- Amazon EventBridge
- Amazon SNS
- Amazon CloudWatch
- Application Load Balancer
- VPC Endpoints

## Architecture

See the architecture diagram in the `architecture/` directory.

## Main Features

- Register new students.
- View all student records.
- Update student information.
- Delete student records.
- Store student data in Amazon RDS MySQL.
- Deploy the Spring Boot application on Amazon EC2.
- Generate automated daily CSV reports using AWS Lambda.
- Store reports in Amazon S3.
- Secure database credentials using AWS Secrets Manager.
- Schedule reporting through Amazon EventBridge.
- Send email notifications using Amazon SNS.
- Monitor Lambda executions using CloudWatch.

## Project Structure

- `src/` – Spring Boot application source code.
- `lambda/` – Python reporting function.
- `aws/` – AWS infrastructure and configuration documentation.
- `architecture/` – System architecture diagram.
- `screenshots/` – AWS implementation screenshots.
- `reports/` – Sample generated CSV report.

## Reporting Workflow

1. Amazon EventBridge triggers the Lambda function daily.
2. Lambda retrieves database credentials from Secrets Manager.
3. Lambda connects to Amazon RDS MySQL.
4. Student records are retrieved.
5. Records are converted into CSV format.
6. The CSV report is uploaded to Amazon S3.
7. Amazon SNS sends an email notification.
8. CloudWatch records execution logs.

## Security

- RDS is deployed without public access.
- Security groups restrict database connectivity.
- IAM roles provide service-specific permissions.
- Database credentials are stored in Secrets Manager.
- S3 public access is blocked.
- VPC endpoints provide private connectivity to supported AWS services.

## Testing

The project has been tested for:
- Student CRUD operations.
- EC2-to-RDS database connectivity.
- Lambda-to-RDS database connectivity.
- CSV report generation.
- S3 report upload.
- Scheduled Lambda execution.
- SNS email notifications.
- CloudWatch logging.

## Future Improvements

- Configure a custom domain using Route 53.
- Enable HTTPS using AWS Certificate Manager.
- Introduce CI/CD using Jenkins or GitHub Actions.
- Add authentication and authorization.
- Implement infrastructure as code using Terraform.

## Author

Amritesh Kumar

GitHub: https://github.com/Amriteshnuq

**Note:** Only retain features and test results that have actually been implemented and verified. The custom domain and HTTPS enhancement is not yet implemented.
